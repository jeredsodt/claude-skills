# CRO audit checklist

Use for reviewing an existing page or funnel, and as a pre-ship check on new designs. Mark each item
Pass, Fail, or Unknown. Unknown items become measurement tasks, not assumptions.

## 1. Message match and clarity (first five seconds)

- [ ] Headline continues the promise of the ad or link that sent the visitor
- [ ] Headline states a specific outcome for a specific person, not a category label
- [ ] A cold visitor can say what this is, who it is for, and what to do next without scrolling
- [ ] One primary action per screen; secondary actions are visually quieter
- [ ] Hero image or video supports the claim (shows the outcome, product in use, or the person), not generic stock
- [ ] Navigation, footer links, and other exits are removed or minimal on paid landing pages

## 2. Trust and proof

- [ ] At least one specific proof element is visible above the fold (a number, a named client, a rating with count)
- [ ] Testimonials are specific (before, after, timeframe) and attributable; no fabricated or unverifiable claims
- [ ] Proof sits next to the CTA it supports, not only in a separate block
- [ ] Risk reducers are stated near the CTA: guarantee, "no obligation," what happens after submit, how long it takes
- [ ] Contact details, legal pages, and company identity are findable
- [ ] Claims match what Meta and local advertising rules allow for the niche

## 3. Copy and structure

- [ ] Scannable: headings carry the argument, short paragraphs, bullets for features-to-benefits
- [ ] Reading level fits the audience; no unexplained jargon (SODT framework names get their plain-language translation per `sodt-digital-brand`)
- [ ] Objections are answered in the order a skeptical buyer would raise them
- [ ] CTA text says what happens ("Book my audit"), not a generic "Submit"
- [ ] Repeat CTA after each major proof block and at the end

## 4. Forms and checkout friction

- [ ] Every field earns its place; each removed field is tested, not assumed
- [ ] Labels are visible (not placeholder-only); errors are specific and inline
- [ ] Correct input types and `autocomplete` attributes so mobile keyboards and autofill work
- [ ] Multi-step forms show progress and put the easiest question first
- [ ] Submit button shows a loading state and prevents double submission
- [ ] Confirmation page or event fires only on real completion

## 5. Mobile usability

- [ ] Primary controls are at least 44 by 44 CSS px with space between them
- [ ] Body text at least 16 px; no pinch-zoom required; no horizontal scroll
- [ ] Sticky headers, banners, and chat widgets do not cover the CTA or form fields
- [ ] Tested in the Instagram and Facebook in-app browsers and in Safari and Chrome on real devices
- [ ] Primary CTA reachable in the thumb zone at key scroll points (consider a sticky bottom CTA when it does not block content)

## 6. Speed and stability

See `performance-and-mobile.md` for targets and tactics.

- [ ] Field data (CrUX or PageSpeed Insights) checked, not just a lab run
- [ ] LCP, INP, and CLS are in the "good" range at the 75th percentile
- [ ] Hero image is sized, compressed, and preloaded; below-the-fold media is lazy-loaded
- [ ] Third-party scripts audited; each one justifies its cost

## 7. Tracking and measurement

- [ ] Meta Pixel and Conversions API events fire at each funnel step, with deduplication
- [ ] UTM parameters and click IDs survive redirects and form submits
- [ ] Step-to-step drop-off is visible (analytics funnel or event log)
- [ ] Consent handling is in place where required

## Reporting findings

For each failed item: **Issue**, **Evidence** (measured or observed), **Fix**, **Expected effect**
(directional, not a promised percentage), **Effort** (S/M/L). Sort by impact over effort. Label
anything not backed by data as a hypothesis to test.
