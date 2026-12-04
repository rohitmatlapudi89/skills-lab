# Measures and anchor wordings

Each measure has five anchor sentences from a clear "no" (1) to a clear "yes" (5), written in
the first person, short and plain. Each measure has **three wordings**; each scorer pass uses a
different one, so no single phrasing drives the result.

Fill `{action}` with the action agreed in Step 2, in the person's words as a customer would say
it: "buy it", "download the app", "book a demo", "sign up for a trial". Fill `{brand}` with the
client's name. Show the filled anchors to the person at gate 2. Freeze them in `plan.json`.

If the personas answer in another language, the scorer reads the answers in that language
against these English anchors; do not translate the answers.

Default measures by variant type:

| Variant type | Measures |
|---|---|
| Ad, poster, social post, video script | `action_intent` + `relevance` |
| Claim or headline | `clarity` + `believability` |
| Brand campaign or new look | `appeal` + `brand_fit` + `relevance` |
| Product or feature concept | `appeal` + `clarity` + `action_intent` |
| Price or offer | `action_intent` + `value` |
| Email, push, landing page | `action_intent` + `clarity` |
| Anything about safety, money or data | add `trust` |

If the person wants a measure not listed, write three wordings in the same style and show them.

## action_intent: would they do the thing

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | I definitely wouldn't {action}. | There's no way I'd {action} after this. | This makes me less likely to {action}. |
| 2 | I probably wouldn't {action}. | I doubt I'd {action}. | It doesn't really make me want to {action}. |
| 3 | I'm not sure whether I'd {action}. | Maybe, maybe not. | I might {action}, I might not. |
| 4 | I'd probably {action}. | I'm fairly likely to {action}. | I'd lean towards {action}. |
| 5 | I'd definitely {action}. | I'd {action} straight away. | I'm keen to {action} as soon as I can. |

## relevance: is it for someone like them

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | This isn't for someone like me at all. | This has nothing to do with my life. | This is clearly aimed at other people. |
| 2 | Mostly not for me. | It's not really aimed at me. | Only a small part of this fits me. |
| 3 | Partly relevant to me. | Some of it fits me, some doesn't. | It's relevant in some ways. |
| 4 | Quite relevant to my life. | This fits my situation pretty well. | I can see myself in this. |
| 5 | This feels made for me. | This is exactly my situation. | It's as if they had me in mind. |

## clarity: do they get it

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | I have no idea what this is about. | I don't understand what they're offering. | This makes no sense to me. |
| 2 | I'm confused about what they mean. | I'm not sure what they're trying to say. | It's hard to tell what this is. |
| 3 | I roughly get it. | I get the general idea. | I think I understand, more or less. |
| 4 | It's clear what they're offering. | I understand what this is. | The message comes across clearly. |
| 5 | Instantly clear what it is and why I'd want it. | I got it straight away, and why it matters to me. | Crystal clear, no explanation needed. |

## appeal: do they like it

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | I don't like this at all. | I really dislike this. | This puts me off. |
| 2 | Not really my thing. | I'm not keen on this. | I don't think much of it. |
| 3 | It's okay, nothing special. | It's fine, I don't feel strongly. | Neither here nor there. |
| 4 | I quite like this. | This is pretty good. | I like it. |
| 5 | I really love this. | This is great, I love it. | I'm genuinely excited by this. |

## believability: do they believe it

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | I don't believe this at all. | This is just not true. | I'd never trust a claim like this. |
| 2 | I have serious doubts. | I'm quite sceptical. | I find this hard to believe. |
| 3 | Could be true, could be marketing. | I'm not sure whether to believe it. | Maybe, but I'd want proof. |
| 4 | I mostly believe it. | That sounds believable. | I think it's probably true. |
| 5 | I completely believe this. | I'm sure this is true. | I trust this claim fully. |

## brand_fit: does it feel like the brand

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | This doesn't feel like {brand} at all. | I'd never guess this was {brand}. | This goes against what {brand} is. |
| 2 | Feels a bit off for {brand}. | Not very {brand}. | It doesn't quite fit {brand}. |
| 3 | Could be any brand. | It could be from anyone. | Nothing about it says {brand} to me. |
| 4 | Feels like {brand}. | That sounds like {brand}. | I'd recognise this as {brand}. |
| 5 | Unmistakably {brand}. | This is {brand} through and through. | Only {brand} would do this. |

## trust: would they feel safe

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | This would make me feel less safe. | This worries me. | I'd trust them less after this. |
| 2 | It doesn't make me feel any safer. | I'm still uneasy. | It doesn't reassure me. |
| 3 | Not sure whether I'd feel safer. | I can't tell if this is safe. | It might reassure me, it might not. |
| 4 | I'd feel safer with this. | This reassures me. | I'd trust them more after this. |
| 5 | I'd feel completely safe. | I'd have no worries at all. | I'd trust this fully. |

## value: is it worth the price

| | Wording 1 | Wording 2 | Wording 3 |
|---|---|---|---|
| 1 | This is a rip-off. | Far too expensive for what it is. | I'd never pay that. |
| 2 | It's overpriced. | A bit too expensive for me. | I don't think it's worth it. |
| 3 | The price seems about right. | Not cheap, not expensive. | I'm not sure if it's worth it. |
| 4 | That's good value. | Fair price for what you get. | I think it's worth the money. |
| 5 | That's a great deal. | Excellent value. | I'd be happy to pay that. |
