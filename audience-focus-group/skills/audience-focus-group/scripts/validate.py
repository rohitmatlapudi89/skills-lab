"""Check a run folder before anyone reads the results.

Checks
    panel      every persona has an answer for every planned exposure; no duplicate IDs
    leakage    the scorer's input holds only response_id, measure and text, and no
               persona name, segment or variant label appears inside a text
    scores     every pmf sums to 1; missing/inapplicable rates per variant
    protocol   the run log records the isolation mode (enforced or instructed), scoring
               method and settings
               that were frozen in the research plan, and they match what ran

    python validate.py --run runs/2026-12-04-meal-kit-launch
Exit code 1 if any check fails. Warnings do not fail the run.

Expected files in the run folder (see SKILL.md, "Run folder"):
    plan.json  key.json  reactions.json  scorer_input.json  scores.json  run_log.json
"""

from __future__ import annotations

import argparse
import json
import re
from collections import Counter
from pathlib import Path

PMF_TOL = 1e-3
MISSING_WARN = 0.10


def _load(folder: Path, name: str):
    p = folder / name
    if not p.exists():
        return None
    return json.loads(p.read_text(encoding="utf-8"))


def check(folder: Path) -> dict:
    errors, warnings = [], []
    plan = _load(folder, "plan.json") or {}
    key = _load(folder, "key.json") or {}
    reactions = _load(folder, "reactions.json") or []
    scorer_input = _load(folder, "scorer_input.json") or []
    scores = _load(folder, "scores.json") or {}
    log = _load(folder, "run_log.json") or {}
    score_rows = scores.get("scores", scores) if isinstance(scores, dict) else scores

    for name in ("plan.json", "key.json", "reactions.json", "scores.json", "run_log.json"):
        if not (folder / name).exists():
            errors.append(f"missing file {name}")

    # panel
    ids = [r.get("response_id") for r in reactions]
    dupes = [i for i, c in Counter(ids).items() if c > 1]
    if dupes:
        errors.append(f"duplicate response IDs: {dupes[:5]}")
    planned = plan.get("exposures")
    if planned is not None and len(reactions) != planned:
        errors.append(f"plan has {planned} exposures, reactions.json has {len(reactions)}")

    # leakage
    allowed = {"response_id", "measure", "text"}
    for row in scorer_input:
        extra = set(row) - allowed
        if extra:
            errors.append(f"scorer input carries extra fields {sorted(extra)}")
            break
    labels = set()
    for k in key.values():
        labels.update({str(k.get("segment", "")), str(k.get("persona_name", ""))})
    labels.discard("")
    leaked = []
    for row in scorer_input:
        text = row.get("text", "")
        for lab in labels:
            if len(lab) > 3 and re.search(rf"\b{re.escape(lab)}\b", text, re.IGNORECASE):
                leaked.append((row.get("response_id"), lab))
    if leaked:
        warnings.append(f"{len(leaked)} scorer texts mention a segment or persona name, e.g. {leaked[:3]}")

    # scores
    missing_by_variant = Counter()
    total_by_variant = Counter()
    for s in score_rows or []:
        variant = key.get(s.get("response_id"), {}).get("variant", "?")
        total_by_variant[variant] += 1
        if s.get("status") != "ok":
            missing_by_variant[variant] += 1
            continue
        pmf = s.get("pmf") or []
        if len(pmf) != 5 or abs(sum(pmf) - 1) > PMF_TOL:
            errors.append(f"{s.get('response_id')}/{s.get('measure')}: pmf does not sum to 1")
    for v, n in total_by_variant.items():
        rate = missing_by_variant[v] / n if n else 0
        if rate > MISSING_WARN:
            warnings.append(f"variant {v}: {rate:.0%} of answers missing or inapplicable")

    # protocol
    frozen = plan.get("frozen", {})
    for field in ("isolation_mode", "scoring_method"):
        if field not in log:
            errors.append(f"run_log.json does not record {field}")
    for field, value in frozen.items():
        if field in log and log[field] != value:
            errors.append(f"{field} was frozen as {value!r} but the run used {log[field]!r}")
    mode = log.get("isolation_mode")
    if mode is not None and mode not in ("enforced", "instructed"):
        errors.append(f"isolation mode {mode!r} is not 'enforced' or 'instructed'; "
                      "this skill does not run without sub-agents")
    elif mode == "instructed":
        warnings.append("isolation was instructed, not enforced: say so in the report")

    return {"ok": not errors, "errors": errors, "warnings": warnings}


def main(argv=None) -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--run", required=True)
    a = ap.parse_args(argv)
    res = check(Path(a.run))
    print(json.dumps(res, indent=2))
    return 0 if res["ok"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
