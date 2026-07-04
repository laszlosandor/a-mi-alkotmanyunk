# Landing site — architecture

*Companion to `research/PLAN.md` §9 and `site/DESIGN-SYSTEM.md` (visual
language, tokens, components — the design authority). This file is the
in-repo engineering design for the public-facing website. Revised
2026-06-11 with a fresh eye, after the draft reached completion
(102 units, Preamble + Articles 1–101, Hungarian layer at hu-v2).*

---

## 1. Goals (in priority order)

1. **Present the draft with ceremony, not clutter.** The Hungarian text
   is the public face; English is the working layer and the bridge to
   comparative sources. The presentation should feel like a civic
   document, not a blog: dignified, contemporary, reassuringly
   competent. Markdown is the source; the site is its formal dress.
2. **Invite participation without intimidating anyone.** A reader with
   no GitHub account should reach a Hungarian-language suggestion form
   in one tap; a developer should reach the file in the web editor in
   two. The site is a gateway to the repository, not a replacement.
3. **Explain the method** — peer-nation learning, CCP/Constitute data,
   the decision log. The reader should be able to check *why* any
   article says what it says.
4. **No surveillance.** No cookie banner, no PII, no third-party
   trackers. Cloudflare Web Analytics only.
5. **Work everywhere, fast.** Progressive enhancement throughout;
   Lighthouse 100/100/100/100 as the baseline; the text must be fully
   readable with CSS effects unsupported, JS disabled, or motion off.

## 2. Decisions (confirmed + new)

| Decision | Choice | Status |
|---|---|---|
| Hosting | Cloudflare Pages, Cloudflare-registered domain | confirmed |
| Languages | Hungarian primary, English layer, per-article toggle | confirmed |
| Analytics | Cloudflare Web Analytics (cookieless) | confirmed |
| Generator | Astro 5, no runtime framework; islands only where needed | confirmed |
| Styling | Tailwind CSS v4 + design tokens from `DESIGN-SYSTEM.md` | confirmed |
| Reading experience | **"Kódex"** static reader (spine + colophon) — chose over kinetic "Tekercs" after mobile/iOS testing (§4) | decided 2026-07-02 |
| Styling | vanilla token CSS (Tailwind dropped — bespoke typographic site) | changed 2026-07-02 |
| Apparatus | per-article **metadata rail** from frontmatter (§5) | new 2026-06-11 |
| Participation | Hungarian GitHub **Issue Forms** first, web-edit PR second (§7) | new 2026-06-11 |
| Bilingual drift | CI guard on `translated_from` + checker layer 9 (§6) | new 2026-06-11 |
| Domain | `amialkotmanyunk.hu` is the working candidate (shortlist kept privately) | open |

## 3. Technology stack

- **Astro 5** static output; content collections via the content-layer
  `glob()` loader pointed **directly at `../translation/` and
  `../articles/`** (base-path loaders; no symlinks — they break on
  Windows checkouts and in some CI). The repo's Markdown stays the
  single source of truth; the site has no copy step.
- **Tailwind CSS v4 (Oxide)** with tokens defined once in
  `DESIGN-SYSTEM.md` and exported as CSS custom properties.
- **View Transitions** for HU↔EN toggle and article navigation
  (`@view-transition` cross-document where supported; decorative, so
  no fallback needed beyond instant navigation).
- **Pagefind** for on-device full-text search (post-launch, v1.x).
- **GitHub Actions**: build + deploy previews per PR — a reviewer who
  edits one Hungarian sentence sees the rendered page in the PR.
- **No runtime JS framework.** Islands budget: language toggle,
  suggestion-link builder, search. ~5 KB each.

## 4. The reading experience: "Tekercs"

One continuous vertical document — the scroll as the metaphor (the
object, not the skeuomorph). Three candidate patterns were weighed:

- **Accordion** (collapse/expand per article) — rejected as the primary
  reading mode: it hides text from find-in-page and from skimming, and
  a constitution must be *searchable* above all. Retained only for the
  apparatus (§5) using `<details>` + `hidden="until-found"`, which
  keeps collapsed content findable, deep-linkable, and indexable.
- **Carousel** (one article per slide) — rejected: horizontal paging
  fights long legal text, deep links, and accessibility; it
  miniaturises the document into cards.
- **Scroll-focus reader** — **chosen.** The full text flows naturally;
  the article in the viewport's focus band renders at full contrast
  while preceding and following articles sit at reduced opacity,
  resolving as they enter focus. Reading feels like moving a magnifier
  along a scroll; the document never stops being one object.

Implementation (per the modern-web-guidance patterns, 2026-05 snapshot):

- **CSS scroll-driven animations**: each `<article>` carries an
  anonymous `view()` timeline driving an opacity/letter-contrast
  keyframe (compositor-friendly properties only: `opacity`,
  `transform`). `animation-range` tuned so an article is at 100% for
  the middle ~50% of its viewport traversal.
- **Feature-gate**: `@supports ((animation-timeline: view()) and
  (animation-range: entry))`. The effect is decorative → **progressive
  enhancement, no JS fallback** (Firefox simply shows the clean static
  page). Do not ship a scroll-listener polyfill.
- **`@media (prefers-reduced-motion: reduce)`**: all scroll-linked
  animation off, full opacity everywhere. Mandatory.
- **Long-document hygiene**: `content-visibility: auto` +
  `contain-intrinsic-size` on off-screen articles for the assembled
  full-text page; Part headings as scroll-margin landmarks; the sticky
  TOC rail highlights the focused article (same `view()` timelines).
- Find-in-page must always work: no `display: none` over any
  constitutional text, ever.

Pages:

```
/                     landing: Preamble as hero, the invitation, the method in three sentences
/alkotmany            the Tekercs — full Hungarian text, one page
/alkotmany/[NN-slug]  one article per page (canonical deep link, metadata rail open)
/kozerthetoen         the plain-language companion (kozertheto-kiadas.md)
/modszertan           methodology: weights, data, decision log pointers
/reszvetel            participation: forms, web-edit walkthrough, house rules
/en/…                 English mirror (constitution, methodology, sources)
```

## 5. The metadata rail (apparatus around the text)

Everything the project already knows about an article — frontmatter
`primary_sources` (country, article, why), `references_articles` /
`referenced_by_articles`, status, Hungarian-baseline flag, the English
counterpart — rendered **around** the focused article without competing
with it:

- Desktop: a narrow margin column beside the focused article; small
  type (`--step--1`), muted ink (§ DESIGN-SYSTEM "rail"), flag-free
  country codes in small caps (DE 1, PL 4), each linking to the
  Constitute Project's constitution page; cross-references as quiet
  chips (→ 43); "EN" toggles the working text inline.
- Mobile: the same rail folds into a `<details
  class="rail">` *below* the article text, animated with
  `interpolate-size: allow-keywords` → `block-size: auto` transitions,
  content marked `hidden="until-found"` so found-in-page still opens it.
- The rail never exceeds ~30% of visual weight: one ink colour at
  reduced opacity, no boxes, hairline separation only.
- Data pipeline: a small build script (`site/scripts/apparatus.ts`)
  reads both frontmatter sets at build time and emits one JSON per
  article; no client fetches.

## 6. Bilingual sync: how the two layers stay honest

- `articles/` is the **drafting master** (substance); `translation/`
  is the **public equal text** (the deliverable). Every translation
  frontmatter already carries `translated_from: <EN status>`; the
  repo's `scripts/check-cross-refs.py` layer 9 fails when the English
  moves and a translation goes stale.
- **CI guard (to add at scaffold time)**: a GitHub Action runs
  `scripts/check-cross-refs.py` on every PR; PRs that touch only one
  language layer of an article get an automatic `needs-sync` label and
  a Hungarian comment explaining what to do (template in §7).
- The site renders the per-article `translated_from`/`status` pair as
  the status badge, so drift is *visible in public*, not hidden.

## 7. Participation: normie-first

Primary path — **GitHub Issue Forms, in Hungarian** (no git, no fork,
no Markdown required):

- `javaslat.yml` — "Szövegjavaslat egy cikkhez": article number field
  (pre-filled when arriving from an article page), "jelenlegi szöveg" /
  "javasolt szöveg" / "miért" textareas.
- `eszrevetel.yml` — "Általános észrevétel" (anything that is not a
  concrete text proposal).
- `hiba.yml` — "Hiba a két nyelvi változat között" (mismatch reports).
- `config.yml` — blank issues off; contact links to the participation
  page and the méthodology page.

Every article page renders a **"Javaslat ehhez a cikkhez"** button that
deep-links the form with the article number and title pre-filled via
URL parameters. Secondary path for the git-comfortable: "Szerkesztés
GitHubon" linking the web editor at
`github.com/<owner>/<repo>/edit/main/translation/<file>` (the web
editor forks automatically), plus the PR-preview deploys from §3.
The site hosts no comment system and no accounts.

## 8. Accessibility and i18n

- `lang="hu"` / `lang="en"` correct on every element that switches
  language (the EN inline toggle swaps `lang` too); `hreflang`
  alternates between mirrored pages.
- WCAG 2.2 AA minimum; body text contrast ≥ 7:1 (AAA) per
  DESIGN-SYSTEM; visible `:focus-visible` rings; skip-link; strict
  heading hierarchy.
- All motion behind `prefers-reduced-motion`; no autoplay; no
  parallax beyond the focus fade.
- Fonts subset **must include the full Hungarian set (ő, ű, Ő, Ű)** —
  verify in the subsetting step, not by eye.

## 9. Performance budgets

- LCP < 1.5 s on mid-range Android over 4G; CLS < 0.01; TBT < 100 ms.
- ≤ 200 KB per article page all-in (excl. article text);
  the full Tekercs page relies on `content-visibility` and stays under
  450 KB transferred at first paint.
- Self-hosted fonts, `font-display: swap`, preloaded; zero third-party
  requests.

## 10. Licensing on the site

- Constitution text (HU + EN): CC BY-SA 4.0 (confirm in `LICENSE`).
- Site code: MIT.
- Constitute Project quotations: CC BY-NC 3.0, attributed in the rail.
- CCP datasets are not redistributed; only derived figures appear,
  with attribution on /modszertan.

## 11. Launch checklist (state of 2026-06-11)

- [x] Draft complete (Preamble + 1–101, consolidated numbering).
- [x] Hungarian layer complete (hu-v2, bilingual-reviewed).
- [x] `SOURCES.md` regenerated (22 sources, 234 citations).
- [x] Issue Forms added (`.github/ISSUE_TEMPLATE/`, 2026-06-11).
- [x] Git history stripped of restricted data (`strip-history.sh`).
- [ ] Domain confirmed (`amialkotmanyunk.hu` candidate) + DNS.
- [ ] Cloudflare Pages project bound to the repo.
- [x] Astro scaffold under `site/` — Kódex reader, content layer over
  `../articles` + `../translation`, **103 pages, builds green**
  (2026-07-02).
- [x] Self-hosted fonts (HU set verified), all pages (`/kozerthetoen`
  `/modszertan` `/reszvetel` `/kereses`, `/en` mirror), Hungarian
  slugs via checked-in crosswalk, Pagefind, CI sync guard, tricolor
  "mi" + OG card + touch icon, `_headers` (2026-07-03/04).
- [ ] Native-speaker pass over site copy (after hu-final proofread).
- [x] OG card + favicon per DESIGN-SYSTEM (tricolor sheen, 2026-07-04).
- [ ] Lighthouse on the deployed preview (local-throttled baseline:
  a11y/BP/SEO 100 everywhere, perf 89–96 with CLS 0 — see site/README).

## 12. Next concrete steps

1. Register the domain; create the Pages project.
2. Scaffold Astro 5 (`site/` workspace), wire the glob loaders and the
   apparatus build script, port tokens from DESIGN-SYSTEM.
3. Build order: Base layout → Tekercs page → article page + rail →
   landing → participation page → EN mirror → methodology.
4. Re-run the modern-web-guidance searches at implementation time for
   each pattern (scrollytelling, intrinsic-size animation,
   search-hidden-content, view transitions) — guides move.
