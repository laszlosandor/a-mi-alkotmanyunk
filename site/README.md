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
  content.config.ts             three collections: en, hu (glob over ../articles,
                                ../translation) + docs (../kozertheto-kiadas.md)
  lib/
    constitution.ts             load + merge both layers by filename, order Preamble → 1…101
    parts.ts                    Roman-numeral → Hungarian Part names (from alkotmany.md)
    site.ts                     repo URL, issue-form deep links, verified source URLs
    remark-strip-first-heading.mjs   drops the in-body "## N. cikk — Title" (rendered separately)
    remark-hu-typography.mjs    NBSP joins: "37. cikk" never breaks at a line end
  layouts/Base.astro            shell, topbar, localized footer, client script
                                (lang toggle, spine drawer, scroll-spy + aria-current)
  components/
    Spine.astro                 the index rail (HU or EN labels via `primary`)
    ArticleView.astro           one unit; `primary` picks the first layer, the other
                                stays one toggle away; `defer` = content-visibility
    Colophon.astro              sources (linked to Constitute) · cross-refs · status;
                                single pages add the pre-filled "Javaslat" button
  pages/
    index.astro                 landing: Preamble hero + method + CTA
    alkotmany.astro             the full Kódex reader (spine + all units)
    alkotmany/[slug].astro      one article per page (canonical deep link)
    kozerthetoen.astro          the plain-language companion, rendered in place
    modszertan.astro            the method: weights, data, process, honesty
    reszvetel.astro             participation: issue forms first, web-edit second
    en/index.astro              English landing
    en/constitution.astro       English Kódex reader (EN primary, HU toggle)
  styles/global.css             @font-face + design tokens (from DESIGN-SYSTEM.md) + Kódex styles
public/
  favicon.svg                   the "mi" mark
  apple-touch-icon.png          180×180 raster of the mark
  fonts/                        Literata + Inter variable woff2 (latin, latin-ext) + OFL licenses
```

**Pipeline caveat:** the content layer caches rendered entries in
`site/.astro/` keyed on *content*; after editing a remark plugin, delete
that directory (or the old HTML keeps being served, even across restarts).

## Deliberate deviations from `site/ARCHITECTURE.md`

- **No Tailwind.** A bespoke typographic document gains little from
  utility classes; hand-authored token CSS keeps the only dependency
  `astro`. Revisit if utility velocity is wanted later.
- **Font budget.** §9 caps a page at ~200 KB excluding text; the six
  variable woff2 slices total ~400 KB on a cold cache. Accepted: full
  Hungarian coverage (ő ű Ő Ű verified programmatically in the files)
  and true optical sizing outweigh the bytes, `font-display: swap` +
  `font-size-adjust: from-font` keep text visible and stable while they
  load, and the files cache once for all 108 pages. Revisit with
  fonttools instancing (wght subrange) if it ever matters.
- **English slugs on Hungarian URLs.** `/alkotmany/[slug]` slugs come
  from the repo filenames (`48-president-status-and-election`). Owner
  decision pending on Hungarian slugs before launch — changing URLs
  after sharing is worse than either option.

## Deploying (Cloudflare Pages)

Create the Pages project bound to the repo with:

| Setting | Value |
|---|---|
| Root directory | `site` |
| Build command | `npm run build` |
| Output directory | `dist` |
| Node version | 22 (env var `NODE_VERSION=22`) |

`public/_headers` ships the cache + security headers. After the first
deploy: bind `amialkotmanyunk.hu`, enable Cloudflare Web Analytics in
the dashboard (cookieless — no code change), and re-run Lighthouse on
the deployed URL. Local-throttled baseline (2026-07-04): landing
92/100/100/100, article 92/100/100/100, full reader 89/100/100/100,
search 96/100/100/100 — CLS 0 and TBT 0 ms everywhere; the perf gap is
the simulated-4G font fetch, expected to close on the CDN.

### Agent readiness (Cloudflare / isitagentready.com checklist)

Repo side — shipped 2026-07-10:

- **`/sitemap.xml`** — written at build time by `src/lib/sitemap.mjs`
  from the routes the build actually produced (drift is impossible by
  construction); canonical trailing-slash URLs; referenced from
  `public/robots.txt`.
- **`/robots.txt`** — allows everything and names the sitemap.
  Cloudflare AI Crawl Control prepends its Content Signals block to
  this file at the edge; the origin file (with the `Sitemap:` line)
  is served beneath it.
- **RFC 8288 `Link` headers on `/`** (in `public/_headers`):
  `rel="describedby"` → `/modszertan/`, `rel="search"` → `/kereses/`.
  Deliberately no `api-catalog`/`service-desc`/`service-doc` — the
  site has no API to advertise.
- **`404.astro`** — without a 404 page, Pages runs in SPA-fallback
  mode and serves the homepage with HTTP 200 for *every* missing path
  (this is why the checker reported "sitemap.xml not found" while the
  URL returned 200). A real 404 page switches that off so status codes
  are trustworthy.

Dashboard/DNS side — owner, in Cloudflare (not possible from the repo):

- **Markdown for Agents** (`Accept: text/markdown` negotiation): zone →
  **AI Crawl Control** → enable. Requires a **Pro or Business plan**;
  on Free the checker item stays unmet.
- **DNS-AID** (draft-mozleywilliams-dnsop-dnsaid): publish an HTTPS
  (SVCB, RFC 9460) record for the discovery entrypoint, e.g.
  `_index._agents.amialkotmanyunk.hu` in ServiceMode with `alpn="h2"`
  targeting the site host, and enable **DNSSEC** (DNS → Settings →
  DNSSEC, then add the DS record at the registrar). `_a2a._agents` is
  deliberately not published — the site has no agent-to-agent endpoint.

## Notes for contributors

- The site is read-only over the constitution text; edits happen to the
  Markdown in `../articles` and `../translation`. A YAML caveat: any
  frontmatter scalar containing `": "` (colon-space) must be quoted, or
  Astro's stricter `js-yaml` parser will reject it (the CI site-build
  job catches this on every PR).
- Article URLs use the Hungarian slugs from `src/lib/slugs-hu.json` —
  regenerate additions with `python3 ../scripts/generate-hu-slugs.py`;
  existing entries are never overwritten (URL stability).
- Still open: Lighthouse on the deployed site, a native-speaker pass
  over the site copy, and the dashboard half of agent readiness
  (Markdown for Agents, DNS-AID — see “Deploying” above).
