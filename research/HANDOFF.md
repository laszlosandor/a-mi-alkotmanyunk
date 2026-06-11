# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Hungarian translation phase IN PROGRESS** (PLAN §6) on the
   `translation` branch. Done 2026-06-10: GLOSSARY Hungarian column settled
   (RUNNER step 1; one correction — választópolgár); **Parts I–III
   translated (Articles 1–32, waves 1–6)**, one commit per article;
   `check-cross-refs.py` layer 9 (translation mirror) added and clean;
   consistency log `research/reviews/translation-consistency-2026-06-10.md`
   is **binding for later waves** (15 carried-forward choices). **Next:
   Part IV (33–36), then V–XVII in drafting order; Preamble last.** Then:
   `assemble-constitution.py --hu`; bilingual review wave; civic-edition
   companion alongside.
2. **Final consolidation (once, immediately before adoption):** renumber 42a
   away; define "cardinal Act" before first use; re-run
   `scripts/check-cross-refs.py`, `scripts/assemble-constitution.py`,
   `scripts/generate-article-prompts.py`.
3. **Before going public:** run `scripts/strip-history.sh` (restricted data
   in early git history — destructive, force-pushes; read the script first).

(PR #20 `drafting` → `main` merged 2026-06-10; pin retired.)

## Status (2026-06-10)

**The English draft is complete and stable.** All 102 units (Preamble +
Articles 1–100 + 42a) drafted in Batches 1–6; consistency-checked per wave;
mechanically audited (`scripts/check-cross-refs.py` — clean); adversarially
reviewed by seven personas; revised through three decision rounds (33 batch
flags → 19 triage decisions → the CS-9 micro-round incl. separation of
powers entering the Article 96 core). Statuses run draft-v1…v4; every
choice is in DECISIONS; `constitution.md` is generated, never hand-edited.

**Hungarian translation (2026-06-10):** Parts I–III done (32/102 units,
`translation/01…32`, all `hu-v1`). Terminology authority: settled GLOSSARY +
the dated consistency log in `research/reviews/`. The checker's layer 9
guards the mirror (file-for-file, `translated_from` staleness, paragraph
markers). English text stayed frozen — no English-side defects found so far.

**Verification state:** mechanical cross-references clean at every layer;
the ~10 load-bearing pass-2 statistics re-derived by
`scripts/verify-pass2-claims.py` (see `research/reviews/`); adversarial
verification of the revision rounds in
`research/reviews/adversarial-verification-2026-06-10.md`.

## Standing briefs

- **Transitional constitutional Act checklist (six items)** — DECISIONS
  2026-06-10 (single-community bridge; first NCJ composition; office-clock
  staggering; continuity-over-renewal record; fiscal-rule and
  states-of-exception cardinal Acts in force at entry).
- **Adversarial round 2 queue** — T-10 (Speaker dual-hat in 87(4) when
  acting as President); re-test after translation-driven changes, if any.
- **Known deliberate minorities** — indirect presidential election (47),
  constitutional electoral commission (75), eternity clause (96), cardinal
  closed list (42a): logged in DECISIONS 2026-06-08; do not re-litigate
  without new evidence.
