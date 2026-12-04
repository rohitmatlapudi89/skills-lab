# Agent contracts

The lead passes each worker an explicit packet and nothing else: not the conversation, not
memory, not project files, not other workers' output. If a worker needs a fact, the lead adds
that fact to the packet.

Instructions alone cannot guarantee isolation. Where the host lets you limit a sub-agent's tools
or files, give each worker only what its row allows. Record what the host actually supported in
`run_log.json` (`isolation_mode`: `isolated` or `single-agent`).

| Role | Receives | Must not receive | Returns |
|---|---|---|---|
| Business researcher | client name, website, supplied documents, market | variants, preferred variant, results | client profile with verified / inferred / unknown labels |
| Audience researcher | approved profile, the action, market, customer data | variants, preferences, results | segments, blueprint, weights, assumptions |
| Persona builder | one blueprint row, quota, ID range, language | variants, measures, anchors, client goals | persona cards (schemas/persona.schema.json) |
| Interviewer | one persona card, one stimulus card, the questions | other personas, other answers, other variants, strategy, anchors, scores, which variant is preferred | one reaction (schemas/reaction.schema.json) |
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
exposure order. Only the lead reads it, and only after scoring and theme coding are finished.
