# Landing site — architecture

*Companion to `research/PLAN.md` §9. This file is the in-repo design
document for the public-facing website. The website itself will be
built when the drafting phase has produced enough articles to warrant
publication.*

---

## 1. Goals (in priority order)

1. **Present the current draft beautifully.** The Hungarian-language
   text is the primary deliverable. English is the working text and the
   bridge to comparative sources. Both are shown.
2. **Invite contributions through GitHub** — both web-UI edits to the
   Hungarian text and full fork-and-PR workflows. The site is a
   gateway to the repository, not a replacement for it.
3. **Explain the work** — methodology, sources, acknowledgements,
   licence. The reader should understand *how* the draft was produced
   and *who* contributed.
4. **Be unobtrusive about analytics.** No cookie banner, no PII, no
   third-party trackers. Cloudflare Web Analytics is the chosen
   provider.
5. **Work everywhere.** Modern phones, tablets, desktops; landscape and
   portrait; major browsers; Lighthouse 100/100/100/100 as the
   non-negotiable baseline.

## 2. Decisions confirmed by the user

| Decision | Choice |
|---|---|
| Hosting | **Cloudflare Pages** with the Cloudflare-registered domain (TBD — see §6) |
| Content scope | **Both Hungarian and English**, side-by-side toggle |
| Analytics | **Cloudflare Web Analytics** (cookieless, no consent banner) |
| Static-site generator | Astro 5 (per `PLAN.md` §9b — sober palette, dignified type) |
| Folder layout | Single `prompts/` tree (consolidated) |

## 3. Technology stack

- **Astro 5** for the static-site generator.
- **Tailwind CSS v4 (Oxide)** for styling, with the design tokens in §4.
- **MDX** for any page that needs interactive components inline.
- **View Transitions API** for the HU↔EN language toggle (instant,
  client-side, no rebuild).
- **Pagefind** for on-device full-text search (v2; not at launch).
- **Cloudflare Pages** for hosting + CI/CD.
- **Cloudflare Web Analytics** for traffic analytics.
- **GitHub Actions** for build previews on PR.

No framework above Astro. No runtime JS framework. The interactive
bits (language toggle, sidebar) are tiny Astro islands that ship
~5 KB JS each.

## 4. Design tokens

```js
// site/src/styles/tokens.js (abridged)
export const colors = {
  ink:    "#1c2118",   // deep green-black, body text
  surface:"#fafaf7",   // warm off-white, page background
  paper:  "#f4f2eb",   // subtle stone, article cards
  rule:   "#d9d6cc",   // hairlines and dividers
  accent: "#3a5a3a",   // forest green for links and active state
  alert:  "#7a3a1a",   // umber for warnings; rare
};
export const type = {
  serif:  '"Source Serif 4", "Literata", "Charter", Cambria, serif',
  sans:   '"Geist", "Inter", system-ui, sans-serif',
  mono:   '"JetBrains Mono", "Fira Code", ui-monospace, monospace',
  scale:  { base: "1.125rem", lh: 1.6, h1: "3rem", h2: "2rem", h3: "1.375rem" },
};
```

Rationale:
- Cool, sober palette. Deliberately *not* red-white-green nationalism;
  the project is civic-republican in register.
- Source Serif 4 / Literata both have proper Hungarian diacritics
  including the long umlaut (`Ő`, `Ű`).
- Generous type sizes (18 px base) for serious reading on mobile.
- Zero emoji. Zero stock photography. The dignity is in the restraint.

## 5. Repo layout

```
site/
├── ARCHITECTURE.md          ← this file
├── astro.config.mjs
├── package.json
├── public/
│   ├── favicon.svg
│   ├── og-card.png          ← share preview card
│   └── _headers             ← Cloudflare security headers
├── src/
│   ├── pages/
│   │   ├── index.astro                       ← HU homepage
│   │   ├── alkotmany/[slug].astro            ← one article page per article
│   │   ├── alkotmany/index.astro             ← article index
│   │   ├── modszertan.astro                  ← methodology in HU
│   │   ├── forrasok.astro                    ← sources + acknowledgements
│   │   ├── en/                               ← English mirror tree
│   │   │   ├── index.astro
│   │   │   ├── constitution/[slug].astro
│   │   │   ├── methodology.astro
│   │   │   └── sources.astro
│   │   └── 404.astro
│   ├── layouts/
│   │   ├── Base.astro                        ← head, footer, lang attrs
│   │   └── ArticlePage.astro                 ← article header, sidebar, toggle
│   ├── components/
│   │   ├── LangToggle.astro
│   │   ├── InspiredBySidebar.astro
│   │   ├── GlossaryTooltip.astro
│   │   ├── ContributeCTA.astro
│   │   └── StatusBadge.astro                 ← "draft v1", "approved" etc.
│   ├── content/
│   │   ├── config.ts
│   │   ├── articles-hu/                      ← symlinks to /translation/*.md
│   │   └── articles-en/                      ← symlinks to /articles/*.md
│   └── styles/
│       ├── tokens.js
│       └── global.css
└── tests/
    ├── lighthouse.test.mjs                   ← perf/a11y/SEO/best-practices = 100
    └── snapshots/
.github/
└── workflows/
    └── site.yml                              ← build + deploy to Cloudflare Pages
```

The `src/content/articles-hu/` and `articles-en/` are *symlinks* to
`/translation/` and `/articles/` respectively, so the site stays in
lockstep with the canonical Markdown without duplication.

## 6. Open hosting parameters

These need answers before the site launches:

1. **Domain name.** The user has a Cloudflare-registered domain
   reserved for this project. The site will be deployed at that
   domain (e.g. `ujmagyaralkotmany.hu`, `alkotmany.org`, etc.).
   Decision: TBD.
2. **Cloudflare account / project name.** A new Cloudflare Pages
   project is needed. Name suggestion: `uj-magyar-alkotmany`.
3. **Build-time environment variables.** None at launch (no API keys
   needed for the static build). Cloudflare Web Analytics is enabled
   in the Cloudflare dashboard, not via env vars.
4. **DNS records.** `A`/`AAAA` to Cloudflare Pages, `CAA` for Let's
   Encrypt, `MX`/`TXT` if email or verification is needed.

## 7. Accessibility and i18n

- All pages have `lang="hu"` or `lang="en"` on `<html>`.
- HU and EN articles are linked via `<link rel="alternate" hreflang>`.
- Heading hierarchy is strict (one `<h1>` per page; `<h2>`, `<h3>`
  nested correctly).
- Contrast minimum 7:1 (AAA) for body text.
- All interactive elements reachable via keyboard.
- No autoplaying media, no animations beyond View Transitions.
- Skip-to-main-content link on every page.

## 8. Performance budgets (Lighthouse and CWV)

- Largest Contentful Paint < 1.5 s on 4G (mid-range Android).
- Cumulative Layout Shift < 0.01.
- Total Blocking Time < 100 ms.
- Page weight under 200 KB per article (HTML+CSS+fonts+JS combined,
  excluding the article text itself).
- All fonts self-hosted with `font-display: swap` and proper
  preloading.

## 9. Contribution flow exposed by the site

Every article page has a "Javaslat" call-to-action that links to the
GitHub web-UI edit URL for the article's Hungarian file
(`https://github.com/USER/REPO/edit/main/translation/NN-slug.md`).
A secondary "Fork és PR" link points to the repo fork page.

The site does *not* host a comment system or any account flow. All
contribution conversation happens in GitHub issues and PRs, which the
existing `CONTRIBUTING.md` describes.

## 10. Licensing on the site

- **Constitution text (HU and EN):** CC BY-SA 4.0 (project licence
  TBC — confirm in `LICENSE`).
- **Site code (templates, styling, scripts):** MIT.
- **Constitute Project quotations** in `inspired_by` blocks: CC BY-NC
  3.0; attribution rendered in the per-article sidebar.
- **CCP characteristics/chronology** data is not redistributed by the
  site (only derived prevalence/durability figures may appear, with
  attribution).

## 11. Launch readiness checklist

When the drafting phase produces a coherent v1 (target: all 103
articles drafted and consistency-reviewed), the site goes live. Before
that:

- [ ] Domain confirmed and DNS configured on Cloudflare.
- [ ] Initial Astro project scaffold committed under `site/`.
- [ ] Cloudflare Pages project created and bound to the repo.
- [ ] At least 25 articles drafted (so the navigation has content).
- [ ] `SOURCES.md` and acknowledgements page complete.
- [ ] Lighthouse audit: 100/100/100/100.
- [ ] OpenGraph card and favicon designed.
- [ ] Hungarian copy reviewed by a native speaker.
- [ ] Initial set of GitHub issue templates (`bug`, `proposal`,
      `kérdés`, `vita`).

## 12. Next concrete site step

When the user gives the go-ahead:

1. Decide and provide the domain name (§6.1).
2. Create the Cloudflare Pages project bound to this GitHub repo.
3. Scaffold the Astro project (`pnpm create astro@latest site --
   --template minimal --typescript strict`).
4. Wire the symlinks and the build config.
5. Land a placeholder homepage and one article page.
6. Iterate on the typography and component design with the user.

Until then, this file is the single design reference.
