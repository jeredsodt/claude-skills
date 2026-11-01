---
name: sodt-vsl-builder
description: Build a complete Video Sales Letter (VSL) package for SODT Digital / sodtdigital.com — a Hormozi-structured script bible written in Jered Sodt's founder-to-founder voice, plus a self-contained, brand-compliant VSL landing page with SODT's real methodology diagrams embedded. Use this skill whenever the task involves a VSL, video sales letter, sales-video script, a video sales/landing page, turning a discovery call or meeting transcript into a sales page, an objection-handling page, or "recreate this pitch/call as a webpage" — even when the user only says "make a sales video page," "turn this call into a VSL," or "script a sales video" without naming SODT. Pairs with the sodt-digital-brand skill (brand tokens, logo, contrast rules) and sodt-digital-project-status skill.
---

# SODT Digital — VSL Builder

Produce a two-file VSL deliverable from a source (a meeting/call transcript, notes, or a raw idea):

1. **Script Bible** (`.md`) — the spoken VSL script, Hormozi-structured, in Jered's voice, with on-screen/B-roll cues, a Value Equation breakdown, an objection→rebuttal map, a shot list, and Nano Banana prompts for any graphics that don't already exist.
2. **VSL Landing Page** (`.html`) — a single self-contained, brand-compliant page that houses the video, the argument, proof, an objection FAQ, and one CTA — with SODT's real methodology diagrams embedded as data URIs.

Two lanes stay separate at all times: **business framing runs on Hormozi** (offer, value, price, objections) and **ad mechanism runs on Charley** (CBO, Creative by Concepts, 5:5:5 → Golden Bear → DCT → Shark Tank, auction, PGS). Hormozi never explains a DCT; Charley never prices a retainer.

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
Run the checklist in `references/voice-and-guardrails.md`. The non-negotiables: one CTA above the fold ("Book Your Intro Call" / "Book a Strategy Call" — **never** a free audit), public numbers as ratios/percentages/multiples only (no raw dollars or lead counts), no fabricated stats or quotes, contrast rules satisfied, mobile H1 ≤ 3 lines.

### 5. Deliver
Save both files to `/mnt/user-data/outputs/` and present them with `present_files`. Flag any open items (e.g., an unresolved store count) in a short closing note rather than guessing.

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
