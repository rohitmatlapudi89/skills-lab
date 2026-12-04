"""Calibration: compare the synthetic panel with past tests whose real result is known.

This is the only step that tells you whether the panel matches reality for a
given client, category, measure and scoring set-up. Everything else reduces
noise; this checks bias.

Input: benchmarks.json, a list of past tests run blind through the skill:
[
  {"test_id": "spring-promo-ab",
   "measure": "action_intent",
   "scoring": "scorer-agent x3",             # scoring set-up used for the synthetic run
   "real_winner": "B",                       # required
   "variants": {
      "A": {"synthetic_mean": 3.41, "synthetic_pmf": [..5..],
            "real_mean": 3.10, "real_pmf": [..5..]},     # real_* optional
      "B": {...}}}
]

Output: hit rate against chance, rank agreement, distribution similarity
(1 - Kolmogorov-Smirnov distance, the paper's measure), an optional linear
correction from synthetic to real means, and a status:

    calibrated     >= 5 tests, hit rate >= 0.8, and (if real distributions were
                   given) mean KS similarity >= 0.85
    partial        >= 3 tests and hit rate >= 0.6
    uncalibrated   anything less

These thresholds are starting defaults chosen for this skill, not published
standards. Change them with --min-tests/--min-hit/--min-ks and say so in the report.

    python calibrate.py --benchmarks benchmarks.json --output calibration.json
    python calibrate.py --apply calibration.json --results results.json --output corrected.json
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path

import numpy as np


def ks_similarity(p, q) -> float:
    p, q = np.asarray(p, float), np.asarray(q, float)
    p, q = p / p.sum(), q / q.sum()
    return float(1.0 - np.max(np.abs(np.cumsum(p) - np.cumsum(q))))


def _ranks(x):
    x = np.asarray(x, float)
    order = x.argsort()
    ranks = np.empty(len(x))
    ranks[order] = np.arange(len(x))
    for val in np.unique(x):  # average ties
        idx = np.where(x == val)[0]
        ranks[idx] = ranks[idx].mean()
    return ranks


def spearman(a, b) -> float | None:
    if len(a) < 3:
        return None
    ra, rb = _ranks(a), _ranks(b)
    if ra.std() == 0 or rb.std() == 0:
        return None
    return float(np.corrcoef(ra, rb)[0, 1])


def calibrate(benchmarks, min_tests=5, min_hit=0.8, min_ks=0.85):
    if not benchmarks:
        return {"status": "uncalibrated", "reason": "no benchmarks supplied", "tests": 0}
    setups = sorted({b.get("scoring", "unknown") for b in benchmarks})
    hits, chance, per_test, ks_vals = [], [], [], []
    syn_means, real_means = [], []

    for b in benchmarks:
        v = b["variants"]
        if b["real_winner"] not in v:
            raise ValueError(f"{b['test_id']}: real_winner {b['real_winner']!r} is not a variant")
        syn_winner = max(v, key=lambda k: v[k]["synthetic_mean"])
        hit = syn_winner == b["real_winner"]
        hits.append(hit)
        chance.append(1.0 / len(v))
        entry = {"test_id": b["test_id"], "synthetic_winner": syn_winner,
                 "real_winner": b["real_winner"], "hit": hit}
        for name, d in v.items():
            if d.get("real_mean") is not None:
                syn_means.append(d["synthetic_mean"])
                real_means.append(d["real_mean"])
            if d.get("real_pmf") and d.get("synthetic_pmf"):
                ks = ks_similarity(d["synthetic_pmf"], d["real_pmf"])
                ks_vals.append(ks)
                entry.setdefault("ks_similarity", {})[name] = round(ks, 3)
        per_test.append(entry)

    n = len(benchmarks)
    hit_rate = float(np.mean(hits))
    ks_mean = float(np.mean(ks_vals)) if ks_vals else None
    rho = spearman(syn_means, real_means)
    pearson = (float(np.corrcoef(syn_means, real_means)[0, 1])
               if len(syn_means) >= 3 and np.std(syn_means) > 0 and np.std(real_means) > 0 else None)

    correction = None
    if len(syn_means) >= 10:
        slope, intercept = np.polyfit(syn_means, real_means, 1)
        correction = {"real_mean ≈": "intercept + slope × synthetic_mean",
                      "intercept": round(float(intercept), 4), "slope": round(float(slope), 4),
                      "pairs": len(syn_means)}

    if n >= min_tests and hit_rate >= min_hit and (ks_mean is None or ks_mean >= min_ks):
        status = "calibrated"
    elif n >= 3 and hit_rate >= 0.6:
        status = "partial"
    else:
        status = "uncalibrated"

    return {
        "status": status,
        "tests": n,
        "scoring_setups": setups,
        "winner_hit_rate": round(hit_rate, 3),
        "chance_hit_rate": round(float(np.mean(chance)), 3),
        "rank_correlation_spearman": None if rho is None else round(rho, 3),
        "mean_correlation_pearson": None if pearson is None else round(pearson, 3),
        "mean_ks_similarity": None if ks_mean is None else round(ks_mean, 3),
        "linear_correction": correction,
        "thresholds": {"min_tests": min_tests, "min_hit": min_hit, "min_ks": min_ks},
        "per_test": per_test,
        "note": "Valid only for the measure, audience type, category and scoring "
                "set-up the benchmarks cover.",
    }


def apply_correction(calibration, results):
    c = calibration.get("linear_correction")
    if not c:
        raise ValueError("calibration has no linear correction (needs >= 10 variant pairs with real means)")
    out = json.loads(json.dumps(results))
    for row in out.get("overall", []):
        row["corrected_mean"] = round(c["intercept"] + c["slope"] * row["weighted_mean"], 3)
    out["correction_applied"] = c
    return out


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--benchmarks")
    ap.add_argument("--apply")
    ap.add_argument("--results")
    ap.add_argument("--output", required=True)
    ap.add_argument("--min-tests", type=int, default=5)
    ap.add_argument("--min-hit", type=float, default=0.8)
    ap.add_argument("--min-ks", type=float, default=0.85)
    a = ap.parse_args(argv)
    if a.apply:
        out = apply_correction(json.loads(Path(a.apply).read_text(encoding="utf-8")),
                               json.loads(Path(a.results).read_text(encoding="utf-8")))
    else:
        out = calibrate(json.loads(Path(a.benchmarks).read_text(encoding="utf-8")),
                        a.min_tests, a.min_hit, a.min_ks)
        print(f"status: {out['status']} ({out['tests']} tests, hit rate {out.get('winner_hit_rate')})")
    Path(a.output).write_text(json.dumps(out, indent=2, ensure_ascii=False), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
