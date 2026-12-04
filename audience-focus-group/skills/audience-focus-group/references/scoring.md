# Scoring

A scorer agent reads each anonymised answer and spreads 100 points across the five anchor
sentences of a measure. Three independent passes, each with a different anchor wording from
`measures.md`, are averaged by `scripts/judge_merge.py`.

Why this design:
- Points across five levels, not one number, keep the uncertainty in a mixed answer.
- Separate passes with different wordings mean no single phrasing or single judgment decides.
- The scorer never knows who wrote an answer or which variant it is about.
- Three is the smallest number that gives a majority when passes disagree (for example two
  passes call an answer inapplicable and one scores it) and still shows how much the passes
  spread. Two cannot break a tie; more than three costs more for little change.
- Each pass is its own sub-agent so it cannot see or echo another pass's points. The research
  director never scores, because it holds the key and knows which variant each answer is about.

## Building the scorer input

1. For each reaction and measure, take that measure's answer plus `next_step` as `text`.
2. Keep only `response_id`, `measure`, `text`.
3. **Evidence check:** if the text says nothing about the measure (for example the person only
   talks about the music when asked about price), set `status: "inapplicable"` and leave it out
   of scoring. Never score an absent answer as a neutral 3.
4. Shuffle across segments and variants. Split into batches of about 150 answers.
5. Save as `scorer_input.json`.

## Scorer brief

Start `audience-focus-group:scorer` three times in parallel (passes 1, 2 and 3), each on every batch, each with its own anchor wording.

```
You are scoring written reactions to advertising and concepts. You do not know who wrote
them or what they are reacting to, and that is deliberate.

For each answer and its measure, split 100 points across levels 1–5 by how closely the answer
matches each level's sentence. Put most points on the closest level and spread the rest by how
uncertain or mixed the answer is: a clear answer might be 0/0/5/15/80, a mixed one 10/40/40/10/0.

Judge only what the answer says or clearly implies. Do not reward nice writing. Do not assume an
intent the person did not express. If the answer gives no evidence for the measure, return
"status": "inapplicable" and no points.

Answers may be in any language; read them as written.

ANCHORS
[measure]: 1 "[...]" 2 "[...]" 3 "[...]" 4 "[...]" 5 "[...]"

ANSWERS
[{"response_id": "...", "measure": "...", "text": "..."}]

RETURN only JSON:
[{"response_id": "...", "measure": "...", "points": [p1, p2, p3, p4, p5], "status": "ok"}]
Each points list sums to 100.
```

## After scoring

```
python scripts/judge_merge.py --passes pass-1.json pass-2.json pass-3.json --output scores.json
```

It averages the passes, gives each answer an expected score (1–5) and a top-2 share (points on
4 and 5), and records how much the passes disagreed (`pass_spread`). It lists answers whose points
did not sum to 100; re-score those once.

An answer counts as missing only if most passes marked it inapplicable.
