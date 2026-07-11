# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Website: LIVE at https://amialkotmanyunk.hu/ (Cloudflare Pages,
   deployed by owner; verified 2026-07-10, 110 pages).** Everything
   from the 2026-07-04 feature-complete list shipped, plus the
   2026-07-10 rounds: **agent readiness** (build-generated
   `/sitemap.xml` + `robots.txt`, RFC 8288 `Link` headers on `/`, real
   404 page — Pages had been soft-200ing every missing URL) and the
   **owner-feedback UX/copy round** (landing "Olvass tovább: 1. cikk →"
   continuation, header language control navigates to the mirror on
   non-unit pages, "Mi ez?" hairline, plain-words footer + licence
   line, /kereses trimmed, EN↔HU sync guidance, "műhely" removed).
   Live CWV (mobile, Slow-4G, 4× CPU): landing LCP 768 ms, reader
   800 ms, CLS 0. **REMAINING:** dashboard half of agent readiness
   (Markdown for Agents needs Pro/Business; DNS-AID records + DNSSEC —
   both documented in site/README §Deploying), Lighthouse re-run on
   the deployed site, native-speaker pass over site copy. A JS-driven
   **"Tekercs II"** scroll prototype is kept on the side for possible
   later use.
2. **hu-final pass with a native legal proofreader** — unblocked (the
   consolidation it waited for is done); the owner schedules it. After
   it: re-run adversarial T-10 if translation-driven changes
   accumulated.
3. **Qubit launch post** — a full Hungarian draft sits in the owner's
   private worksheet (numbers to refresh at publication). Publication
   order: site live → repo public → post.

## Status (2026-07-10)

**Site is LIVE at https://amialkotmanyunk.hu/** (owner bound the domain
and created the Pages project; Cloudflare Web Analytics beacon active,
zone-level bot-challenge JS injected, robots.txt fronted by Cloudflare's
managed Content Signals block). Two commits this session:

1. **Agent readiness (`b783cb1`)** — Cloudflare's four asks triaged: two
   were repo work, shipped: `/sitemap.xml` generated at build time from
   the built routes (`site/src/lib/sitemap.mjs` — drift impossible),
   referenced from a new `public/robots.txt`; RFC 8288 `Link` headers on
   `/` (`describedby` → /modszertan/, `search` → /kereses/; deliberately
   no api-catalog — there is no API). Discovered en route: with no 404
   page, Pages SPA-fallback served the homepage HTTP 200 for every
   missing URL (why the checker said "sitemap.xml not found" despite a
   200) — `404.astro` added. The other two asks are dashboard/DNS-side,
   documented in site/README §Deploying: Markdown for Agents (AI Crawl
   Control toggle, Pro/Business plan) and DNS-AID (HTTPS/SVCB record +
   DNSSEC).
2. **Owner feedback round (`8486549`)** — live QA in Chrome + Safari
   (desktop and 390 px mobile) showed the shipped JS working everywhere
   ("Mind angolul" toggles, TOC drawer opens, all 102 units in DOM);
   the reported dead spots were landing design gaps, fixed at the
   design level: header language control now a real link to the mirror
   on non-unit pages (new `langUnits` Base prop; also works no-JS);
   Preamble hero ends in a continue link; "Mi ez?" opens with a
   hairline (DESIGN-SYSTEM §6 amended); footer rewritten (honesty line:
   first public draft by Claude Code, text evolves with proposals,
   changes public on GitHub; licence line as a plain sentence);
   /kereses trimmed to the box; "Két nyelv, egy szöveg" sync guidance
   on /reszvetel + CONTRIBUTING (needs-sync CI label named); "műhely"
   phrasing removed site-wide; display line no longer hyphenates
   "Magyaror-szág". Live CWV traces (mobile Slow-4G, 4× CPU): landing
   LCP 768 ms, full reader 800 ms, CLS 0.00, third-party cost 12 ms —
   no optimization needed.

**Later same day (owner remote round, `4bf1899`):** three design notes
acted on. (1) "Keresés" sized differently from its sibling buttons —
reproduced in Chrome and root-caused as TWO stacked `<a>`-vs-`<button>`
inheritance asymmetries: `font-size-adjust: from-font` inherits into
links but never into form buttons (sans UI chrome now opts out), and
`.btn` had no `line-height` (links inherited the body's 1.6, buttons
kept UA `normal`); both controls now measure identically. (2) Spine
column widens fluidly (clamp 15→19rem with viewport) and spine links
wrap `text-wrap: pretty` — long Hungarian titles stay unhyphenated
without one-word lines. (3) The landing continue control restyled to
pager grammar (muted sans, inline-end, no box) and **←/→ keyboard
paging** added: full reader steps between units (scrollIntoView +
replaceState), single pages follow the pager (`rel=prev/next`); typing,
modifiers, and inputs never intercepted. DESIGN-SYSTEM §3/§5/§6
amended. Verified in Chrome preview (keys step preambulum→1→2→back;
slug page → next page).

## Status (2026-07-03)

**Site page work completed** (resumed after a session crash; nothing was
lost — the scaffold commit had landed). In-Safari QA via the newly added
Safari MCP (Safari Technology Preview) found and fixed: `:global()`
selectors dead in a plain stylesheet (hero sizes + hanging clause
indents never applied), a ~4300 px first-paint layout shift from the
JS-hidden mobile spine (now CSS-first via an inline `html.js` class),
and a wrong GitHub URL on the landing CTA (repo coordinates centralised
in `src/lib/site.ts`). Then: self-hosted variable fonts (latin +
latin-ext slices; ő ű Ő Ű presence verified with fontTools per
ARCHITECTURE §8; ~400 KB total — §9 budget deviation logged in
site/README), `/kozerthetoen` (renders `kozertheto-kiadas.md` in place),
`/modszertan` (weights, CCP/Constitute attribution, adversarial process,
archaeogenetics note, AI honesty; 22/234 numbers re-verified against
SOURCES.md), `/reszvetel` (three issue forms deep-linked, web-edit
second, house rules), `/en/` + `/en/constitution` (EN-primary reader,
localized chrome, hreflang both ways). Apparatus upgrades: colophon
country codes link to HTTP-verified Constitute pages (HU deliberately
unlinked — the cited baseline is 1949/1989, not the 2011 law), ref chips
on single pages go to sibling pages, single pages carry the pre-filled
"Javaslat ehhez a cikkhez" button. Cutting-edge layer, all verified in
STP: cross-document view transitions (600 ms fade, reduced-motion
gated), `content-visibility: auto` on below-fold reader units (anchor
jumps verified), Hungarian hyphenation, `remark-hu-typography` NBSP
joins ("37. cikk" never breaks), `aria-current="location"` scroll-spy,
theme-color pair, canonical + og:url/locale, apple-touch-icon.
**Gotcha recorded:** the content layer caches rendered entries in
`site/.astro/` by content digest — remark-plugin edits need that
directory deleted. Dark mode verified by token injection (AppleScript
appearance control was blocked). Build green: 108 pages.

## Status (2026-07-02)

**Resumed after the June 12 outage.** Confirmed the 2026-06-11
consolidation + history strip are complete (not re-run). This session:
(1) two reader prototypes shipped as Artifacts for the A/B pick above;
(2) **archaeogenetics decision** — the nine `research/hungen/` papers
stay in the apparatus (`/modszertan`, Qubit), add no origin claim to the
binding text; catalogue in `research/topics/preamble-archaeogenetics.md`,
logged in DECISIONS 2026-07-02, fulfilling PLAN §4a; (3) `research/hungen/`
added to `.gitignore` (copyrighted PDFs — **commit before going public**);
(4) README lightly lifted (owner chose plain-over-literary); (5) the
"socialist echo" memory was already correct (negative filter only) — no
change. Owner steer captured via interview: reading model = compare both;
README = keep plain; origins = methodology note only.

**Later same day (after owner picked Kódex):** built the Astro scaffold
(above); refreshed the private Qubit draft (accurate numbers 22
sources / 234 citations / 50 weighted, plus the archaeogenetics beat);
committed the changeset. **Frontmatter YAML fix:** 6 lines across
`articles/` + `translation/` (01, 24, 66) had unquoted scalars with an
embedded `": "` that the repo's regex tolerated but Astro's `js-yaml`
rejects — now quoted; `check-cross-refs.py` still clean. **Tooling
found but not active here:** the Safari MCP is configured in
`~/.claude.json` only for the `scicongress` project and `$HOME`, not
this repo (hence absent this session — add it to this project to use
in-Safari QA). The `/design-system` `/design-critique` `/design-handoff`
plugin is **not** installed in any registered marketplace; only
`frontend-design` exists (used).

## Status (2026-06-11)

**Pre-adoption consolidation EXECUTED.** 42a → 43; old 43–100 → 44–101;
102 units = Preamble + Articles 1–101, contiguous; "cardinal Act" now
carries definitional pointers at its three pre-definition uses
(38, 40, 41 → 43). Both language layers, all scaffolding, prompts,
SOURCES, and both master documents migrated/regenerated;
`check-cross-refs.py` clean (9 layers); a one-off HU prose↔frontmatter
sweep returned 0 mismatches. Mapping recorded in
`scripts/renumber-42a.py` + DECISIONS 2026-06-11. Historical research
files keep their period numbering by design.

**Git history STRIPPED 2026-06-11** (`strip-history.sh` — restricted
CSVs/PDFs removed from all history; every commit hash changed; the
pre-strip bundle lives outside the repo). Old hashes quoted in dated
notes refer to pre-strip history. Remote `translation` branch deleted
(merged in PR #21). The repo is ready to go public once the site is up;
for absolute certainty about cached objects on GitHub, recreating the
repository fresh (or a GitHub Support GC request) remains an option.

**Register verification (owner round):** pre-1989 socialist
constitutional language confirmed absent from both layers (marker
sweep; DECISIONS 2026-06-11); it is a negative filter only. The
sovereignty formula's 1789-Declaration lineage ("la Nation" →
"a nemzeté") is recorded in DECISIONS.

**Public-facing layer refreshed (2026-06-11):** README rewritten
(literary register, "a mi alkotmányunk" branding, MI/mi wordmark
concept); Hungarian GitHub Issue Forms added
(`.github/ISSUE_TEMPLATE/` — javaslat/eszrevetel/hiba, blank issues
off); STYLE-HU gained §8 (plain-language minimums from
kozerthetofogalmazas.hu — binding for all companion/site copy);
CONTRIBUTING field-name fix (`primary_sources`).

**The English draft and the Hungarian layer remain complete and
stable** (draft-v1…v4 / hu-v2; the consolidation was mechanical plus
the three logged pointer insertions). Verification state as of
2026-06-10 otherwise unchanged.

## Standing briefs

- **Transitional constitutional Act checklist (six items)** — DECISIONS
  2026-06-10 (single-community bridge; first NCJ composition;
  office-clock staggering; continuity-over-renewal record; fiscal-rule
  and states-of-exception cardinal Acts in force at entry).
- **Adversarial round 2 queue** — T-10 (Speaker dual-hat in 88(4) when
  acting as President); re-test after the hu-final pass if it changes
  text.
- **Known deliberate minorities** — indirect presidential election
  (48), constitutional electoral commission (76), eternity clause
  (97), cardinal closed list (43): logged in DECISIONS 2026-06-08
  under the period numbering; do not re-litigate without new evidence.
