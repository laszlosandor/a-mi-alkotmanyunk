# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Hungarian translation phase COMPLETE at hu-v2** (PLAN §6; merged to
   `main` via PR #21, 2026-06-11). All 102 units translated (waves 1–22),
   bilingual-reviewed pair by pair (5 exactness fixes —
   `research/reviews/bilingual-review-2026-06-11.md`), and the
   **civic-edition companion delivered** (`kozertheto-kiadas.md`, the
   persona-D commission). Owner terminology round applied: "the People" =
   "a nemzet" (supersedes "a Nép"); Article 4 says "national holidays" in
   both languages. Terminology authority: GLOSSARY + the two dated review
   files. Tooling: checker layer 9 (translation mirror),
   `assemble-constitution.py --hu` → `alkotmany.md`.
2. **Possible next for the translation layer:** hu-final pass with a native
   legal proofreader; re-run adversarial T-10 if translation-driven changes
   accumulate (none so far beyond the logged fixes).
3. **Final consolidation (once, immediately before adoption):** renumber 42a
   away; define "cardinal Act" before first use; re-run
   `scripts/check-cross-refs.py`, `scripts/assemble-constitution.py` (both
   modes), `scripts/generate-article-prompts.py`; sync `translation/` and
   `kozertheto-kiadas.md` to the renumbering.
4. **Before going public:** run `scripts/strip-history.sh` (restricted data
   in early git history — destructive, force-pushes; read the script first).

(PR #20 merged 2026-06-10, PR #21 merged 2026-06-11; pins retired.)

## Status (2026-06-10)

**The English draft is complete and stable.** All 102 units (Preamble +
Articles 1–100 + 42a) drafted in Batches 1–6; consistency-checked per wave;
mechanically audited (`scripts/check-cross-refs.py` — clean); adversarially
reviewed by seven personas; revised through three decision rounds (33 batch
flags → 19 triage decisions → the CS-9 micro-round incl. separation of
powers entering the Article 96 core). Statuses run draft-v1…v4; every
choice is in DECISIONS; `constitution.md` is generated, never hand-edited.

**Hungarian translation (2026-06-10/11):** complete at **hu-v2** — all 102
units in `translation/`, bilingual-reviewed pair by pair; master document
`alkotmany.md` and companion `kozertheto-kiadas.md` generated/delivered.
Terminology authority: GLOSSARY (incl. the 2026-06-11 owner round:
a nemzet; nemzeti ünnepek) + the consistency log (24 binding choices) +
the bilingual-review log (5 fixes). The checker's layer 9 guards the
mirror. The English text moved once, owner-instructed (Article 4 title →
"national holidays", draft-v2); otherwise frozen, no defects found.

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
