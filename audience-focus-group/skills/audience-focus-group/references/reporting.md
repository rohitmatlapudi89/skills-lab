# Reporting

## Run folder

```
clients/<client>/runs/YYYY-MM-DD-<slug>/
  state.md            step reached and what is needed to resume
  plan.md, plan.json  approved research plan and frozen settings
  blueprint.md        approved audience blueprint
  personas.json       frozen panel
  inputs/             the user's creatives, original names
  stimuli/<code>/     the same files, renamed at Step 5
  stimuli.md          stimulus cards with their codes
  key.json            PRIVATE: response_id -> persona, segment, variant, original file name, run
                      (written after every interview has finished)
  reactions.json      raw answers by response_id
  scorer_input.json   anonymised, shuffled answers
  pass-1..3.json      scorer passes
  scores.json         merged scores
  themes.md           analyst themes, written before scores were read
  results-<m>.json    aggregate output per measure
  run_log.json        isolation mode, scoring method, settings used, failures, re-runs,
                      sub-agents started, time taken
  report.md           the report
```

## Report

Use `templates/report.md`. Rules:

- Lead with the verdict in three lines: overall result ("clear" or "too close to call"), the
  winner in each segment, calibration status.
- Give every number with its basis: panel size, segments, weights and whether weights were
  assumed.
- Quotes stay in the persona's language, with a translation underneath if the report is in another.
- Say how the isolation was held: "enforced" (plugin agents with locked tools) or "instructed" (general sub-agents told the rules).
- Limits section, always: AI panel; the model's own biases; ranks options, does not
  forecast sales or conversion rates; calibration status; next step is a test with real people
  (a small survey, an A/B test, five customer interviews) before big spend.

## Dashboard (optional)

If the host can publish an interactive page: a variant × segment heatmap switchable by measure,
the 1–5 spread per variant, a quote explorer filtered by variant, segment and theme, and theme
counts. Otherwise a self-contained HTML file.
