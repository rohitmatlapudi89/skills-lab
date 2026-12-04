"""Merge scorer-agent passes into scores.json (the same shape ssr.py writes).

Each scorer pass returns, for every anonymised response and measure, 100 points
spread over levels 1-5 (see references/scoring.md). Several independent passes,
each with a different anchor wording, are averaged here so that one scorer's
judgment counts for less.

Input files: one JSON per pass,
    [{"response_id", "measure", "points": [p1..p5], "status": "ok"|"missing"|"inapplicable"}]

    python judge_merge.py --passes pass1.json pass2.json pass3.json --output scores.json
"""

from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path

import numpy as np


def merge(passes, tolerance=1):
    collected = defaultdict(list)
    flags = defaultdict(list)
    problems = []
    for i, rows in enumerate(passes, start=1):
        for r in rows:
            key = (r["response_id"], r["measure"])
            status = r.get("status", "ok")
            flags[key].append(status)
            if status != "ok":
                continue
            pts = np.asarray(r["points"], float)
            if pts.shape != (5,) or np.any(pts < 0):
                problems.append(f"pass {i}: {key} has invalid points {r['points']}")
                continue
            if abs(pts.sum() - 100) > tolerance:
                problems.append(f"pass {i}: {key} points sum to {pts.sum():g}, not 100")
            collected[key].append(pts / pts.sum())

    scores = []
    for key in sorted(flags):
        rid, measure = key
        pmfs = collected.get(key, [])
        # A response counts as missing only if most passes said so.
        if not pmfs or len(pmfs) * 2 < len(flags[key]):
            status = max(set(flags[key]), key=flags[key].count)
            scores.append({"response_id": rid, "measure": measure, "status": status,
                           "pmf": None, "expected": None, "top2": None})
            continue
        pmf = np.mean(pmfs, axis=0)
        scores.append({
            "response_id": rid, "measure": measure, "status": "ok",
            "pmf": [round(float(x), 6) for x in pmf],
            "expected": round(float(np.dot(pmf, np.arange(1, 6))), 4),
            "top2": round(float(pmf[3] + pmf[4]), 4),
            "passes": len(pmfs),
            "pass_spread": round(float(np.std([np.dot(p, np.arange(1, 6)) for p in pmfs])), 4),
        })
    return {"method": "scorer-agent", "passes": len(passes), "scores": scores, "problems": problems}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--passes", nargs="+", required=True)
    ap.add_argument("--output", required=True)
    a = ap.parse_args(argv)
    passes = [json.loads(Path(p).read_text(encoding="utf-8")) for p in a.passes]
    out = merge(passes)
    Path(a.output).write_text(json.dumps(out, indent=2), encoding="utf-8")
    print(f"merged {len(passes)} passes into {len(out['scores'])} scores; {len(out['problems'])} problems")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
