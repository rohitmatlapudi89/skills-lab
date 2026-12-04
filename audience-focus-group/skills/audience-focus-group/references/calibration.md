# Calibration

Calibration answers the only question that matters: does this panel agree with real people for
this client? Without it, every result is labelled **uncalibrated**.

## What the user supplies

5–10 past tests where the real outcome is known, in the same category and for the same kind of
action:
- A/B tests (ads, emails, landing pages) with the real winner and, ideally, the conversion rates
- surveys with real ratings on the same scale (best: they give real distributions)
- focus-group or research reports with a clear preference

Only use tests the person is allowed to share. Remove personal data.

## How to run it

1. For each past test, run Steps 3–7 as normal, **blind**: the panel, scorers and analyst never
   learn the real result. The research director holds it back until scores are final.
2. Write `benchmarks.json` (schemas/benchmark.schema.json): AI panel means and distributions
   per variant, the real winner, and real means or distributions where known.
3. `python scripts/calibrate.py --benchmarks benchmarks.json --output calibration.json`

## What it reports

- **winner hit rate** against chance (with two variants chance is 50%)
- **rank agreement** (Spearman) between AI panel and real means
- **distribution similarity** (1 – Kolmogorov–Smirnov distance), the paper's measure
- **a linear correction** from AI panel to real means, once 10 or more variant pairs have real means
- **status:** calibrated, partial or uncalibrated. The default thresholds (5 tests, 80% hits,
  0.85 similarity) are starting points chosen for this skill, not published standards

Save `calibration.json` with the client profile. It applies only to the measure, audience,
category and scoring set-up it covers. Re-run it when any of those change.

## In every report

State the status in the first lines: "Uncalibrated", "Partly calibrated: picked the real winner in
3 of 4 past tests", or "Calibrated for <scope>: picked the real winner in 7 of 8 past tests".
