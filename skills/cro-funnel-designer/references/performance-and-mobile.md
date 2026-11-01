# Performance and mobile reference

## Targets

Core Web Vitals "good" thresholds, assessed at the 75th percentile of real-user (field) data, per Google's
web.dev guidance:

| Metric | Good |
|---|---|
| Largest Contentful Paint (LCP) | 2.5 s or less |
| Interaction to Next Paint (INP) | 200 ms or less |
| Cumulative Layout Shift (CLS) | 0.1 or less |

Check current thresholds at web.dev/vitals before quoting them to a client; Google revises metrics
over time. Measure with field data (CrUX, PageSpeed Insights) first and treat lab tools (Lighthouse)
as diagnostics.

## Tactics by metric

**LCP**
- Identify the LCP element (usually the hero image or headline) and optimize that first
- Serve modern formats (AVIF or WebP) at the displayed size, with `srcset` and `sizes`
- Preload the LCP image; do not lazy-load it; set `fetchpriority="high"` on it
- Avoid render-blocking CSS and JavaScript; inline critical CSS for the hero
- Fast hosting and caching; use a CDN

**INP**
- Keep JavaScript minimal; defer non-critical scripts
- Break up long tasks; avoid heavy work in click and input handlers
- Audit third-party tags (chat widgets, heatmaps, multiple pixels); remove any that do not earn their cost

**CLS**
- Set explicit `width` and `height` (or `aspect-ratio`) on images, video, and embeds
- Reserve space for banners, consent bars, and late-loading widgets
- Load fonts with `font-display: swap` and match fallback metrics; preload the primary font file

**Video (VSL pages)**
- Do not autoload a heavy player in the initial payload; use a poster image that swaps to the player on interaction
- Provide captions and a short text summary for sound-off viewers

## Page weight habits

- Budget the above-the-fold payload (HTML, CSS, hero image, one font) to load fast on a mid-range phone on a throttled connection
- Prefer system fonts or one or two font files, subset to the needed glyphs
- One CSS file, purged of unused rules; with Tailwind, rely on its production build
- Compress text assets (Brotli or gzip); set long cache lifetimes with hashed filenames

## WordPress and Elementor notes

- Use Elementor containers rather than deeply nested sections and columns
- Disable unused widgets and assets on landing pages; load page-specific scripts only where needed
- Use a caching plugin and image optimization; avoid stacking multiple optimizers that fight each other
- Re-measure after every plugin change; page builders can add weight silently
- Follow `sodt-digital-brand` for the SODT global kit, container, and spacing setup

## Mobile and in-app browser

- Meta traffic often opens in the Instagram or Facebook in-app browser: test there on real iOS and Android devices
- Expect quirks: no browser extensions, different cookie and storage behavior, limited support for some popups and payment flows, and an app-level back button that can drop form progress
- Keep forms resilient: save progress where practical, and avoid relying on `window.open` popups
- Use correct input types (`email`, `tel`, `inputmode`) and `autocomplete` values so the right keyboard and autofill appear
- Respect safe-area insets for sticky bottom CTAs; make sure the sticky bar never covers form fields or the keyboard
- Minimum touch target 44 by 44 CSS px (Apple guidance; WCAG 2.2 AA sets a 24 px floor), with spacing between targets
- Test on a throttled connection and a mid-range device, not only a flagship on office Wi-Fi

## Accessibility baseline (also helps conversion)

- Text contrast of at least 4.5:1 (3:1 for large text and UI component boundaries)
- Visible `:focus-visible` states on all interactive elements
- Semantic headings in order, one `h1`; labeled form controls; meaningful `alt` text
- Respect `prefers-reduced-motion`; no autoplaying motion that cannot be paused
