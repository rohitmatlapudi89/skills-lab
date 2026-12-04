# Agent contracts

Client and audience discovery are steps the research director does with the user
(`client-discovery.md`, `audience-discovery.md`), so they have no contract here.

The research director passes each worker an explicit packet and nothing else: not the conversation, not
memory, not project files, not other workers' output. If a worker needs a fact, the research director adds
that fact to the packet.

## The plugin agents

The plugin ships one agent per role, in `agents/`. Claude Code enforces their tool lists:

| Agent | `tools` | Why |
|---|---|---|
| `audience-focus-group:persona-builder` | `TaskStop` | needs no files; an agent must have at least one tool, and TaskStop reaches nothing |
| `audience-focus-group:interviewer` | `Read` | opens its own image files; cannot list folders or search, so cannot find other variants |
| `audience-focus-group:scorer` | `TaskStop` | everything is in its packet |
| `audience-focus-group:analyst` | `TaskStop` | everything is in its packet |

Record in `run_log.json` which you used: `isolation_mode: "enforced"` with the plugin agents,
or `"instructed"` with general sub-agents when the plugin agents are not available. The report
says which.

| Role | Receives | Must not receive | Returns |
|---|---|---|---|
| Persona builder | one blueprint row, quota, ID range, language | variants, measures, anchors, client goals | persona cards (schemas/persona.schema.json) |
| Interviewer | one persona card, one stimulus card with its file paths, the questions | other personas, other answers, other variants, strategy, anchors, scores, which variant is preferred | one reaction (schemas/reaction.schema.json) |
| Scorer (per pass) | anonymised answers (response_id, measure, text), one anchor wording | persona, segment, variant, client goals, other passes | points per answer and measure |
| Analyst | anonymised answers, neutral measure definitions | scores, rankings, the key, preferred variant | themes with counts and quotes |

## Packets

**Interviewer packet**
```json
{"persona": {...one card...},
 "stimulus": {"code": "K7", "context": "...", "content": "...", "facts": "..."},
 "questions": ["...", "..."],
 "language": "..."}
```
The stimulus code is random per run. The interviewer never learns how many variants exist.

**Scorer packet**
```json
{"measures": {"action_intent": ["I'd definitely not book a demo.", "...", "...", "...", "..."]},
 "answers": [{"response_id": "r-4f1c", "measure": "action_intent", "text": "..."}]}
```

**Analyst packet**
```json
{"measures": {"action_intent": "Would they book a demo"},
 "answers": [{"response_id": "r-4f1c", "text": "..."}]}
```

## The key

`key.json` maps each `response_id` to persona, segment, variant, stimulus code, run number and
exposure order. Only the research director reads it, and only after scoring and theme coding are finished.
