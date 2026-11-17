---
name: sodt-vsl-builder
description: "Build a complete Video Sales Letter (VSL) package for SODT Digital / sodtdigital.com — a Hormozi-structured script bible in Jered Sodt's founder-to-founder voice, plus a self-contained brand-compliant VSL landing page with SODT's methodology diagrams embedded. Use whenever the task involves a VSL, video sales letter, sales-video script, a video sales/landing page, an Ad Audit sales page, turning a discovery call or meeting transcript into a sales page, an objection-handling page, or \"recreate this pitch/call as a webpage\" — even when the user only says \"make a sales video page\" or \"script a sales video\" without naming SODT. Pairs with sodt-digital-brand and sodt-digital-project-status."
---

# SODT Digital — VSL Builder

Produce a two-file VSL deliverable from a source (a meeting/call transcript, notes, or a raw idea). Both files are the default — produce one alone when the user asks for only the script or only the page.

1. **Script Bible** (`.md`) — the spoken VSL script, Hormozi-structured, in Jered's voice, with on-screen/B-roll cues, a Value Equation breakdown, an objection→rebuttal map, a shot list, and Nano Banana prompts for any graphics that don't already exist.
2. **VSL Landing Page** (`.html`) — a single self-contained, brand-compliant page that houses the video, the argument, proof, an objection FAQ, and one CTA — with SODT's real methodology diagrams embedded as data URIs.

Two lanes stay separate at all times: **business framing runs on Hormozi** (offer, value, price, objections) and **ad mechanism runs on Charley** (CBO, Creative by Concepts, 5:5:5 → Golden Bear → DCT → Proving Ground, auction, PGS). Hormozi never explains a DCT; Charley never prices a retainer.

---

## Locked terminology

Use these labels in every script and page. They override any older wording in the reference files.

| Use | Not |
|---|---|
| **Proving Ground** | Shark Tank — nickname only, never the label on a slide or page |
| **Hold** | on deck, in the wings, bench |

---

## Offers & funnel entry points

SODT runs **two** public entry points. They are parallel, not nested. Identify which one the VSL is for before writing a word — and ask if it has not been stated.

| Entry point | Offer | Primary CTA | Runtime |
|---|---|---|---|
| **Intro call** (default) | Retainer — flat fee, $3K/mo minimum | *Book Your Intro Call* / *Book a Strategy Call* | 9–11 min |
| **Ad Audit** | Paid 90-day diagnostic — $1,000 flat, credited to month 2 | *Book Your Ad Audit* — price stated on the button | 6–8 min |

Rules:

- **Free audits remain absolutely prohibited** — in any script, page, or funnel copy, for either entry point. This guardrail never moves.
- **Paid-diagnostic CTAs are permitted on the Ad Audit page only.** The intro-call page keeps its own CTA and carries no audit language.
- The Ad Audit has its own spine: the four-business-objective sort is the reframe, the audit process is the mechanism, and de-risking ("you keep the work either way") carries more weight than value-stacking. Do not reuse the "Facebook is TV" reframe there — that one sells the retainer.
- The shorter Ad Audit runtime is deliberate. A $1,000 reversible ask needs less convincing, and padding a diagnostic cheapens it.
- Stated prices are not "raw numbers" — $1,000 and $3K/mo belong on the page. The public-numbers rule governs *results*, not prices.
- Never let either page imply the other does not exist.

---

## When a request exceeds a guardrail

Guardrails here are not a refusal list. Most are defaults with a legitimate exception, and Jered will sometimes ask for the exception deliberately.

When a request conflicts with a guardrail or a stated default:

1. **Say so before building.** Name the specific guardrail and the specific conflict, in a line or two. Never silently comply, and never silently refuse.
2. **Ask when the answer changes the deliverable.** Put the options up and let Jered pick.
3. **Once authorized, build it and record it.** Add a production note naming the guardrail, the authorization, and what stayed untouched.
4. **Then propose the amendment**, so the next run doesn't re-litigate the same point.

One class is never an "ask" and is refused outright rather than escalated: fabricated proof, invented quotes or endorsements, raw dollar results on a public page, and free-audit language.

---

## Workflow

### 1. Get the source
- If a Read AI meeting is referenced, pull it with `Read AI:get_meeting_by_id` using `expand: ["summary","chapter_summaries","topics","transcript","action_items","key_questions"]`. Build the VSL on what was actually said, not a template.
- If given notes or just an idea, work from that — but still mine it for the five ingredients below.
- Extract, from the source: **(a)** the prospect's real objections in their own words, **(b)** the reframe / "aha" moment that made them lean in, **(c)** the mechanism that was shown, **(d)** the proof used, **(e)** the offer and price. These become the spine.

### 2. Write the Script Bible
Follow `references/hormozi-structure.md` for the section spine and the job each section does in the Value Equation. Write every line in Jered's voice per `references/voice-and-guardrails.md`. Use `references/charley-methodology.md` so every mechanism term is correct and named. Append: the Value Equation table, the objection→rebuttal map (pulled from the real source where possible), the shot list, the Nano Banana gap-prompts, and production notes. Consult `references/asset-map.md` to decide which beats use real assets vs. new graphics.

### 3. Build the page
- Start from `assets/vsl-page-template.html`. **Never build from scratch** — rewrite the copy inside the existing structure. This mirrors the sodt-digital-brand clone-and-rewrite rule.
- Ground every color/typography choice in the **sodt-digital-brand** skill (read it if not already in context). Bebas Neue headers, DM Sans body, `#668EA3`, white bg. Enforce contrast: never white body text on `#668EA3` (use `#3D5562` bands for white body).
- Embed the diagrams with `scripts/embed_images.py` (see below). The four canonical SODT diagrams ship in `assets/diagrams/` and are reusable across every VSL: `auction.jpg`, `testing-methodology.jpg`, `one-campaign-cbo.jpg`, `dct-3-2-2.jpg`. Swap in client-specific images only when the VSL calls for them.
- Keep it a single self-contained file (data-URI images, inline CSS) so it renders anywhere and matches SODT's self-contained delivery standard.

### 4. Verify before delivering
Run the checklist in `references/voice-and-guardrails.md` — with one correction. That file's checklist line reading *"CTA text is Book Your Intro Call / Book a Strategy Call (no audit language anywhere)"* is **stale**: it predates the Ad Audit entry point and will fail a correct audit script on its own checklist. Apply the per-entry-point CTA table above instead. Everything else in that file stands.

The non-negotiables: **one** CTA above the fold, correct for the entry point; **no free-audit language, ever**; public numbers as ratios, percentages, multiples and counts only (no raw dollar results, no raw lead counts — stated prices are fine); no fabricated stats, quotes or endorsements; contrast rules satisfied; mobile H1 ≤ 3 lines. Any figure that is inconsistent across sources gets flagged in production notes, never guessed.

### 5. Deliver
Save whatever was produced to `/mnt/user-data/outputs/` and present it with the session's file-presenting tool (`present_files`, or `SendUserFile` where that is what the session offers). Flag any open items — an unresolved store count, a client name needing redaction before filming, an asset that breaks the public-numbers rule — in a short closing note rather than guessing.

---

## Embedding diagrams

`scripts/embed_images.py` reads a template with `__PLACEHOLDER__` tokens and replaces each with a base64 data URI, so the output is one portable file.

```bash
python3 scripts/embed_images.py \
  --template assets/vsl-page-template.html \
  --out /mnt/user-data/outputs/sodt-vsl-page.html \
  --map AUCTION=assets/diagrams/auction.jpg \
        METHOD=assets/diagrams/testing-methodology.jpg \
        CBO=assets/diagrams/one-campaign-cbo.jpg \
        DCT=assets/diagrams/dct-3-2-2.jpg
```

The script downscales anything wider than 1600px and re-encodes to JPEG to keep the file lean. Add or change `--map KEY=path` pairs to swap in client images.

---

## Reference files
- `references/hormozi-structure.md` — the VSL section spine + Value Equation mapping. Read before writing the script.
- `references/charley-methodology.md` — the ad-mechanism glossary (Performance 5, CBO, Creative by Concepts, 5:5:5/Golden Bear, DCT 3-2-2, Shark Tank, pacing, PGS, the auction). Read so the "mechanism" section uses real, correct terms.
- `references/voice-and-guardrails.md` — Jered's voice rules and the hard guardrails + pre-ship checklist. Always read.
- `references/asset-map.md` — which VSL beat maps to which real asset vs. a make-new graphic, plus the Nano Banana gap-prompts.

## Assets
- `assets/vsl-page-template.html` — the brand-compliant page skeleton with `__PLACEHOLDER__` image tokens.
- `assets/diagrams/*.jpg` — the four canonical, reusable SODT methodology diagrams.
