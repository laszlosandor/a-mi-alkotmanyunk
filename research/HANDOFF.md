# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Merge PR #20** (`drafting` → `main`, opened 2026-06-10:
   github.com/laszlosandor/uj-magyar-alkotmany/pull/20). The branch carries
   the complete draft, both review rounds, and the applied Fable 5
   repo-review change sets — **all twelve executed 2026-06-10** (CS-1 in
   prepare-only form; see `research/reviews/fable5-repo-review-2026-06-10.md`
   and DECISIONS).
2. **Hungarian translation phase** (PLAN §6): scaffolding exists —
   `research/STYLE-HU.md`, `prompts/translation/` briefs + RUNNER,
   `translation/` target directory. Civic-edition companion alongside.
3. **Final consolidation (once, immediately before adoption):** renumber 42a
   away; define "cardinal Act" before first use; re-run
   `scripts/check-cross-refs.py`, `scripts/assemble-constitution.py`,
   `scripts/generate-article-prompts.py`.
4. **Before going public:** run `scripts/strip-history.sh` (restricted data
   in early git history — destructive, force-pushes; read the script first).

## Status (2026-06-10)

**The English draft is complete and stable.** All 102 units (Preamble +
Articles 1–100 + 42a) drafted in Batches 1–6; consistency-checked per wave;
mechanically audited (`scripts/check-cross-refs.py` — clean); adversarially
reviewed by seven personas; revised through three decision rounds (33 batch
flags → 19 triage decisions → the CS-9 micro-round incl. separation of
powers entering the Article 96 core). Statuses run draft-v1…v4; every
choice is in DECISIONS; `constitution.md` is generated, never hand-edited.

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
