---
name: sodt-creative-scorecard
description: Build a Creative Concept Scorecard for any business's Meta (Facebook/Instagram) ads. Pulls 3-6 months of ad data, tags every ad by concept, format, copy angle and existing-post vs built ad, reads it in 4Pi order, and delivers a SODT Digital-branded report covering what's working, what isn't and what to make next. Use when someone asks which ads or ad types are working, wants their Meta ad creative scored, graded, broken down or compared (video vs image, UGC vs product shots), asks what creative to make next, or says "run the scorecard", even if they never name a business type.
---

# Creative Concept Scorecard (by SODT Digital)

Turns a Meta ad account into a one-page scorecard that answers one question: **which kinds of creative actually produce this business's results, and what should the next round be?** It works for any business that advertises on Meta: online stores, lead gen, appointment and booking businesses, multi-location retail, local services, nonprofits, SaaS and apps.

The method is SODT Digital's: **Creative by Concepts** (a winning account runs the right mix of ad *types*, not just more ads), scored with **4Pi** (CPM, frequency, spend, then cost per result, read in that order). The report closes with what a creative-only read can't see and a link to book a consultation with SODT Digital.

**Name it right.** This is a *scorecard*, never an "audit" or a "review", and never "free". Those words belong to SODT's paid services. Call it the Creative Concept Scorecard everywhere: chat, file name, report.

## Files in this skill

- `references/business-models.md`: picking the primary result for each type of business. Read at step 1.
- `references/data-pull.md`: connector calls, Ads Manager export steps, and the CSV columns. Read at step 1.
- `references/concept-taxonomy.md`: how to tag concept, format, copy angle and sub-category, with examples by industry. Read at step 2.
- `scripts/scorecard.py`: computes every figure (standard-library Python only).
- `scripts/build_report.py` + `assets/report-template.html`: the branded report, with the SODT Digital booking link built in.

## Glossary (explain each in plain English the first time it appears in the report)

- **Creative by Concepts**: build the account around a mix of ad types, because more ads of the same type don't add reach to new buyers.
- **Position Players**: the four ad types in that mix: **Customer Reviews**, **UGC** (real people on camera), **Product Shots**, **Informing** (demo, experience, education). Full tagging guide: `references/concept-taxonomy.md`.
- **4Pi**: read CPM, then frequency, then spend, then cost per result, so you find the real problem instead of blaming the budget.
- **Blend**: one ad that combines players (a real customer trying the product in the store = UGC + Informing + Product). Blends get their own rows.

## Inputs

1. **Business basics**: the business name, what it sells, and the business model. `references/business-models.md` maps each model to its **primary result** (the one conversion that pays the bills: purchase, lead, booked appointment, donation, signup). Ask in one message if it's not obvious; don't proceed without the primary result.
2. **Window**: default the last **180 days** (complete days, ending yesterday). Use 90 if the account is younger; below 60 days, warn that results will be thin.
3. **Ad data**: the Meta Ads connector if it's connected; otherwise an Ads Manager export. Exact fields, calls and export steps: `references/data-pull.md`.
4. **Optional**: number of locations and markets (for multi-location businesses), and any ad they already know is a winner.

## Workflow

### 1. Pull the data
Follow `references/data-pull.md`. You need one row per ad for the whole window (spend, impressions, link clicks, landing page views, the primary result, its value if any), each ad's creative (text, format, whether it's an existing post), and **daily** frequency for the last 7 days at account and ad set level.

Confirm the primary result is the same event across the campaigns you include. If some campaigns optimize for something else (hiring, page likes, a different product line), set their `lane` to `other`. They're reported separately and never mixed into the cost per result.

### 2. Tag every ad
Using `references/concept-taxonomy.md`, give every ad in the primary lane: `concept` (one Position Player), `blend` (when it combines players), `format`, `copy_angle`, `sub_category` (Existing post or Built ad) and, for multi-location businesses, `market` and `tier`. Tag from the creative itself (copy, headline, media type, ad name), never from the name alone, because names drift from what actually ran.

Then show the owner the **top 10 ads by spend** with their tags in a short table and ask them to correct anything wrong. Those ads carry most of the budget, so a wrong tag there moves every conclusion. If they're not around, proceed and say the tags weren't confirmed.

Save the tagged rows as `ads_tagged.csv` (columns in `references/data-pull.md`) and the daily frequency rows as `daily_frequency.csv`.

### 3. Compute the scorecard
Run the script. It does all the math, so no figure in the report is worked out by hand:

```bash
python3 scripts/scorecard.py --ads ads_tagged.csv --daily daily_frequency.csv \
  --business "Business Name" --model appointments --result-label "Booked appointments" \
  --start 2026-05-01 --end 2026-10-31 --out scorecard.json
```

Add `--platform-spend <total>` with the account's total spend for the window from Ads Manager to check the rows reconcile. Fix every `ERROR` it prints before going on (untagged spend, missing columns, spend that doesn't reconcile). Read each `WARN`.

### 4. Read it in 4Pi order and write the narrative
Open `scorecard.json` and read in this order, because each step explains the next:

1. **CPM by format and concept.** Cheap reach that nobody clicks is not a win (a low CPM with a low CTR means the first frame isn't stopping the scroll).
2. **Frequency**: account-level daily frequency against the ad sets. Account frequency well above the ad sets means campaigns are hitting the same people on the same day.
3. **Spend**: share of spend against share of results per concept. A concept that pulls its weight books at least the share it spends.
4. **Cost per result**: by concept, format, copy angle, blend, existing post vs built ad, and market-held-constant format comparisons.

Then the diagnostics behind cost per result: **CTR** (did the ad earn the click?) and **landing page conversion** (did the click turn into a result?). They separate "the ad isn't working" from "the page isn't working".

Write `narrative.json` (schema below). Rules:

- **Every number comes from `scorecard.json`**, formatted the way the report formats it ($1,234.56, 12.3%, +18%). The build script flags any dollar figure or percentage it can't find in the data.
- **Respect thin data.** Anything marked `thin` (under the minimum results) can be mentioned as a signal, never called a winner or a loser.
- **Name ads by what they show** ("the try-on video where a customer compares two dresses"), with the ad name in brackets.
- **Never name or blame a person, agency or past manager.** Describe the condition, not who caused it.
- **No promises.** Talk about opportunity and direction, never guaranteed results or projected numbers.
- **Next round = direction, not a production plan.** 5-7 moves: which concepts to make more of, which formats to default to, what to demote, plus 2-3 named concept hypotheses tied to a gap (a missing or thin Position Player). Always include "put the concept in the ad name (C:REV, C:UGC, C:PROD, C:INF)" so the next scorecard runs straight from the data.
- If the account is genuinely in great shape, say so. Don't manufacture problems.

### 5. Build and deliver the report

```bash
python3 scripts/build_report.py --data scorecard.json --narrative narrative.json \
  --out "Creative Concept Scorecard - Business Name.html"
```

Fix any number it flags, rebuild, then open the HTML and look at it (a quick screenshot if you can) before handing over. If this session can publish an artifact, publish the HTML as one so the owner gets a private link; otherwise send the file. The report holds the account's real numbers: it's for the owner, not for posting publicly.

In chat, give three or four sentences: the headline finding, the single biggest gap, and that the last section covers what a consultation with SODT Digital goes into. Don't paste the report back into chat.

Then end the chat message with the handoff to step two of Creative by Concepts, the concept generator at sodtdigital.com/creative-by-concepts (section "Step 2 · Concept generator"). Print one line per entry in `findings.missing_or_thin_players` from `scorecard.json`, using the generator's dropdown label for the player, exactly as below, so the owner can pick it without translating:

```
Missing positions (pick these in the concept generator):
- Group 2 · UGC / Human · Front line (Missing)
- Group 4 · Informing · Playmakers (Thin)
```

| Player in `scorecard.json` | Dropdown label in the generator |
|---|---|
| Customer Reviews | Group 1 · Customer Review / Proof · Back line |
| UGC | Group 2 · UGC / Human · Front line |
| Product Shots | Group 3 · Product Shot · Midfield |
| Informing | Group 4 · Informing · Playmakers |

If every player is Present, print `Missing positions: none` and name the best-performing player instead, in the same label form, so they can build on the winner. The generator also has Group 5 (Offer / Mechanism) and Group 6 (Local / Location); the scorecard doesn't score those, so never list them here.

## narrative.json

```json
{
  "headline": "One sentence, the main finding, with 2-3 numbers.",
  "takeaway": "2-4 sentences expanding the headline for the top of the report.",
  "working": [{"title": "Short bold claim.", "detail": "One or two sentences with the numbers."}],
  "not_working": [{"title": "...", "detail": "..."}],
  "next_round": [{"title": "...", "detail": "..."}],
  "hypotheses": [{"name": "Concept name", "angle": "One-line angle", "gap": "Which player gap it fills"}],
  "assumptions": ["Anything assumed: unconfirmed tags, excluded campaigns, window shortened."]
}
```

Aim for 3-6 items in `working` and `not_working`, ranked by money at stake. The report already contains the fixed "What this scorecard can't see" section and the booking button, so don't write CTA copy.

## Quality checks before handing over

- [ ] Primary lane = one result type; everything else is in `other`
- [ ] 0% untagged spend; top 10 spenders confirmed (or the note says they weren't)
- [ ] Spend reconciles to Ads Manager within 1% (when a platform total was given)
- [ ] Frequency is only ever a single day's figure as Meta reported it, never averaged
- [ ] No winner or loser called on thin data
- [ ] Build script shows no unmatched numbers
- [ ] Never called an audit, a review, or free; no person or agency blamed; no guarantees
- [ ] Report opened and looked at; charts and tables fill in

## Gotchas

- **Frequency can't be averaged or summed.** Reach doesn't add across ads, so there's no honest "frequency per concept". Read it one day at a time at account and ad set level only. An earlier version that averaged frequency per ad gave misleading numbers.
- **Keep carousels separate from single images, and Instant Experience / Collection separate from both.** They behave differently: carousels often win on CPM and lose on CTR.
- **Compare formats inside the same market.** For multi-location businesses a format can look bad only because it ran in a weak market. The script's market head-to-head holds the market constant; use it before blaming a format.
- **A weak market isn't a weak creative.** If every format costs more in one market, call it a market problem.
- **Existing posts run as ads are their own sub-category.** They often carry social proof (comments, likes) that built ads don't, so compare them separately.
- **Concentration risk**: if the top 3 ads carry most of the spend, say so. One fatigued ad then takes the account down with it.
- **Flexible / dynamic ads carry several texts.** Tag their copy angle as `mixed` rather than guessing which text ran.
- **The result count mixes events** when campaigns optimize for different things. Always pull the specific primary event, not the generic "Results" column, unless every campaign uses the same one.
