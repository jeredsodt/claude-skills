# Funnel patterns and split-testing

## Funnel patterns

Choose the shortest path that still builds enough trust for the price of the offer.

| Pattern | Shape | Best for | Watch |
|---|---|---|---|
| Direct opt-in | Ad, opt-in page, thank-you with next step | Free resource, webinar, low-commitment lead | Lead quality; add a qualifying question or a thank-you step that sorts leads |
| Opt-in, then VSL or sales page | Ad, opt-in, VSL page, booking or checkout | Mid or high ticket needing explanation | Opt-in to VSL drop-off; video load and play rate |
| VSL page direct | Ad, VSL page with embedded booking or checkout | Warm or solution-aware traffic | Page weight from video; sound-off fallback (captions, text summary) |
| Application funnel | Ad, short page, multi-step application, booking | High ticket, service businesses | Completion rate per question; qualification quality |
| Lead form to call | Ad, landing page with form, immediate scheduler | Local services, fast follow-up businesses | Speed to lead; no-show rate |
| E-commerce landing | Ad, product landing, cart or one-page checkout, upsell, thank-you | Single-product paid traffic | Checkout friction; upsell not blocking the order confirmation |
| Retargeting page | Ad to engaged audience, offer-led page | Most-aware visitors, cart or form abandoners | Shorter page, stronger proof and risk reversal |

For each step document:

- **Purpose** (one sentence)
- **Single action**
- **Primary metric** (for example landing-page conversion rate, booking rate, show rate, checkout completion)
- **Handoff** (what data or context carries to the next step)

Upsell and thank-you steps: confirm the original purchase first, then offer. Never make the visitor
unsure whether the first transaction completed.

## Modular sections for testing

Build pages from interchangeable modules so a test changes one thing:

- Hero (headline, subhead, visual, CTA)
- Proof strip (logos, rating, numbers)
- Problem / stakes block
- Mechanism / how-it-works
- Testimonial or case-study block
- Offer and next-step block
- FAQ / objection block
- Footer CTA

Name modules and variants consistently (`hero-a`, `hero-b`) so analytics and test logs stay readable.

## What to test, in priority order

1. **Offer and value proposition** (largest effect, tests the idea rather than the polish)
2. **Hero headline and visual**
3. **Proof type and placement**
4. **Form length or steps** (single step vs. multi-step; field count)
5. **CTA copy and placement**
6. **Page length and section order**
7. **Visual details** (button color, imagery style); usually the smallest effects

## Test rules

- **One variable per test**, unless you are deliberately comparing two complete concepts. Say which.
- **Write the hypothesis first**: "Because [observation], changing [variable] to [variant] will
  increase [primary metric] for [segment]."
- **Pick one primary metric and one guardrail** (for example conversion rate with lead quality or
  refund rate as the guardrail). A lift that lowers lead quality is not a win.
- **Decide sample size and stopping rule before launch.** Compute the needed sample from baseline
  conversion rate, the smallest lift worth detecting, and your chosen confidence and power. Do not stop
  early because the dashboard looks good; repeated peeking inflates false positives.
- **Run whole weeks** so day-of-week effects balance out, and avoid overlapping tests on the same traffic.
- **Keep traffic consistent.** Changing the ad, audience, or budget mid-test contaminates the result.
  Split by visitor, not by session, and keep each visitor in one variant.
- **Low traffic?** Test bigger changes, or use sequential or Bayesian methods with a stated decision
  threshold, or compare cost per qualified lead over a fixed window. Say plainly that the evidence is weaker.
- **Log everything**: hypothesis, variants, dates, traffic, result, decision, and what was learned,
  including the losers.
- **Paid-social caution**: ad-platform delivery can differ across ad variants; when testing the
  page, send the same ad to both page variants.

## Experiment backlog template

| # | Hypothesis | Variable | Primary metric | Guardrail | Needed traffic | Priority (impact, confidence, effort) | Status |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
