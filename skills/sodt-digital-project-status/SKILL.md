---
name: sodt-digital-project-status
description: Current build state, open items, and technical workarounds for the SODT Digital website rebuild (sodtdigital.com) on WordPress + Elementor Pro. Use whenever continuing work on the SODT Digital site rebuild — draft page status, the LUXE store-count and GPT-definition open items, Elementor Global Kit details, and MCP/tooling workarounds. Pairs with the sodt-digital-brand skill, which covers brand spec and voice rather than project state.
---

# SODT Digital — Project Status & Open Items

Current state of the sodtdigital.com rebuild. For the complete brand system (colors, typography, logo usage, voice rules, framework glossary), use the `sodt-digital-brand` skill — this one covers project state and operating rules, not brand spec, to avoid duplication.

## What this project is

SODT Digital is a Meta media-buying agency (Jered Sodt, owner/operator) targeting owner/operators spending $10K–$50K/month on Meta ads. The active initiative is a full rebuild of sodtdigital.com on WordPress + Elementor Pro, with Claude connected via MCP as the primary build engine.

**Success = ** a published, on-brand site with a polished case studies section, credibility-building content, and a clear conversion path to booking calls (Calendly).

**Priority framework: 70% speed, 30% editability.** Favor fast programmatic builds over hand-crafted Elementor work; refine visually afterward. Never build a page from scratch — clone the master page and rewrite copy.

## Current build state

Eight WordPress draft pages in progress, all created as noindexed drafts (via Yoast) directly on the live install — **there is no staging environment.** The workflow is draft-on-live, then publish:

- Home 2026 — hero section built and saved (brand blue `#668EA3` full-bleed, white ribbon mark, Bebas Neue H1 "SCALE META SPEND WITHOUT THE GUESSWORK," Open Sans subhead, white/black "BOOK A CALL" button)
- About 2026
- Case Studies index
- LUXE (case study)
- TIS-BEST (case study)
- Flated (case study)
- Air Landline (case study)
- Creative By Concept VSL

### Elementor Global Kit
Written to post 2786 (Default Kit). Confirmed live:
- Brand Blue `#668EA3` · Brand Black `#000000` · Body Text `#333333` · Accent Blue `#527282`
- 13 custom swatches (blue ramp + grayscale)
- Bebas Neue for Hero H1 / Section H2 (responsive sizing) · Open Sans for Body / Fine Print
- Container width 1140px · widget gap 30px
- A timestamped kit backup exists

Active design system saved as **"SODT Digital — Media Buyer Editorial"** via `novamira/save-design`.

## Case study asset status

| Study | Assets | Blocked on |
|---|---|---|
| LUXE | Real logo, carousel ad creative, KPI data (CPL down ~35–39%, leads up ~263%, revenue up ~365%), pre-written copy | **Store count multiple — see Open Items** |
| Flated, TisBest | Real logos, product images, prior draft builds | Before/after/timeframe/framework data pending |
| Air Landline | — | Before/after/timeframe/framework data pending |

## Open items — require Jered's explicit call before shipping

Do not approximate or paper over these. Flag them if a task touches them.

1. **LUXE store count multiple.** Data shows 3→9 stores (a 5x multiple). The brand skill file separately notes 15 current locations. An older spec cites "2x." **Do not publish a store-count figure until Jered confirms the correct baseline.**
2. **GPT definition collision.** Two competing definitions exist — AOV minus product cost vs. AOV minus CPA — and they produce different numbers. A credibility risk if both appear on-site. Needs Jered's definitive call before any page using GPT ships.
3. **Client logo file link** — referenced as pending, not yet supplied.
4. **Calendly URL** — must be pulled from the existing live site's embed code. **Never hardcode a Calendly URL** without confirming it against the live embed.

## Key technical learnings (don't relearn these the hard way)

- **Elementor 4.2 `__globals__` bindings via the PHP API silently fail.** Data saves correctly but produces zero CSS — the binding only resolves through the visual editor's own AJAX/JS save path. **Workaround: hardcode hex values matching Global Kit tokens for all programmatic builds.** This is a deliberate exception to the "always use global tokens" rule in the brand skill file, made necessary by this bug.
- **Kit writes require a cache clear.** After writing to `_elementor_page_settings`, call `\Elementor\Plugin::$instance->files_manager->clear_cache()` to regenerate CSS.
- **Zero blast radius confirmed.** A site-wide scan of 120 Elementor documents found no existing global token references, so kit changes carry no risk to the live site.
- **WCAG contrast rule is enforced, not a suggestion.** White body text on `#668EA3` fails AA (3.52:1) and is prohibited on new pages. Brand blue is restricted to large text only on white; small labels use `#527282` (5.14:1).

## Build workflow

1. Claude writes Elementor data programmatically via MCP → Jered refines in the visual editor.
2. Pages stay noindexed drafts until ready to publish.
3. **Clone-and-rewrite model:** master page built once with proper global styles; subsequent audience/offer variants are cloned and copy-rewritten, never built fresh.
4. Canonical brand/voice source of truth is `.claude/skills/sodt-digital-brand/SKILL.md` — the project-level copy elsewhere is older and less complete; don't treat it as canonical.

## Tools & resources

- **MCP adapter:** `novamira-sodtdigital-com` — abilities `novamira/run-wp-cli` (requires an `args` array, not a command string) and `novamira/execute-php` (preferred for complex multi-step operations).
- **Google Drive connector:** "2026 web rebuild_AI" folder — source for all brand assets, case study materials, and design files. `parentId = '[folder-ID]'` queries are more reliable than keyword search for known folder trees.
  - Key folder: `SD | Case studies` — folder ID `1Z7kwCXrJ-FbG1g47_j8-zuXiz-RFPemY`
- **File path note:** paths beginning `/Volumes/Jered4T SSD/` or `/Users/jeredsodt/Downloads/` are Google Drive Desktop synced folders, not local disk — retrieve via the Google Drive connector instead.
- **Elementor Pro** on WordPress. **Hello Elementor child theme is the confirmed end-state theme, but the swap is sequenced last** — after Theme Builder header/footer/archive templates are complete. Don't swap early.
- **Typography:** Bebas Neue (Google Fonts, via Elementor's picker — do not self-host) for display; Open Sans for body.
- **Yoast SEO:** managing noindex on all draft pages.
- **Nav menu:** "Main 2" (menu ID 14, unassigned to any location) used as staging nav during the build.

## On the horizon

- Confirm LUXE store count multiple before publishing that case study
- Supply case study data (before/after/timeframe/framework) for TisBest, Flated, Air Landline
- Provide client logo file link
- Pull Calendly URL from the live site's existing embed code
- Build Theme Builder header/footer/archive templates, then swap theme to Hello Elementor last
- Populate About/credibility block using Jered's Disrupter Academy endorsement and November 2025 guest lecture material (available in Google Drive)
- Resolve the GPT definition collision

## Ground rules for any task touching this project

- Never treat the LUXE store count or the GPT definition as settled — surface them as open if a task depends on either.
- Never hand-craft styling that bypasses Global Kit tokens *except* where the `__globals__` PHP bug requires hardcoded hex values (see Key Technical Learnings).
- Never reorder or invent page sections — clone the existing structure.
- Never publish/index a page without Jered's sign-off; everything stays noindexed draft until told otherwise.
- Public case study numbers are relative-change only (ratios, multiples, percentages) — no raw dollar amounts, no raw lead counts.
