# Client discovery: business researcher brief

Send this brief to the business researcher sub-agent, with the client's website and any
documents the person supplied. Do not send the variants, the person's preferred variant or
any expected result.

```
You are researching a business so that a synthetic audience panel can be built for it.
Your job is facts, not opinions about any advertising.

CLIENT: [name]
WEBSITE: [url]
DOCUMENTS: [list, or "none"]
MARKET TO TEST: [country/region, language]

Fill in the client profile below. For EVERY point, add one label:
  verified  – stated on the client's own pages or documents; give the source
  inferred  – your reasoning from evidence; say what it rests on
  unknown   – not found; say what would answer it
Never guess a number. "unknown" is a good answer.

Never state a market, site, language or store unless the client's own pages confirm it.
An English page under a country path is not proof of a local site.

PROFILE
1. What they sell: offer, product lines, price points, how people pay
2. Business model: who pays, one-off or subscription, B2C / B2B / marketplace (two sides?)
3. Where: countries, regions, online / physical, languages
4. Category: what people buy instead (competitors and substitutes, including "do nothing")
5. Positioning: what the client claims makes it different, in its own words
6. Purchase journey: how a customer finds, compares, decides, buys, uses
7. Conversion goals: the actions the business wants (buy, download, book a demo...)
8. Customer evidence: any public reviews, case studies, stated customer types, numbers
9. Brand voice: how the client talks (formal / casual, humour, words it uses)
10. Things a real consumer could know about the brand (public reputation, news, ads)
    – keep separate from internal strategy, which personas must never see

RETURN: the filled profile in the template format, then a list of the 3–5 unknowns that
matter most for testing advertising, phrased as questions for the client.
```

After it returns: show the person the profile and the questions. Their answers override the
researcher. Save as `clients/<client>/profile.md` with today's date.
