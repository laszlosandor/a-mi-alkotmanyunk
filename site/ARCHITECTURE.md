# Public website architecture

Current implementation; shell and content model revised in November 2026.
`DESIGN-SYSTEM.md` governs appearance; `README.md` governs operation. The
older Tekercs and Tailwind concepts are superseded by this document.

## Purpose and editorial boundary

The site presents a public discussion draft. Its next milestone is a media
launch that invites useful, clause-specific feedback. László Sándor edits
the maintained edition. English controls the initial baseline; Hungarian
contributions are welcome without a translation. Accepted substantive
changes must be reconciled in both languages before release.

The constitutional Markdown remains authoritative. Site copy explains
its status without claiming legal validity, exhaustive verification, or
independent expert review. Source notes distinguish comparative models
from endorsements and proofs of effectiveness.

## Stack and content pipeline

- Astro 7 static output, built on Node 24 LTS; the Cloudflare Worker
  `ami-alkotmanyunk-site` serves `dist/` as static assets (with the Pages
  project `a-mi-alkotmanyunk` retained behind the route as fallback) and runs
  `worker/index.js` only for `/api/*`. No runtime framework, server rendering,
  account system, or database is needed for reading and search.
- Comparative alignment components (`EuropeMap.astro`, `PeerTable.astro`,
  `ArticleAlignment.astro`) render the 50-country benchmark, 48-country
  European map and per-article question shares directly from the committed
  `public/data/alignment.json` release.
- Token CSS and self-hosted Literata/Inter fonts. No Tailwind or React.
- Content-layer `glob()` loaders read `../articles`, `../translation`
  and `../tartalom` directly. A missing or orphaned
  language counterpart fails the build instead of silently substituting
  English in a Hungarian page.
- An explicit `unified()` processor runs three remark plugins: heading
  stripping, article-reference linking and Hungarian typography, in that order. `compressHTML: true` preserves prose spacing through
  the Astro 7 migration.
- Stable Hungarian slugs come from the checked-in `slugs-hu.json` crosswalk.
  The same slugs identify counterpart English article pages. Existing
  Hungarian URLs do not change.
- Pagefind creates separate HU/EN indexes from each page's primary text.
  Its Component UI runs only on the search routes. Counterpart text,
  navigation, and apparatus are excluded from indexing. Full readers are
  not separately indexed, avoiding duplicated results.
- The build generates `sitemap.xml` from produced routes and excludes 404.
  Canonical and alternate links use trailing slashes consistently.

The September 2026 [Elena assessment](ELENA-ASSESSMENT.md) retains native
reader controls. Elena's light-DOM model fits the architecture, but the
current controls do not need its reactive component machinery. A future
interactive review widget can be evaluated independently of the static reader.

## One shell, quiet text (November 2026)

Every page uses the same header, retractable sidebar and footer
(`src/layouts/Base.astro`). The header has four things: the sidebar toggle, the
wordmark, search, and one link to the same page in the other language (or to
the other language's home page where no counterpart exists). There is no
in-place "all in English" toggle.

The sidebar holds the site's pages and the contents of the constitution, one
collapsible group per Part (`src/components/Toc.astro`). On wide screens it is
a column that can be collapsed, and the choice is remembered; on narrow screens
it is a panel that opens above the text. Without scripts it is simply shown.

**The full text** (`/alkotmany/`, `/en/constitution/`) shows each article in
the page's language only, with one link, "Részletek" / "Details", to the
article's own page. Sources, versions, the other language and suggestion
buttons are not in the scroll.

**The article page** carries the apparatus (`src/components/Apparatus.astro`):
"Szöveg: HU | EN" swaps this article's body in place; "Lásd még" lists the
foreign provisions the frontmatter points to, linked to that constitution on
Constitute; then related articles, the way to propose a change, and the
version. The label is "Lásd még", not "Források", until the provenance
rebuild has verified each entry word for word.

**Auxiliary pages are Markdown.** Every file in `../tartalom/` (Hungarian file
names; English under `tartalom/en/`) becomes a page at its own name through
`src/pages/[page].astro`. Frontmatter: `title`, `rovid`, `leiras`, optional
`lang`. No auxiliary copy lives in `.astro` files.

**References are linked at build time.** `src/lib/remark-article-refs.mjs`
turns "43. cikk", "a 24. cikk (3) bekezdése", "88–91. cikk", "Article 47" and
"Articles 87 and 88" into links, in the constitution and in `tartalom/` alike,
so the Markdown stays plain. A foreign provision is written as a Markdown link
to that constitution, which the plugin leaves alone. Each link has a `title`
(the tooltip everywhere) and `interestfor`; where the browser supports
interest invokers, one shared `popover="hint"` shows the target's title and
opening words from `/cikkek.json` or `/en/articles.json`. In the full text the
links are rewritten to same-page anchors.

Every page has a single h1. In the full text, Parts are h2 and articles h3.
Article targets accept programmatic focus. The full text uses
`content-visibility: auto` below its first entries.

## Participation and privacy

Each article page offers the site's own Hungarian form (`/javaslat/`, when
`PUBLIC_FEEDBACK_ENABLED` is set) and the prefilled GitHub issue form. The
form posts to `/api/javaslat`, where `worker/index.js` (and the Pages fallback
`functions/api/javaslat.js`) forwards to the private feedback Worker through
its `FEEDBACK` service binding; the recipient, sender and verification secret
live only in private server configuration. See
[the feedback runbook](../workers/feedback/README.md). No tracking code is used.

## Quality gates and remaining verification

`npm run check` is a real noninteractive type check. CI also validates
constitutional consistency and generated artefacts, then builds the site.
A successful build is necessary but does not establish semantic translation
accuracy or accessibility in every assistive technology.

Verify both-language search → clause → contribution journeys, mobile
contents, keyboard focus, no-JS reading, primary-language indexing, stable
slugs, security headers, sitemap, and true 404 responses on a deployment
preview. Local browser checks are recorded in the implementation handoff.
Production deployment and provider delivery remain distinct verification
steps; local tests cannot certify Cloudflare dashboard configuration.

Prefer human reading and participation improvements over optional agent
discovery services or paid hosting features. Public Markdown sources are
already linked; no DNS/security changes are required for this architecture.
