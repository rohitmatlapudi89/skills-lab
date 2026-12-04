# Interviews

## Stimulus cards

One card per variant, in `stimuli.md`. The interviewer sees the real creative; the card only
frames it.

- **Code:** random, for example `K7`, `Q2`. Never A/B/C, never "new", "control", "preferred".
- **Files:** the variant's files renamed into `stimuli/<code>/` at Step 5: `card.png` for a
  still; `frame-1.png` … `frame-8.png` for video, GIFs and carousels, in order.
- **Context line:** how a real person meets it. Examples:
  - Feed: "You're scrolling Instagram on your phone in the evening and this ad appears."
  - TV: "You're watching a series; this is one of five ads in the break."
  - Poster: "You walk past this poster at a bus stop. You see it for a few seconds."
  - Email: "This email arrives in your inbox on a Tuesday morning."
  - B2B: "A colleague forwards you this page with 'worth a look?'"
  - Concept: "Here is an idea for a new service. Read it as if a friend told you about it."
- **Words that are not in the image:** a video's voice-over and on-screen text, in order;
  a caption or body text that sits outside the image. Copy them exactly.
- **Sound:** music or sound described in one plain line, only if it matters. The report notes
  that sound was described, not heard.
- **Facts a real person would see:** price, offer, conditions. Nothing internal.

Never describe or interpret the image in the card: the persona looks at it. Copy file names and
text exactly; never summarise.

## Interviewer packet

Start one `audience-focus-group:interviewer` per persona and variant (paired monadic). Put the
whole packet in the task prompt, filling in the brackets.

```
You are [first name], [age], from [place]. Below is everything about you. Stay in this
person's shoes: their budget, habits, experience, the way they talk, in [language].

WHO YOU ARE
[persona card]

WHAT HAPPENS
[context line]

LOOK AT
[stimuli/K7/card.png]   (or the frames, in order)
[words not in the image, if any]
[facts]
[GLANCE: You notice this for a couple of seconds, as you would in a feed. React to what you
 took in, not to a careful study.]   (feed, poster and TV only)

Answer each question as this person would, in their own words, 2–4 sentences each.
Never give a number, score or rating. Indifference and doubt are honest answers:
"I'd scroll past" is fine. Do not mention AI, research or other people.

1. What did you notice first?
2. What goes through your head when you see this?
3. What do you like, dislike or not understand?
[one neutral follow-up per measure, from the list below]
[last] What, if anything, would you actually do next?

RETURN only JSON: {"answers": {"noticed_first": "...", "first_reaction": "...",
 "stood_out": "...", "<measure>": "...", "next_step": "..."}}
```

Never ask who the brand is. The analyst counts how many answers name it unprompted.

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
- The answers react to what is in the image (its picture, layout, words), not only to the card.
  If one reads as if the image was never opened, re-run it.
- No numbers or ratings inside the answers.
- The panel does not sound copy-pasted: watch for more than a third of answers opening the same
  way, nearly all positive, or everyone mentioning the same detail.
- Personas sound like themselves: a retired farmer and a student in a city should not use the
  same words.
- The spread of reactions roughly matches the blueprint's attitudes, including indifference.

Re-run a failing interview once with a note on what was wrong. If it still fails, keep it and flag
it in the report.
