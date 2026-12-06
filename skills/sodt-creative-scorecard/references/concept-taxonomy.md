# Tagging guide: concept, format, copy angle, sub-category

Read this before tagging. Every ad in the primary lane gets every tag. Tag from what the ad actually shows and says (creative text, headline, media type, thumbnail), and use the ad name only as a hint.

## Concept: the four Position Players

Pick the **one** player that carries the ad, the thing a viewer would describe if asked "what was that ad?" Write it in the `concept` column exactly as below.

| concept | What it is | Tells |
|---|---|---|
| `Customer Reviews` | Social proof as words: testimonial quotes, star ratings, review screenshots, "X customers say..." | A quote in the primary text or on the image; star graphics; a review platform logo |
| `UGC` | A real customer, member, patient or creator on camera, usually phone-shot and first person | Selfie framing, talking to camera, unpolished, "I tried...", unboxing, a customer story told by the customer |
| `Product Shots` | The product or service itself is the hero | Studio shots, flat lays, catalog or DPA ads, close-ups, a menu item, a finished job photo |
| `Informing` | Shows how it works, what it's like, or teaches | Demos, walk-throughs of a location, behind the scenes, process, founder explaining, how-to, explainer, before/after of the *process* |

Optional `concept_detail` column for the sub-type, e.g. `Informing / Demo`, `Informing / Experience`, `Informing / Education`, `Informing / Founder`, `UGC / Creator partnership`, `Customer Reviews / Video testimonial`. The report shows it in the ad table.

### Blends
When an ad genuinely combines players, keep the dominant one in `concept` and list all of them in `blend`, joined by ` + `, in order of weight: `UGC + Informing + Product Shots`. Blends get their own rows in the report, so you can see whether the combination beats its parts. Don't blend for minor elements: a product visible in the background of a testimonial is still `Customer Reviews`.

### How the four players look in different businesses

| Business | Customer Reviews | UGC | Product Shots | Informing |
|---|---|---|---|---|
| Online store | Review quote over product image | Customer unboxing or wearing it | Studio and catalog shots | How it's made, sizing guide, comparison |
| Dentist / med spa / clinic | Patient quote, Google stars | Patient talking about their visit | Results photo, treatment room | Doctor explains the procedure, office tour |
| Home services (HVAC, junk removal, roofing) | "5 stars, showed up on time" | Homeowner on camera | Finished job, the truck, the crew | Crew walk-through of a job, tips video |
| Multi-location retail / showroom | Review naming the location | Shopper's try-on or haul | The merchandise | Store walk-through, "what to expect at your visit" |
| Restaurant / hospitality | Review quote, press quote | Guest video | The dish, the room | Chef prep, event explainer |
| B2B / SaaS / coaching | Client quote, logos, case result | Client on camera | Product UI, the deliverable | Founder explainer, webinar clip, demo |
| Nonprofit | Donor or beneficiary quote | Volunteer or beneficiary story | The program in action | What a gift funds, mission explainer |

## Format

One of: `Video`, `Image`, `Carousel`, `Instant Experience` (includes Collection and Canvas), `Flexible` (Advantage+ / dynamic creative with several media), `Catalog` (dynamic product ads). Keep Carousel separate from Image and Instant Experience separate from Video, even when the hero is a video: they behave differently.

From the connector: `video_id` or `video_data` → Video; `child_attachments` → Carousel; an Instant Experience / Canvas / Collection object type or template → Instant Experience; `asset_feed_spec` with several images or videos → Flexible; `product_set_id` → Catalog; otherwise Image.

## Copy angle

What the primary text leads with (its first line, the hook). Use one of:

`review` (a customer quote) · `offer` (price, discount, financing, free shipping) · `emotional` (feeling, identity, aspiration) · `problem` (pain point, then solution) · `local` (city, "near you", proximity, same-day) · `urgency` (deadline, limited stock, season) · `question` (engagement question) · `education` (tip, how-to, myth-busting) · `authority` (credentials, years, awards, press) · `brand` (name, mission, "discover...") · `mixed` (Flexible ads carrying several texts).

If the account clearly uses an angle not listed (e.g. `guarantee`), add it, and keep labels short and lower case so they group cleanly.

## Sub-category

- `Existing post`: an organic Facebook or Instagram post run as an ad. From the connector: the creative points at a post (`object_story_id` or `source_instagram_media_id`) and has no `object_story_spec` / `asset_feed_spec` of its own. Existing posts carry their organic likes and comments, which is why they're compared separately.
- `Built ad`: created in Ads Manager.

When the data can't tell, ask the owner, or tag `Built ad` and note it in `assumptions`.

## Market and tier (multi-location businesses only)

- `market`: the city, region or location the ad set targets (from the ad set name or targeting).
- `tier`: how wide the campaign is, e.g. `National` (all locations) vs `Local` (one location's area). Short labels; the report shows `tier · format`.

Leave both blank for single-location or online-only businesses. The report hides those sections.

## Confidence
Add a `tag_note` column for anything you weren't sure of ("thumbnail only, no video watched"). The top 10 ads by spend get confirmed with the owner before the scorecard runs.
