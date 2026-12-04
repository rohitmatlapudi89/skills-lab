# Is it worth running? (Step 2)

A run starts hundreds of sub-agents. Before planning one, check that it is the cheapest good
way to answer the user's question, and recommend a run size. The user decides.

## Recommend a live test instead when all of these hold

- The variants are already made.
- The channel can split-test them cheaply: Meta, Google, TikTok, email, a landing page.
- There is enough budget or traffic to get a result in days.
- A wrong pick costs little: the spend behind it is small or easy to move.

Say so plainly: "A live A/B test will give you real evidence for less. If you have more than two
versions, a Quick run can pick the two worth testing."

## The panel earns its cost when any of these hold

- **Before production money is spent:** scripts, storyboards, concepts, mock-ups.
- **Many options:** narrowing 4–5 versions to the 2 worth making or testing live.
- **Slow or costly to test live:** TV, outdoor, packaging, pricing, naming, a brand campaign.
- **Hard-to-reach audiences:** niche B2B buyers, people who left, people who never bought.
- **A live test is risky:** sensitive topics, a claim that could backfire in public.

## Run sizes

| Size | Personas | Measures | Use it for |
|---|---|---|---|
| **Quick** | 10 per segment, up to 3 segments | 1 | narrowing many options; early concepts. Expect "too close to call" more often |
| **Standard** | 30 per segment | 1–2 | a real choice between finished options. The default |
| **Full** | Standard, run twice with a second panel from the same blueprint | 1–3 | a decision that steers large production or media spend; reports whether the winner held in both runs |

Interviews = personas × variants. Show that number with the recommendation, for example
"Standard: 90 personas × 2 ads = 180 interviews, plus 3 scorer passes."

## Record it

Write the stake the user gave, the recommendation, and the size they chose into
`research-plan.md` section 1 and `plan.json` (`run_size`). After the run, `run_log.json` records
the number of sub-agents started and how long the run took, so future recommendations can quote
real figures.
