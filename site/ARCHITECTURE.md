# Public website architecture

Current implementation, refreshed for the media launch in September 2026.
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

- Astro 7 static output, built on Node 24 LTS; Cloudflare Pages serves the
  generated files. No runtime framework, server rendering, account system,
  or database is needed for reading and search.
- Token CSS and self-hosted Literata/Inter fonts. No Tailwind or React.
- Content-layer `glob()` loaders read `../articles`, `../translation`,
  and the plain-language companion directly. A missing or orphaned
  language counterpart fails the build instead of silently substituting
  English in a Hungarian page.
- An explicit `unified()` processor preserves the two presentation-only
  remark plugins. `compressHTML: true` preserves prose spacing through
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

## Reader and navigation

The Kódex reader keeps all primary text at full contrast. A left contents
spine, hanging article numbers, semantic Part headings, and a quiet
colophon support long reading. IntersectionObserver updates the current
contents link; it never controls the visibility of constitutional text.

Every page has a single h1. In full readers, Parts are h2 and articles h3;
the preamble is h2. Standalone article headings are h1. Article targets
accept programmatic focus after a mobile contents selection.

The top language link navigates to the complete counterpart page, including
its headings, contents, search, and navigation. A per-article control
explicitly compares only the body text, keeping the page's surrounding
language unchanged. Alternate page links work without JavaScript; script
controls appear only once their handlers have loaded. Without JavaScript,
the complete primary text and contents remain readable. Search always
links to the full text for browser Find.

Cross-document view transitions are decorative and reduced-motion aware.
The full reader uses `content-visibility: auto` below its first entries;
no scroll-driven fading or polyfill is shipped.

## Participation and privacy

GitHub Issue Forms are primary: visible public discussion, focused fields,
and prefilled article numbers. Reader colophons link to a clause's own page
and suggestion form. Direct Markdown edits are the advanced path.

The account-free fallback is a native Hungarian `/javaslat/` page. Tally is
not used. `PUBLIC_FEEDBACK_ENABLED` and a public Turnstile site key enable it
only after delivery and language verification. A same-origin Pages Function
forwards to a private Worker through a service binding. The recipient, sender
and verification secret live only in private server configuration. No visitor
account or database is added. The reading/search site remains static.

The form asks for the clause, proposal and reason, optional reply contact, and
separate publication/credit choices. Validation, pending, error and acceptance
messages are Hungarian even in an English browser. Turnstile explicitly uses
`hu` and loads after an intentional send attempt. Consent and publication are
separate; private handling is the default. No tracking code is added.

See [the feedback runbook](../workers/feedback/README.md) for the uncompleted
account setup, delivery checks, private binding restriction, retention/deletion
procedure and narrow permission exception needed for any DNS/security changes.
Until those checks pass, the fallback link is hidden and `/javaslat/` explains
in Hungarian that sending is not yet available.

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
