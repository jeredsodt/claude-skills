---
name: sodt-ad-audit
description: "Run a SODT Digital 90-day Meta ad audit end to end: pull daily data, classify spend into the four business objectives, validate it three ways, and author the 8-sheet workbook with all insights. Use for ad audits, account audits, or audit prep for a prospect or client."
---

# SODT Digital Meta Ad Audit

Produce a delivered Meta ad audit: an 8-sheet workbook plus everything needed for a 60–90 minute delivery call. Charley Tichenor's MBA methodology, SODT execution layer.

**Read first:** the project docs `claude/SD-Ad-Audit-SOP.md` (executable procedure) and `claude/SD-Ad-Audit-Master-Reference.md` (framework, insight formula, language bank). Read them with the Projects tool at the start of every audit — they are the source of truth and this file is the operating summary.

## The standard

**Every number reconciles three ways before a single insight is written.** An audit with a reconciliation error is not a late audit, it is a lost client. If validation fails, stop and fix it — never write insights on unvalidated data.

## Step 1 — Establish variant and context

Ask for, or confirm from the brief:

- Client name, ad account, date window (default: last 90 days / 3 complete months)
- **Variant A (purchase/ecommerce)** or **Variant B (lead gen / high-ticket)**
- AOV, COGs, **allowable CPA**, LTV and transaction count
- Primary products, growth goals, other channels running
- Who runs the account now, and how the client feels about them

That last item decides insight voice in Step 6. Client distrusts the incumbent → question form is available. Incumbent is a friend, or is the client → statement form only.

If the client hasn't supplied the business numbers, proceed and flag what's missing. Say so in the output rather than inventing figures.

## Step 2 — Get the data

**Preferred: Meta API.** Use the META connector. Daily time increment, ad-set level:

- Variant A: `date_start, campaign_name, adset_name, spend, purchases, purchase_value`
- Variant B: `date_start, campaign_name, adset_name, spend, <lead action>, conversion_value`

Also retrieve per ad set, for Step 3: **included and excluded audiences**, bid strategy, budget type (CBO/ABO), attribution setting, and ad count.

If the connector returns an auth error, say in one line that META needs the user to sign in again in their claude.ai connector settings, then use the fallback. Don't retry the connector in the same run.

**Fallback: manual export.** Ask for a daily-granularity Ads Manager export (.xlsx/.csv) with: Campaign Name · Ad Set Name · Amount Spent · Purchases or Leads · Conversion Value, broken down by Day.

Process the data in code (pandas), not by hand. When a value column contains zeros, confirm you are summing, not counting.

## Step 3 — Classify into four buckets

Every campaign goes into exactly one of:

| Bucket | Workbook columns |
|---|---|
| Full Funnel Ads | I–P |
| Creative/Strategic Testing | Q–X |
| Sales/Promotions | Y–AF |
| Retargeting | AG–AN |

**Classify by inspection, never by name.** Naming is a hypothesis; the audience builder is the evidence.

The Full Funnel test: *does this campaign segment an audience that is leveraged somewhere else in the account?*

- Excludes only recent purchasers → **Full Funnel** (a 30-day purchaser is not a retention audience)
- Excludes nothing → **Full Funnel** (if it sees the whole funnel, it is the whole funnel)
- Excludes ATC/IC/video viewers *and* another campaign targets those same audiences → **Retargeting** split
- DCT, Golden Bear, audience/offer/bundle test → **Creative/Strategic Testing**
- BFCM, seasonal, short-window promo → **Sales/Promotions**

**Keep an ambiguity log.** When a campaign could sit in two buckets — retargeting spend that is also a test — pick one and record which. This is the #1 cause of validation failure.

While inspecting, collect findings for Steps 6–7: audiences that don't match their labels, overlapping inclusions/exclusions, ad counts over 5 per ad set, ABO vs CBO, inconsistent bid strategies, non-standard attribution, nomenclature legibility, duplicate ads from one post, whether any spend references a proven Post ID.

## Step 4 — Build the Scrum Doc

Start from `Blank Master_FB Audit Doc '25.xlsx` (project files) using openpyxl, or rebuild the structure if unavailable. Save as `<Client>_FB Audit Doc <Year>.xlsx`.

Per bucket, eight metrics: Ad Spend · Total Purchases · Total Revenue · Total CPA · Profit · Total ROAS · AOV · % of Spend. Columns B–H are the Total Summary (sum of all four buckets).

- Overwrite column A with the real dates of the window. **The blank template ships with stale dates and at least one wrong year.**
- Verify weekly roll-ups sum their own seven days.
- Verify monthly totals reference every weekly roll-up **plus the orphan days** at month boundaries.
- **Watch the missing-day trap:** if a campaign spent $0 on a day, Ads Manager omits that row. Align on actual dates, never on row count.
- Decimals on ROAS only. % of Spend columns formatted as percentages.
- Order bucket bands so the largest spend sits leftmost after the Total Summary.

## Step 5 — Validation gate 🚦

All three must agree:

1. Platform total for the window, all campaigns
2. Sum of the four buckets
3. Sum of the monthly roll-ups

When they don't match, narrow **top-down** — do not start with formulas:

```
Month → Bucket → Week → Day → only then the formula
```

Failure modes by frequency: (1) **double-counting across buckets** — check the ambiguity log first; (2) **missing-day row shift**; (3) **count-vs-sum**; (4) roll-up formula gap missing an orphan boundary day.

Sign off: totals agree · % of Spend sums to 100% per period · no `#DIV/0!` in displayed cells · ambiguity log complete.

If you can't locate a discrepancy quickly, rebuild from the raw export rather than chasing it.

## Step 6 — Variant B only: tracking audit

For lead gen, run this before the numbers. Tracking is usually the headline finding.

- Pixel count — exactly one? Identify duplicates.
- Partner integration selected at account level; Conversions API live
- **Custom conversions: does each have a conversion value assigned?** A $0 value makes CPA, AOV, ROAS and profit uncomputable. This is the fix that makes every other number work.
- Every landing page and form firing an event
- Event volume per key conversion over 28 days

**Volume / Value / Cost** replaces ROAS: how many leads produce one sale · what a closed sale is worth · what one lead costs. With all three you have real CPA and margin; with volume alone there is nothing to compute.

**50-conversion learning gate:** an ad set needs ~50 events per 30 days to optimize. If the bottom event can't produce that, recommend moving the optimization event up the funnel (purchases → add-to-cart, closed lead → landing page view), then work Volume/Value/Cost back down to revenue.

**Allowable CPA check:** actual materially under allowable = headroom to scale on money, not just efficiency. Rare and valuable — flag it prominently.

## Step 7 — Author the insights

Section counts are fixed: **4 Scrum Insights · 5 Liabilities · 4 Assets · 5 Action Items · 4–5 TLDR.** Four assets against five liabilities is deliberate positioning.

**Every liability and asset uses the three-sentence formula:**

```
1 SITUATION    the observation, flat, no judgment
2 IMPACT       what it means mechanically; quantify if possible
3 BOTTOM LINE  what the owner must walk away knowing
```

Test: first sentence plus last sentence alone should carry everything.

**Voice rules — non-negotiable:**

- **"Our" and "we," never "your" and "you."** You are on the team already.
- **Never name or blame a person.** Describe the condition, not the operator.
- **Quantify.** "Over 20% of spend" beats "a lot of money." Compute the real figure.
- **Soften verbs, keep findings.** "Was not beneficial as a whole," not "was wasted."
- **One idea per paragraph.**
- **No committed numbers, dates, or guarantees** anywhere in the workbook.
- Question form ("Why do we have so many testing campaigns?") **only** where the client has expressed distrust of the incumbent.

**Default liability slots:** Architecture (Messy Testing) · Strategy (Too Much Audience Testing) · Tactics (Inclusion/Exclusion Discipline) · Opportunity (Greater Creative Testing) · Professionalism (Nomenclature). Substitute from what the account actually shows: Post IDs as SOP, Google practices on a different platform, too many ads per ad set, campaign structure, tracking quality.

**Default asset slots:** Business Upside (Potential) · Scaling Opportunity (Market Fit) · Customer LTV (LTV/PSM, where PSM = LTV ÷ (CPA + COGs)) · Confidence (**Winning while doing things poorly** — the keystone that converts the liabilities into a reason to hire). Mirror each asset to a liability, and chain the slots so each ends where the next begins.

**Recommendations** in three blocks with timelines: Creative (immediate–60d, framed as thought starters; count the Creative by Concepts position players and name the gaps) · Strategic (90d: Simplification → Control Campaigns → Creative Testing → Scale) · Tactical (6–9mo, pre-empting objections — retargeting, cost cap, horizontal scaling, themed promotions; each acknowledges the tactic, explains why it's premature, and names the gate).

**Creative Performance Review:** top 4–5 ads by spend, covering the majority of budget. Hyperlink each to the live post. Anchor commentary on CPA, not ROAS. Skip the long tail.

Use the client's own words from Step 1 inside the asset paragraphs. Pull reusable phrasing from the language bank in the Master Reference.

## Step 8 — Pre-delivery check

Run every item before handing over:

- [ ] Three-way reconciliation passes
- [ ] Section counts correct (4/5/4/5/4–5)
- [ ] Every insight follows the three-sentence formula
- [ ] Zero instances of "your/you" in insight text
- [ ] No person named or blamed
- [ ] No committed numbers, dates, or guarantees
- [ ] Creative review links resolve
- [ ] Percentages quantified where claimed
- [ ] Variant B: tracking section complete with links to each broken item
- [ ] Filename `<Client>_FB Audit Doc <Year>.xlsx`

Deliver the workbook file, plus a short summary naming: the validated spend total, the bucket split, the top three liabilities, the single strongest asset, and anything the data could not establish.

## Commercial facts (for prep, not for the workbook)

$1,000 flat, paid in advance, **credited against month 2** of any retainer. Day rate for implementation, scoped after account review; typical 3–5 days, never quote fewer than 2. Retainer is a flat fee, never a percentage of ad spend. Never price the audit above one day of the client's ad spend. Workbook goes to the client 10–15 minutes before the call, never earlier.

## Guardrails

- **Never fabricate a metric.** If the data doesn't support a number, say what's missing.
- **Never write insights on unvalidated data.** The gate at Step 5 is hard.
- **Never promise a result.** Potential, headroom and opportunity only.
- **Never blame the incumbent by name.**
- If the account is genuinely well run, say so and recommend referring out rather than manufacturing liabilities.