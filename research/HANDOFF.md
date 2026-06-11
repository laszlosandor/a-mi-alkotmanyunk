# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Website build is the CURRENT phase.** `site/ARCHITECTURE.md`
   (revised 2026-06-11) and `site/DESIGN-SYSTEM.md` (new, the visual
   authority) are ready. Next concrete steps, in order
   (ARCHITECTURE §12): confirm the domain (`amialkotmanyunk.hu` is the
   working candidate; ten alternatives in the owner's private
   worksheet), create the Cloudflare Pages project, scaffold Astro 5
   under `site/`, build the Tekercs reader → article page + rail →
   landing. Re-run the modern-web-guidance searches at implementation
   time; consult DESIGN-SYSTEM before writing any CSS.
2. **hu-final pass with a native legal proofreader** — unblocked (the
   consolidation it waited for is done); the owner schedules it. After
   it: re-run adversarial T-10 if translation-driven changes
   accumulated.
3. **Qubit launch post** — a full Hungarian draft sits in the owner's
   private worksheet (numbers to refresh at publication). Publication
   order: site live → repo public → post.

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
