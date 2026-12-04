---
name: audience-focus-group
description: Runs an AI focus group in Claude Code or Cowork with a connected folder. Learns the client and its customers with the user approving each step, checks the test is worth running, builds personas, shows each persona the real creative in its own isolated sub-agent, scores the answers blind and reports which of 1–5 variants (ads, concepts, claims, landing pages, emails, product ideas, pricing) works for which audience and why. Use when someone wants to pre-test, compare or improve creative, messaging or a concept before launch, or asks "which version will work better", even if they do not say "focus group".
---

# Audience focus group

An AI focus group: AI personas react in their own words to 1–5 variants, a separate
scorer turns those words into scores, and you report a winner per audience with the reasons
in the audience's own words.

It is quick direction before money goes into production or media. It is **not** consumer
research and never replaces it.

## Where it works

**Only in Claude Code, or in Cowork with a connected folder.** It needs both:

- **Sub-agents**, so that every interview, scoring pass and theme analysis runs in its own
  context, blind to the others.
- **A folder**, where the user drops the creatives and the run keeps its files.

It does **not** work in claude.ai chat or Projects. If you are running there, or you cannot
start sub-agents, or no folder is connected, stop at once and tell the user, in one message,
that this skill needs Claude Code or Cowork with a connected folder. Do not run a reduced
version.

Install it as the plugin, which adds four sub-agents with locked-down tools
(`references/agent-contracts.md`). If the plugin agents are not available but sub-agents are,
you may run with general sub-agents: record `isolation_mode: "instructed"` and say so in the
report.

## Roles

You are the **research director**. You talk to the user, research the client and its
audience with them, hold the private key that links answers to personas and variants, and write
the report. You never play a persona, never score and never code themes.

Sub-agents are used only where a worker must not know what you know.

| Role | Plugin agent | Tools | Gets | Never gets |
|---|---|---|---|---|
| Persona builder | `audience-focus-group:persona-builder` | none that reach files | approved blueprint row and quota | creative, measures, anchors |
| Interviewer | `audience-focus-group:interviewer`, one per persona and variant | Read, for its own image only | one persona, one stimulus card and its image path, the questions | other personas, other answers, other variants, strategy, anchors, scores |
| Scorer | `audience-focus-group:scorer`, 3 passes | none that reach files | anonymised answers, one anchor wording | persona, segment, variant, client goals, other passes |
| Analyst | `audience-focus-group:analyst` | none that reach files | anonymised answers by code | scores, rankings, the key |

Pass each worker its packet in the task prompt, never the conversation, memory or project files.

## How the isolation works

- **Paired monadic.** *Monadic*: every answer comes from a persona who has seen one variant
  only. *Paired*: every persona sees every variant, each time in a new sub-agent that is
  closed after it answers. Nobody's reaction to one variant is coloured by another, and each
  persona can still be compared with itself, which removes person-to-person noise.
  `aggregate.py` keeps each persona's answers together when it resamples.
- **Tools.** Only interviewers can open a file, and only with Read: they cannot list folders
  or search, so they cannot find the other variants. Every other worker gets everything it
  needs inside its packet.
- **Order.** Interviewers return their answers to you. You write `reactions.json` only after
  every interview has finished, and `key.json` after that, so nothing an interviewer could
  open holds another answer. The plan and stimulus files name variants by code only.

## Commands

- `/audience-focus-group`: new run, Steps 1–9.
- `/audience-focus-group resume`: read `state.md` in the latest run folder and continue.
- `/audience-focus-group calibrate`: run past tests with known real results through the
  panel and update the client's calibration status (`references/calibration.md`).

## Where files live

All in the connected folder:

```
clients/<client>/
  profile.md, calibration.json          reused across runs
  runs/YYYY-MM-DD-<slug>/
    inputs/      the user's creatives, any file names
    stimuli/     the same files renamed to random codes at Step 5
    ...          run files, listed in references/reporting.md
```

Never write client data into this skill's folder. Update `state.md` after every step.

---

## Steps

### 1. Discover the client (gate 1)

If a client profile exists, show its summary and ask whether anything changed. Otherwise
follow `references/client-discovery.md`: ask the user for the website, documents and market,
research the client, and fill in `templates/client-profile.md` with every point marked
**verified** (with source), **inferred** or **unknown**.

Show the profile and ask the user the 3–5 inferred or unknown points that matter for this test.
Save it. **Do not continue until they approve.**

### 2. Agree the objective and check it is worth it (gate 2)

Ask, in one message, skipping anything already answered:

1. **The decision:** pick one variant, drop weak ones, or improve one?
2. **The action** the variant should cause, in the client's terms: buy, download the app, book
   a demo, sign up, visit a store, share. This sets the intent measure.
3. **The variants:** 1–5 items, dropped into `inputs/`. Images as files; video as 4–8 key
   frames plus the script with voice-over and on-screen text; sound described in words.
4. **Where people will see it:** feed, TV break, pre-roll, poster, email, app store, landing page.
5. **Market and language** of the people being tested.
6. **Off-limits:** claims, competitors, topics.
7. **What is at stake:** roughly what production and media spend this decision steers, and
   whether the variants are already made.
8. **What success looks like:** for example "one variant wins on intent among first-time buyers".

Then run the worth-it check (`references/worth-it.md`) and recommend a run size, or a live
test instead. The user chooses.

Propose measures from `references/measures.md` (default: the action-intent measure plus one or
two that fit the variant type). Show the anchor sentences with `{action}` filled in.

Write `templates/research-plan.md` sections 1–3 and get approval.

### 3. Discover the audience (gate 3)

Follow `references/audience-discovery.md`: ask the user for customer segments, shares and
research they already have, then propose 2–5 segments with evidence labels and a blueprint
(`templates/audience-blueprint.md`), **based on evidence, with every assumption stated**. Ask
the user about the 3 assumptions that would change results most.

Weights: from the user's customer data or strategy. If none, equal weights, labelled as an
assumption.

Then start `persona-builder` once per segment, in parallel (`references/personas.md`), with
the panel size from the chosen run size. Show the blueprint and **3 sample personas** from
different segments. Ask: "Do these sound like your customers?" Fix and regenerate until approved.

### 4. Freeze the plan (gate 4)

Finish `templates/research-plan.md` and write `plan.json` with the frozen settings: run size,
measures and anchor wordings, questions, panel size, segments and weights, number of variants,
scorer passes, isolation mode, analysis rules.

Show the run plan: number of interviews (personas × variants), scorer passes and the
calibration status. **Wait for "go".** Nothing in the plan changes after this; a change means a
new run.

### 5. Stimulus cards

Give each variant a random code (`K7`, `Q2`), never A/B/C and never "new", "preferred" or the
creator. Rename its files from `inputs/` into `stimuli/<code>/` (`card.png`, or `frame-1.png`,
`frame-2.png` …) and record the original file names in `key.json` later. Write a neutral card
for each (`references/interviewer.md`, "Stimulus cards") into `stimuli.md`.

### 6. Interviews

Start one `interviewer` per persona × variant, in parallel. Each packet holds one persona
card, one stimulus card, the paths of that variant's files and the questions from
`references/interviewer.md`. Nothing else.

Collect the answers in your own context. When every interview has returned, give each answer a
random `response_id`, save `reactions.json`, then `key.json` (response → persona, segment,
variant, original file name). Check the answers (`references/interviewer.md`, "Checks") and
re-run a failing interview once.

### 7. Score and analyse, blind

The scripts are in `scripts/` beside this file; run them from this skill's folder. They need
Python 3.10+ and numpy (`pip install numpy` if it is missing).

1. **Anonymise:** build `scorer_input.json` with only `response_id`, `measure`, `text`.
   Shuffle. Mark answers that say nothing about a measure `inapplicable`; never score them as
   neutral.
2. **Analyst first:** start `analyst` on the anonymised answers grouped by code
   (`references/analysis.md`). Save its `themes.md` **before any score exists**.
3. **Scorers:** start 3 `scorer` passes in parallel, each with a different anchor wording
   (`references/scoring.md`). Merge: `python scripts/judge_merge.py --passes pass-1.json pass-2.json pass-3.json --output scores.json`.
4. **Aggregate:** `python scripts/aggregate.py --scores scores.json --key key.json --measure <m> [--weights weights.json] --output results-<m>.json`
   for each measure: means, top-2 shares, 95% intervals and a "clear" or "too close to call"
   verdict.
5. **Check the run:** `python scripts/validate.py --run <run folder>`. Fix any error before reporting.

### 8. Report

Write the report from `templates/report.md` and `references/reporting.md`: verdict, what was
tested, results by segment, what people noticed first, why (themes and quotes), fixes for
losing variants, calibration status, limits. Never claim more than the isolation mode and
calibration status allow.

### 9. Wrap up

In chat: the three-line verdict, links to the outputs, 2–3 concrete next steps, and one line on
calibration ("Uncalibrated: send me 5 past tests with known results to check the panel").
Record in `run_log.json` how long the run took. Mark `state.md` complete.

---

## Ground rules

- Call it an AI focus group everywhere. Never present results as consumer research.
- No statistical-significance language. Use the interval and "too close to call".
- Never invent client facts, audience data, benchmarks or results. Use what the user
  gives and what you verified in Step 1, and label the rest.
- Personas are composites. Never base one on a real customer, never put personal data into a
  persona, no real or famous people.
- If a step fails twice, say what failed and what you will try next, then carry on with what works.

## Files

| File | Read it |
|---|---|
| `references/client-discovery.md` | Step 1, researching the client with the user |
| `references/worth-it.md` | Step 2, whether to run, and which run size |
| `references/measures.md` | Steps 2 and 7, measures and anchor wordings |
| `references/audience-discovery.md` | Step 3, defining the audience with the user |
| `references/personas.md` | Step 3, persona builder packet |
| `references/agent-contracts.md` | before starting any sub-agent |
| `references/interviewer.md` | Steps 5–6 |
| `references/scoring.md` | Step 7 |
| `references/analysis.md` | Step 7 |
| `references/calibration.md` | `calibrate` command, and Step 4 |
| `references/reporting.md` | Step 8, and the run-folder file list |
| `templates/` | client profile, audience blueprint, research plan, report |
| `schemas/` | JSON shapes for personas, reactions, scores, benchmarks |
| `scripts/` | `judge_merge.py`, `aggregate.py`, `validate.py`, `calibrate.py` (numpy only) |
