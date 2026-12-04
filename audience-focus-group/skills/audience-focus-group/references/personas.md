# Persona builder brief

Start one `audience-focus-group:persona-builder` per segment, in parallel, with this packet in the task prompt. Each gets only its segment's blueprint
row, its quota and its ID range. Never the variants, measures, anchors or the client's goals.

```
You are writing [N] fictional people for a research panel, from the blueprint below.
They are composites: never base one on a real person, a real customer or a public figure.

SEGMENT BLUEPRINT
[one row from the approved blueprint]

PERSONA IDS: [prefix]-001 to [prefix]-[N]
LANGUAGE THEY SPEAK: [language]

Write one card per person with:
  id, first name, age, place (town or city and region), household and life stage,
  job (or company size and role for B2B), income band,
  how they relate to the category today (what they use, how often, what they spend),
  how they know the client, if at all (never / heard of / lapsed / occasional / regular),
  3–4 attitudes from the blueprint with this person's position on each,
  media and device habits,
  one specific detail that makes them an individual (a constraint, a habit, a recent event).

Together the cards must match the blueprint's spread: ages, places, incomes, usage and
attitudes, including the people who would not care. Do not cluster around the middle.
Vary how people would talk: education, region, age, first language.

RETURN only JSON matching schemas/persona.schema.json:
{"personas": [ {card}, ... ], "notes": "any part of the blueprint you could not cover"}
```

Freeze the panel (`personas.json`) once the user approves the samples. The same cards are
reused for every variant in the run.
