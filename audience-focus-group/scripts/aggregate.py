"""Aggregate scores into variant x segment results, with uncertainty.

Inputs
    scores.json   from judge_merge.py
    key.json      the research director's private mapping:
                  {response_id: {"persona_id", "segment", "variant", "run"?}}
    --weights     optional JSON {segment: weight}. Without it, segments are
                  weighted equally and the output says so.

What it computes, per measure
    cells     each variant x segment: n, missing, mean expected score (1-5),
              mean top-2 share, mean distribution, 95% bootstrap interval
    overall   each variant: segment-weighted mean and 95% interval
    verdict   leader vs runner-up: "clear" only if the bootstrap interval of
              their difference excludes 0, otherwise "too close to call"
    runs      when the key has several runs (repeat panels), how often each
              variant led; the leader is "stable" if it led every run

The bootstrap resamples personas within each segment, keeping each persona's
answers to all variants together (paired), so it reflects panel noise. It
cannot show model bias: that only calibration against real results can show.

    python aggregate.py --scores scores.json --key key.json --measure action_intent \
        [--weights weights.json] [--bootstrap 2000] --output results.json
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def _cells(scores, key, measure):
    """persona-level matrix per segment: {segment: {persona: {variant: (expected, top2, pmf)}}}"""
    data = defaultdict(lambda: defaultdict(dict))
    missing = defaultdict(int)
    for s in scores:
        if s["measure"] != measure:
            continue
        k = key.get(s["response_id"])
        if k is None:
            raise ValueError(f"response {s['response_id']} has no entry in the key")
        if s.get("status", "ok") != "ok" or s.get("expected") is None:
            missing[(k["variant"], k["segment"])] += 1
            continue
        data[k["segment"]][(k.get("run", 1), k["persona_id"])][k["variant"]] = (
            s["expected"], s["top2"], s["pmf"])
    return data, missing


def _weights(segments, weights):
    if weights:
        unknown = set(segments) - set(weights)
        if unknown:
            raise ValueError(f"no weight for segments {sorted(unknown)}")
        w = np.array([float(weights[s]) for s in segments])
    else:
        w = np.ones(len(segments))
    if w.sum() <= 0:
        raise ValueError("weights must sum to more than 0")
    return w / w.sum()


def aggregate(scores, key, measure, weights=None, n_boot=2000, seed=7):
    data, missing = _cells(scores, key, measure)
    if not data:
        raise ValueError(f"no scored responses for measure {measure!r}")
    segments = sorted(data)
    variants = sorted({v for seg in data.values() for p in seg.values() for v in p})
    w = _weights(segments, weights)
    rng = np.random.default_rng(seed)

    # persona x variant arrays per segment
    mats = {}
    for seg in segments:
        personas = sorted(data[seg])
        e = np.full((len(personas), len(variants)), np.nan)
        for i, p in enumerate(personas):
            for j, v in enumerate(variants):
                if v in data[seg][p]:
                    e[i, j] = data[seg][p][v][0]
        mats[seg] = e

    cells = []
    for seg in segments:
        for j, v in enumerate(variants):
            rows = [data[seg][p][v] for p in sorted(data[seg]) if v in data[seg][p]]
            if not rows:
                continue
            exp = np.array([r[0] for r in rows])
            boot = [rng.choice(exp, len(exp)).mean() for _ in range(n_boot)]
            cells.append({
                "variant": v, "segment": seg, "n": len(rows),
                "missing": missing.get((v, seg), 0),
                "mean_expected": round(float(exp.mean()), 3),
                "ci95": [round(float(np.percentile(boot, 2.5)), 3),
                         round(float(np.percentile(boot, 97.5)), 3)],
                "mean_top2": round(float(np.mean([r[1] for r in rows])), 3),
                "mean_pmf": [round(float(x), 4) for x in np.mean([r[2] for r in rows], axis=0)],
            })

    def overall_from(mat_by_seg):
        seg_means = np.array([np.nanmean(mat_by_seg[s], axis=0) for s in segments])
        return np.nansum(seg_means * w[:, None], axis=0)

    point = overall_from(mats)
    boots = np.empty((n_boot, len(variants)))
    for b in range(n_boot):
        sample = {s: mats[s][rng.integers(0, len(mats[s]), len(mats[s]))] for s in segments}
        boots[b] = overall_from(sample)

    overall = [{"variant": v, "weighted_mean": round(float(point[j]), 3),
                "ci95": [round(float(np.percentile(boots[:, j], 2.5)), 3),
                         round(float(np.percentile(boots[:, j], 97.5)), 3)]}
               for j, v in enumerate(variants)]
    overall.sort(key=lambda r: -r["weighted_mean"])

    verdict = {"leader": overall[0]["variant"]}
    if len(variants) > 1:
        a = variants.index(overall[0]["variant"])
        b = variants.index(overall[1]["variant"])
        diff = boots[:, a] - boots[:, b]
        lo, hi = np.percentile(diff, 2.5), np.percentile(diff, 97.5)
        verdict.update({
            "runner_up": overall[1]["variant"],
            "difference": round(float(point[a] - point[b]), 3),
            "difference_ci95": [round(float(lo), 3), round(float(hi), 3)],
            "call": "clear" if lo > 0 else "too close to call",
        })

    runs = sorted({k.get("run", 1) for k in key.values()})
    run_summary = None
    if len(runs) > 1:
        leaders = []
        for r in runs:
            sub = {s: np.array([mats[s][i] for i, p in enumerate(sorted(data[s])) if p[0] == r])
                   for s in segments}
            if any(len(m) == 0 for m in sub.values()):
                continue
            leaders.append(variants[int(np.nanargmax(overall_from(sub)))])
        counts = {v: leaders.count(v) for v in variants}
        run_summary = {"runs": len(leaders), "times_led": counts,
                       "stable": len(set(leaders)) == 1}

    return {
        "measure": measure,
        "weights": {s: round(float(x), 4) for s, x in zip(segments, w)},
        "weights_source": "supplied" if weights else "equal (assumed, not evidence-based)",
        "bootstrap": n_boot,
        "cells": cells,
        "overall": overall,
        "verdict": verdict,
        "repeat_runs": run_summary,
    }


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--scores", required=True)
    ap.add_argument("--key", required=True)
    ap.add_argument("--measure", required=True)
    ap.add_argument("--weights")
    ap.add_argument("--bootstrap", type=int, default=2000)
    ap.add_argument("--output", required=True)
    a = ap.parse_args(argv)
    scores = json.loads(Path(a.scores).read_text(encoding="utf-8"))
    scores = scores["scores"] if isinstance(scores, dict) else scores
    key = json.loads(Path(a.key).read_text(encoding="utf-8"))
    weights = json.loads(Path(a.weights).read_text(encoding="utf-8")) if a.weights else None
    out = aggregate(scores, key, a.measure, weights, a.bootstrap)
    Path(a.output).write_text(json.dumps(out, indent=2), encoding="utf-8")
    v = out["verdict"]
    print(f"{a.measure}: leader {v['leader']}" + (f", {v['call']}" if "call" in v else ""))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
