---
name: sodt-site-page
description: "Build or rewrite a page in the sodtdigital.com static site repo (site/*.html) from a build spec, following repo conventions: clone-and-rewrite, shared site.css only, noindex drafts, relative-only public numbers. Use for site page builds, rewrites, or offer-page changes in Claude Code."
---

# SODT Digital — Site Page Builder

Build and rewrite pages inside the **sodtdigital.com static site repo**: `site/*.html` sharing one `site/assets/css/site.css`.

## Where this sits among the SODT skills

| Skill | Scope — don't cross these |
|---|---|
| `sodt-digital-brand` | Brand tokens, logo, voice. **Canonical.** Read it; never contradict it. |
| `sodt-vsl-builder` | Script Bibles, and **standalone self-contained** VSL pages with data-URI images, for delivery outside the repo. |
| **`sodt-site-page`** (this) | Pages **inside the repo**, using shared linked CSS and linked assets. |

If the task is a page in `site/`, use this skill, not `sodt-vsl-builder` — a self-contained page with inlined base64 images is wrong for a multi-page site and will duplicate 51KB of CSS.

## Read before writing anything

1. **`CLAUDE.md`** at the repo root — project state, resolved open items, ground rules.
2. **`site/BUILD-NOTES.md`** — accumulated build conventions.
3. **The build spec** for this page, if one exists (e.g. `site/AD-AUDIT-PAGE-SPEC.md`). The spec is the brief; follow it over your own judgment on copy and structure.
4. **The page you're about to change, in full**, plus one neighbouring page for convention reference.

Never write a page before reading the one you're replacing. The shell (header, nav, footer) is cloned from it.

## The hard rules

**Clone and rewrite. Never build from scratch.** Keep the existing shell byte-identical — header, nav, footer, skip-link, font links, favicon. This repo has no includes, so every page carries its own copy. Keep `class="on"` on the current page's nav link.

**Only classes already in `site.css`.** Do not add CSS for a page build. The system in use: `.sec` `.band` `.band-body` `.wrap` `.wrap-narrow` `.center` `.row.col-2/col-3/col-5` `.row-mid` `.row-tight` `.card` `.card-flat` `.kpi`/`.kpi-num`/`.kpi-lbl` `.cs-card` `.acc`/`.acc-item` `.redflag` `.eyebrow` `.lead` `.fine` `.btn.btn-blk`/`.btn-wht` `.embed`/`.embed-ph` `.icon-tile` `.endorse` `.ribbon` `.bg-gray` `.tx-wht`. If a section seems to need a new class, use an existing one differently or raise it — don't invent one.

**Never reorder or invent structural patterns.** Match how neighbouring pages lay out the same kind of section.

**Contrast is enforced, not advisory.** White body text on `#668EA3` fails AA (3.52:1) and is prohibited. `.band` carries headings only; `.band-body` is the darker variant that takes white body copy. Small labels use `#527282` (5.14:1).

**Public numbers are relative only** — ratios, multiples, percentages, counts. No raw dollar revenue, no raw lead counts. **Stated prices are not results:** a $700 fee or a $3,000/mo retainer belongs on the page.

**Settled facts — never re-derive:**
- Luxe Redux is **6 → 15 stores (2.5×)**. 3→9, 6→12 and 6→16 are wrong at source.
- **GPT = gross profit per transaction = AOV − COGS.** Never "per sale".
- **Proving Ground** is the label; Shark Tank is a nickname only.

**Keep `noindex, nofollow`.** Every page here is a noindexed draft. Nothing publishes or indexes without Jered's sign-off.

**Never hardcode a Calendly URL** without confirming it against the live site's embed. If a CTA needs a destination that doesn't exist yet, point it at the existing booking anchor and leave a `<!-- TODO -->` above it. Don't invent a URL.

**Typography:** Bebas Neue display, Open Sans body, via Google Fonts. Don't self-host or substitute. (Some older SODT docs say DM Sans — for this repo, `site.css` and `CLAUDE.md` win.)

**Entities:** match the repo — `&rsquo; &ldquo; &rdquo; &mdash; &ndash; &times; &rarr; &middot;`.

**Images:** every `<img>` needs `src`, `alt`, `width`, `height`. Never ship a broken `src`, and never substitute an unrelated stock image for a missing asset — leave the slot commented and report it.

**Bump the stylesheet cache-buster** to the build timestamp: `assets/css/site.css?v=YYYYMMDDHHMM`.

## Watch for cross-page duplication

Before adding a section, check whether another page already owns that content. This repo has drifted into it before: `ad-audit.html` once carried an abridged copy of most of `the-process.html`.

One page owns a topic; the others link to it. Current ownership:

| Page | Owns |
|---|---|
| `the-process.html` | The methodology — auction, Performance 5, Golden Bear, DCT, proving ground |
| `ad-audit.html` | The paid $700 audit offer |
| `creative-by-concepts.html` | The course |
| `index.html#book` | Intro call → retainer |
| `case-studies.html` + per-client pages | Proof |

If a spec would restate another page's topic, link instead and say so in your report.

## Voice

Founder-to-founder. Short sentences, fragments fine, numbers before adjectives. No exclamation points. No jargon the buyer wouldn't use — keep `3:2:2`, `5:5:5`, Golden Bear and DCT on `the-process.html`, out of offer-page body copy.

**On offer pages, stay agnostic about who runs the ads.** Roughly half of SODT's audit clients run their own ads; half pay someone. No copy may assume either. Grep the finished file for `your agency`, `the person running it`, `they send you`, `paying someone to run` — any hit is a defect.

## Before reporting done

Run the spec's own acceptance criteria if it has them, plus:

- [ ] Header, nav, footer byte-identical to the previous version; `class="on"` intact
- [ ] `site.css` unmodified; no new classes used
- [ ] Every `<img>` has all four attributes and every `src` resolves
- [ ] Cache-buster bumped
- [ ] `noindex, nofollow` present
- [ ] `<details>` accordions: at most one `open`
- [ ] Opens with no console errors and no 404s
- [ ] Mobile 390px: `h1` wraps to 3 lines or fewer
- [ ] No white body text on `#668EA3`
- [ ] Burger nav toggles; skip-link lands on `#main`
- [ ] No raw dollar results or raw lead counts
- [ ] Banned terms absent per the spec

**Report:** what changed, what was deleted and which page now owns it, any TODO left in place, any asset slot left commented, and any copy that had to change to fit an existing class — with the reason.

## Guardrails

- **Never publish or de-noindex** without an explicit instruction.
- **Never edit `site.css`** as part of a page build. If a page genuinely needs new CSS, stop and raise it.
- **Never invent a client number, a result or a URL.** Flag it as an open item instead.
- **Never delete assets** because the page you're building doesn't use them — another page may.
- Paths under `/Users/jeredsodt/Downloads/` are Google Drive–synced, not plain local disk. Writes there sync; don't assume a write is private.