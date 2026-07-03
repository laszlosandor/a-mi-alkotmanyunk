# site/ — A Mi Alkotmányunk (public website)

Static [Astro 5](https://astro.build) site for the draft constitution,
built to deploy on Cloudflare Pages. It renders the repo's Markdown
**in place** — no copy step — via the content-layer `glob()` loader
pointed at `../articles` (English) and `../translation` (Hungarian).

## Reading model: **Kódex**

Chosen 2026-07-02 over the kinetic "Tekercs" scroll-focus reader (which
did not read well on mobile / iOS WebKit). Kódex is a calm, full-contrast
reader: a persistent index **spine** with scroll-spy, **hanging article
numerals**, strong Part dividers, and a one-line **colophon** of sources,
cross-references, and status under each article. No scroll-driven motion,
so nothing to disable under `prefers-reduced-motion`. The Tekercs idea
lives on as a separate JS-driven prototype for possible later use.

## Run

```sh
npm install
npm run dev      # local dev server
npm run build    # static output to dist/  (103 pages)
npm run preview  # serve the built dist/
```

Node ≥ 18.17 (developed on Node 26).

## How it fits together

```
src/
  content.config.ts             two collections (en, hu) via glob over ../articles, ../translation
  lib/
    constitution.ts             load + merge both layers by filename, order Preamble → 1…101
    parts.ts                    Roman-numeral → Hungarian Part names (from alkotmany.md)
    remark-strip-first-heading.mjs   drops the in-body "## N. cikk — Title" (rendered separately)
  layouts/Base.astro            shell, topbar, footer, client script (lang toggle, spine scroll-spy)
  components/
    Spine.astro                 the index rail
    ArticleView.astro           one unit (Preamble or article), HU primary + EN toggle
    Colophon.astro              sources · cross-refs · status
  pages/
    index.astro                 landing: Preamble hero + method + CTA
    alkotmany.astro             the full Kódex reader (spine + all units)
    alkotmany/[slug].astro      one article per page (canonical deep link)
  styles/global.css             design tokens (from DESIGN-SYSTEM.md) + Kódex styles
public/favicon.svg              the "mi" mark
```

## Deliberate deviations from `site/ARCHITECTURE.md`

- **No Tailwind.** A bespoke typographic document gains little from
  utility classes; hand-authored token CSS keeps the only dependency
  `astro`. Revisit if utility velocity is wanted later.
- **Fonts.** Production should self-host Literata + Inter (drop into
  `public/fonts/`, add `@font-face` to `global.css`). Until then a strong
  system serif/sans stack renders well on macOS/iOS.

## Notes for contributors

- The site is read-only over the constitution text; edits happen to the
  Markdown in `../articles` and `../translation`. A YAML caveat: any
  frontmatter scalar containing `": "` (colon-space) must be quoted, or
  Astro's stricter `js-yaml` parser will reject it.
- Not yet built (next): `/kozerthetoen`, `/modszertan`, `/reszvetel`,
  the `/en` mirror, self-hosted fonts, Pagefind search, the CI sync guard.
