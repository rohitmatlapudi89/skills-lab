# Skills lab

Agent skills I build outside client work: generic, client-agnostic, and written so anyone can
adapt them. Each folder is one skill in the Agent Skills format (a `SKILL.md` plus references and
scripts), usable in Claude Code, Claude Cowork and claude.ai.

| Skill | What it does |
|---|---|
| [audience-focus-group](audience-focus-group/) | An AI focus group for any business: learns the client and its customers with the user approving each step, interviews each AI persona in isolation about 1–5 variants, scores the answers blind, and reports which variant works for which audience and why |

## audience-focus-group in brief

**Flow:** client discovery → objective and measures → audience blueprint and sample personas →
frozen plan → isolated interviews → blind themes and scoring → report. The user approves four gates
before anything runs.

**Method:** personas answer in words; a separate scorer agent, which never knows who wrote an
answer or which variant it is about, maps each answer onto five anchor sentences. Three passes
with different anchor wordings are averaged. Based on Maier et al. (2025),
[arXiv:2510.08338](https://arxiv.org/abs/2510.08338).

**Honest about accuracy:** results are labelled *uncalibrated* until the panel has been run blind
on past tests with known real outcomes (`calibrate` command), and the report states what was checked.

**Scripts** (Python 3.10+, numpy only): merge scorer passes, aggregate with bootstrap intervals and
a "too close to call" rule, validate a run for information leaks, and calibrate against real results.

```bash
cd audience-focus-group
pip install -r requirements.txt
python -m pytest tests
```

## Install a skill

- **Claude Code:** copy the skill folder into `~/.claude/skills/` (or a project's `.claude/skills/`).
- **Claude apps:** zip the skill folder and upload it under Settings → Capabilities → Skills.

## Licence

MIT. See [LICENSE](LICENSE).
