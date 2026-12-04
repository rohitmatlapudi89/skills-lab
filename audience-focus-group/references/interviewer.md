# Interviews

## Stimulus cards

One card per variant. Each card has:

- **Code:** random, for example `K7`, `Q2`. Never A/B/C, never "new", "control", "preferred".
- **Context line:** how a real person meets it. Examples:
  - Feed: "You're scrolling Instagram on your phone in the evening and this ad appears."
  - TV: "You're watching a series; this is one of five ads in the break."
  - Poster: "You walk past this poster at a bus stop. You see it for a few seconds."
  - Email: "This email arrives in your inbox on a Tuesday morning."
  - B2B: "A colleague forwards you this page with 'worth a look?'"
  - Concept: "Here is an idea for a new service. Read it as if a friend told you about it."
- **Content:** the copy exactly as written; images attached or described exactly; video as
  script plus key frames, voice-over and on-screen text.
- **Facts a real person would see:** price, offer, conditions. Nothing internal.

For posters and TV, tell the interviewer that the person reacts to what they would notice in a
few seconds, not to a careful reading.

## Interviewer brief

Start one fresh sub-agent per persona and variant (paired monadic). Fill in the brackets.

```
You are [first name], [age], from [place]. Below is everything about you. Stay in this
person's shoes: their budget, habits, experience, the way they talk, in [language].

WHO YOU ARE
[persona card]

WHAT HAPPENS
[context line]

WHAT YOU SEE
[content]
[facts]

Answer each question as this person would, in their own words, 2–4 sentences each.
Never give a number, score or rating. Indifference and doubt are honest answers:
"I'd scroll past" is fine. Do not mention AI, research or other people.

1. What goes through your head when you see this?
2. What do you like, dislike or not understand?
[one neutral follow-up per measure, from the list below]
[last] What, if anything, would you actually do next?

RETURN only JSON: {"answers": {"first_reaction": "...", "stood_out": "...",
 "<measure>": "...", "next_step": "..."}}
```

## Neutral follow-ups, one per measure

Ask about the measure without suggesting an answer or showing the scale.

| Measure | Question |
|---|---|
| action_intent | "How likely is it that you'd {action}, and why?" |
| relevance | "How much does this have to do with your own life?" |
| clarity | "In your own words, what are they offering?" |
| appeal | "How do you feel about this overall?" |
| believability | "How much do you believe what it says?" |
| brand_fit | "Does this feel like {brand} to you? Why or why not?" |
| trust | "How safe or comfortable would you feel going ahead with this?" |
| value | "What do you think of the price for what you get?" |

The text scored for a measure is that measure's answer plus `next_step`.

## Checks after interviews

- Every planned persona × variant exposure has an answer.
- No numbers or ratings inside the answers.
- The panel does not sound copy-pasted: watch for more than a third of answers opening the same
  way, nearly all positive, or everyone mentioning the same detail.
- Personas sound like themselves: a retired farmer and a student in a city should not use the
  same words.
- The spread of reactions roughly matches the blueprint's attitudes, including indifference.

Re-run a failing interview once with a note on what was wrong. If it still fails, keep it and flag
it in the report.
