---
name: audience-focus-group
description: Runs a synthetic focus group for any business. First learns who the client is and who its customers are, with a person approving each step, then builds personas, interviews each one in isolation about 1–5 variants (ads, concepts, claims, landing pages, emails, product ideas, pricing), scores the answers with a blinded scorer agent, and reports which variant works for which audience and why. Use when someone wants to pre-test, compare or improve creative, messaging or a concept before launch, asks "which version will work better", or wants quick audience input, even if they do not say "focus group".
---

# Audience focus group

A synthetic focus group: AI personas react in their own words to 1–5 variants, a separate
scorer turns those words into scores, and you report a winner per audience with the reasons
in the audience's own words.

It is quick direction before money goes into production or media. It is **not** consumer
research and never replaces it. Say so in every report.

**Method.** Maier et al. (2025), "LLMs Reproduce Human Purchase Intent via Semantic
Similarity Elicitation of Likert Ratings", arXiv:2510.08338. Four findings shape this skill:

1. Personas must answer in words. Asked for a number, AI personas give flat, middle-of-the-scale answers.
2. A separate step maps each answer onto five fixed anchor sentences. A separate rater doing
   this reached about 83% of the reliability of asking the same humans twice, on purchase
   intent for personal-care concepts. It ranks options well; its spread of scores is less
   like real people's, so report shares with caution.
3. Personas need concrete demographics and attitudes, or everyone likes everything.
4. Results were validated for one measure in one category. Every other use is unvalidated
   until calibration (below) says otherwise.

## Roles

You are the **lead**. You talk to the person, hold the private key that links answers to
personas and variants, and write the report. You never play a persona and never score.

| Role | Runs as | Gets | Never gets |
|---|---|---|---|
| Business researcher | sub-agent | client website, documents, market sources | preferred variant, results |
| Audience researcher | sub-agent | approved client profile, customer evidence | creative, results |
| Persona builder | sub-agent | approved blueprint and quotas | creative, measures, anchors |
| Interviewer | one fresh sub-agent per persona and variant | one persona, one stimulus card, neutral questions | other personas, other answers, strategy, anchors, scores |
| Scorer | 3 independent sub-agents (passes) | anonymised answers, one anchor wording each | persona, segment, variant label, client goals |
| Analyst | sub-agent | anonymised answers | scores, rankings, the key |

Full input and output contracts: `references/agent-contracts.md`. Pass each worker an explicit
packet, never the conversation, memory or project files.

## Modes and what each may claim

Record the mode in `run_log.json` and in the report.

| Mode | When | What the report may say |
|---|---|---|
| **Isolated** | the host can start sub-agents (Claude Code, Cowork, API) | "Synthetic panel, scorer-agent scored. Uncalibrated" or "Calibrated for <scope>" |
| **Single-agent** | no sub-agents available | "Directional feedback only". No scores across variants, no winner |

In single-agent mode, write every interview before reading any of them back, and never
score; give themes and quotes only.

## Commands

- `/audience-focus-group`: new run, Steps 1–9.
- `/audience-focus-group resume`: read `state.md` in the latest run folder and continue.
- `/audience-focus-group calibrate`: run past tests with known real results through the
  panel and update the client's calibration status (`references/calibration.md`).

## Where files live

- **Client profile** (reusable): in the person's own workspace, for example a folder in
  Google Drive, Notion or SharePoint, as `clients/<client>/profile.md` and
  `clients/<client>/calibration.json`. Never inside this skill folder.
- **Run folder**: `clients/<client>/runs/YYYY-MM-DD-<slug>/`. Files are listed in
  `references/reporting.md`. Update `state.md` after every step.

---

## Steps

### 1. Discover the client (gate 1)

If a client profile exists, show its summary and ask whether anything changed. Otherwise
start the business researcher with `references/client-discovery.md`. It returns
`templates/client-profile.md` filled in, with every point marked **verified** (with source),
**inferred** or **unknown**.

Show the profile. Ask the person to confirm or correct the inferred and unknown points that
matter for this test. Save it. **Do not continue until they approve.**

### 2. Agree the objective (gate 2)

Ask, in one message, skipping anything already answered:

1. **The decision:** pick one variant, drop weak ones, or improve one?
2. **The action** the variant should cause, in the client's terms: buy, download the app, book
   a demo, sign up, visit a store, share. This sets the intent measure.
3. **The variants:** 1–5 items. For video, ask for the script plus 4–8 key frames with
   voice-over and on-screen text. For a poster, the image and where it hangs.
4. **Where people will see it:** feed, TV break, pre-roll, poster, email, app store, landing page.
5. **Market and language** of the people being tested.
6. **Off-limits:** claims, competitors, topics.
7. **What success looks like:** for example "B beats A on intent among first-time buyers".

Propose measures from `references/measures.md` (default: the action-intent measure plus one or
two that fit the variant type). Show the anchor sentences with `{action}` filled in.

Write `templates/research-plan.md` sections 1–3 and get approval.

### 3. Discover the audience (gate 3)

Start the audience researcher with `references/audience-discovery.md`. It proposes 2–5
segments with evidence labels and a blueprint (`templates/audience-blueprint.md`):
spread of ages, places, incomes, life stage, category habits, attitudes, and the share who
would not care, **based on evidence, with every assumption stated**.

Weights: from the person's customer data or strategy. If none, equal weights, labelled as an
assumption.

Then start the persona builder (`references/personas.md`) for the whole panel. It works
from the blueprint only and never sees the variants. Show the blueprint and **3 sample
personas** from different segments. Ask: "Do these sound like your customers?" Fix and
regenerate until approved.

### 4. Freeze the plan (gate 4)

Finish `templates/research-plan.md` and write `plan.json` with the frozen settings: measures and
anchor wordings, questions, panel size, segments and weights, exposure design, scorer passes,
analysis rules. Default panel: 30 per segment, 100–150 in total. More adds little, because every
persona comes from the same model.

Show the run plan: number of interviews (personas × variants), scorer passes, rough time and
cost, and the mode (isolated or single-agent). Remind the person of the calibration status.
**Wait for "go".** Nothing in the plan changes after this; a change means a new run.

### 5. Stimulus cards

Turn each variant into a neutral card (`references/interviewer.md`, "Stimulus cards"): one
context line for how it is really seen, the content exactly as written, and only the facts a
real person would see. Label the cards with random codes, never A/B/C in a meaningful order and never
"new", "preferred" or the creator. Save to `stimuli.md`.

### 6. Interviews

Default design: **paired monadic**. Each persona sees each variant in a **separate fresh
sub-agent**, so no answer is shaped by another variant or another persona. Start interviewers in
parallel. Each gets one packet: one persona card, one stimulus card, the questions from
`references/interviewer.md`. Nothing else.

Give every answer an anonymous `response_id`. Keep the mapping response → persona,
segment, variant in `key.json`, which only you read. Save answers to `reactions.json`.

Check the answers (`references/interviewer.md`, "Checks"). Re-run a failing interview once.

### 7. Score and analyse, blind

1. **Evidence check and anonymise:** build `scorer_input.json` with only `response_id`,
   `measure`, `text`. Shuffle. Mark answers that say nothing about a measure `inapplicable`;
   never score them as neutral.
2. **Analyst first:** start the analyst (`references/analysis.md`) on the anonymised answers.
   It writes `themes.md` **before any score exists**.
3. **Scorers:** start 3 scorer passes in parallel, each with a different anchor wording
   (`references/scoring.md`). Merge: `python scripts/judge_merge.py --passes pass-1.json pass-2.json pass-3.json --output scores.json`.
4. **Aggregate:** `python scripts/aggregate.py --scores scores.json --key key.json --measure <m> [--weights weights.json] --output results-<m>.json`
   for each measure. It gives means, top-2 shares, 95% intervals and a "clear" or
   "too close to call" verdict.
5. **Check the run:** `python scripts/validate.py --run <run folder>`. Fix any error before reporting.

If Python is not available, do the same arithmetic by hand and say in the report that the
intervals were not computed.

### 8. Report

Write the report from `templates/report.md` and `references/reporting.md`: verdict, what was
tested, results by segment, why (themes and quotes), fixes for losing variants, calibration
status, limits. Add a dashboard if the host can make one. Never claim more than the mode and
calibration status allow.

### 9. Wrap up

In chat: the three-line verdict, links to the outputs, 2–3 concrete next steps, and one line on
calibration ("Uncalibrated: send me 5 past tests with known results to check the panel").
Mark `state.md` complete.

---

## Ground rules

- Call it a synthetic focus group everywhere. Never present results as consumer research.
- No statistical-significance language. Use the interval and "too close to call".
- Never invent client facts, audience data, benchmarks or results. Use what the person
  gives and what the business researcher verified, and label the rest.
- Personas are composites. Never base one on a real customer, never put personal data into a
  persona, no real or famous people.
- Keep client material in the client's workspace. Never write client data into this skill.
- If a step fails twice, say what failed and what you will try next, then carry on with what works.

## Files

| File | Read it |
|---|---|
| `references/client-discovery.md` | Step 1, business researcher brief |
| `references/audience-discovery.md` | Step 3, audience researcher brief |
| `references/personas.md` | Step 3, persona builder brief |
| `references/measures.md` | Steps 2 and 7, measures and anchor wordings |
| `references/agent-contracts.md` | before starting any sub-agent |
| `references/interviewer.md` | Steps 5–6 |
| `references/scoring.md` | Step 7 |
| `references/analysis.md` | Step 7 |
| `references/calibration.md` | `calibrate` command, and Step 4 |
| `references/reporting.md` | Step 8, and the run-folder file list |
| `templates/` | client profile, audience blueprint, research plan, report |
| `schemas/` | JSON shapes for personas, reactions, scores, benchmarks |
| `scripts/` | `judge_merge.py`, `aggregate.py`, `validate.py`, `calibrate.py` (numpy only) |
