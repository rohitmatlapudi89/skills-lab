# Skills lab

Agent skills I build outside client work: generic, client-agnostic, and written so anyone can
adapt them. Each folder is one plugin: a skill in the Agent Skills format (a `SKILL.md` plus references and
scripts) and any sub-agents it needs, for Claude Code and Claude Cowork.

| Skill | What it does |
|---|---|
| [audience-focus-group](audience-focus-group/) | An AI focus group for any business: learns the client and its customers with the user approving each step, interviews each AI persona in isolation about 1–5 variants (the real images, not descriptions), scores the answers blind, and reports which variant works for which audience and why |

## audience-focus-group in brief

> **Where it works: only in Claude Code, or in Claude Cowork with a connected folder.**
> It does **not** work in claude.ai chat or Projects. It needs sub-agents, so that every
> interview and scoring pass runs blind, and a folder, where you drop the creatives and the run
> keeps its files. If you start it anywhere else, it stops and tells you so.

**Flow:** client discovery → objective, worth-it check and run size → audience blueprint and
sample personas → frozen plan → isolated interviews → blind themes and scoring → report. The user
approves four gates before anything runs.

**Is it worth it?** Before planning a run, the skill checks whether a live A/B test would answer
the question for less (for example two finished Meta ads with budget behind them). If the panel
earns its cost, it recommends a run size: Quick (10 personas per segment), Standard (30) or Full
(Standard run twice).

**Paired monadic:** every persona sees every variant, each time in a new sub-agent that sees one
variant only and is closed after it answers. Nobody's answer is coloured by another variant, and
each persona can still be compared with itself.

**Locked-down agents:** the plugin adds four sub-agents. Interviewers can open only the image files
named in their packet; the persona builder, scorers and analyst cannot open any file.

**Method:** personas answer in words; a separate scorer agent, which never knows who wrote an
answer or which variant it is about, maps each answer onto five anchor sentences. Three passes
with different anchor wordings are averaged.

**Honest about accuracy:** results are labelled *uncalibrated* until the panel has been run blind
on past tests with known real outcomes (`calibrate` command), and the report states what was checked.

**Scripts** (Python 3.10+, numpy only): merge scorer passes, aggregate with bootstrap intervals and
a "too close to call" rule, validate a run for information leaks, and calibrate against real results.

```
audience-focus-group/
  .claude-plugin/plugin.json
  agents/                persona-builder, interviewer, scorer, analyst
  skills/audience-focus-group/
    SKILL.md             the research director's steps
    references/          one file per step
    templates/           client profile, audience blueprint, research plan, report
    schemas/  scripts/
  tests/
```

```bash
cd audience-focus-group
pip install -r requirements.txt
python -m pytest tests
```

## Install

This repo is a plugin marketplace.

- **Claude Code:**
  ```
  /plugin marketplace add rohitmatlapudi89/skills-lab
  /plugin install audience-focus-group@skills-lab
  ```
- **Claude Cowork:** in **Customize**, add `rohitmatlapudi89/skills-lab` as a marketplace and
  install `audience-focus-group`. Connect a folder before you start a run.

Installing the plugin also makes the skill visible in claude.ai chat, but it will not run there.

## Licence

MIT. See [LICENSE](LICENSE).
