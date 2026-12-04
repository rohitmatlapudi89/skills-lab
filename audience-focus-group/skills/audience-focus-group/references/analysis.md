# Analysis

Two parts, in this order: themes first (blind), numbers second.

## 1. Themes, blind

Start `audience-focus-group:analyst` before any score exists, with this packet in the task prompt. It sees anonymised answers grouped by stimulus code
only, never segments, scores or the key.

```
You are coding open-ended reactions to [n] pieces of communication, labelled by code.
For each code, find 3–6 positive themes and 3–6 objections. For each theme give a short name,
a one-line description, the number of answers that mention it, and 2–3 short, vivid quotes
with their response_id. Count how many answers name the brand without being asked, and sum up what people noticed
first. Note anything people misunderstood. Do not rank the codes or say which
is better.

ANSWERS
[{"response_id": "...", "code": "K7", "text": "..."}]

RETURN: markdown, one section per code.
```

Save as `themes.md` before opening `scores.json`.

## 2. Numbers

For each measure run `scripts/aggregate.py`. It returns, for each variant × segment, the mean
score with a 95% interval, the top-2 share and the mean spread across levels 1–5, then the
segment-weighted overall result and a verdict:

- **clear:** the interval of the difference between the leader and the runner-up excludes 0
- **too close to call:** it does not; do not name a winner between them

The interval reflects which personas happened to be in the panel. It does not cover the model's
own bias; only calibration speaks to that.

## 3. Join them

Now open the key. For each variant, link the themes to segments: which objections came from which
audiences. Look for:

- where a segment's winner differs from the overall winner (often the most useful finding)
- current customers against people who have never used the client
- for multi-sided businesses, whether the side a variant does not speak to still understands it
- whether the variant caused the agreed action, or only liking

For each losing variant write 2–3 concrete fixes tied to its top objections.

## Repeat runs (optional)

For a consequential decision, build a second panel from the same blueprint and run it again.
`aggregate.py` reports how often each variant led. If the leader changes between runs, report
the result as unstable.
