# HANDOFF

Authoritative record of where the project stands and what is next. Updated
at the end of every session. Dated history lives in
`research/HANDOFF-archive.md`; decisions live in `research/DECISIONS.md`.

---

## 📌 PINNED — next steps

1. **Hungarian translation hu-v1 COMPLETE** (PLAN §6) on the `translation`
   branch (2026-06-10/11): all **102 units translated** (waves 1–22, one
   commit per article; Preamble last per RUNNER). GLOSSARY Hungarian column
   settled first (one correction — választópolgár); `check-cross-refs.py`
   layer 9 (translation mirror) guards the corpus — clean at 102/102;
   `alkotmany.md` assembled via the new `assemble-constitution.py --hu`.
   The consistency log (24 binding rendering choices) is
   `research/reviews/translation-consistency-2026-06-10.md`. **Next: the
   bilingual review wave (RUNNER step 4) — does every Hungarian paragraph
   carry exactly the English normative content? → hu-v2.** Then the
   civic-edition companion (Hungarian-first). **Merge PR #21**
   (`translation` → `main`, opened 2026-06-11:
   github.com/laszlosandor/uj-magyar-alkotmany/pull/21).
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

**Hungarian translation (2026-06-10/11):** hu-v1 complete — all 102 units
in `translation/`, master document `alkotmany.md` generated, never
hand-edited. Terminology authority: settled GLOSSARY + the dated
consistency log in `research/reviews/` (24 binding choices). The checker's
layer 9 guards the mirror (file-for-file, `translated_from` staleness,
paragraph markers); it caught one phantom-marker line-wrap during the run.
English text stayed frozen — no English-side defects found (one cosmetic
note logged: Article 4 title "official holidays" vs body "national
holidays").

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
