# Fable 5 full-repo review — 2026-06-10

*Requested after the drafting, audit, adversarial, and triage phases closed:
re-examine everything the project produced — plans, scripts, prompts,
scaffolding, and text — with the model that did not exist when the pipeline
was designed. Nothing in this file has been applied. Each change set (CS-n)
awaits approval; §9 says what to re-run vs patch.*

## 0. Verdict

The architecture held up. The scaffolding-first discipline (SKELETON → STYLE
→ GLOSSARY → DECISIONS → CROSS-REFS → HANDOFF), the closed cardinal list, the
two-pass research design, and the wave cadence are all better than what most
human drafting committees use, and the final text is internally consistent to
a degree the mechanical checker can prove. The defects are concentrated in
four places: (1) **repo hygiene that blocks going public** (restricted data
in git history, missing LICENSE, three stale public-facing docs); (2) **the
prompt/script pipeline**, which was built for unattended Opus `--print` runs
that never happened and contains real bugs nobody hit because the prompts
were never executed as written; (3) **scaffolding architecture debt**
(HANDOFF is a 1,500-line journal pretending to be a status file; edges are
maintained in three places by hand); (4) a short list of **substantive text
findings** my fresh read surfaced that earlier passes missed — none critical,
two of them genuine interaction bugs.

---

## 1. Blockers before the repo goes public / the PR ships

**1.1 Restricted data is in git history.** Commit `f9b7d5a` ("Add
country_SCI.csv and .DS_Store files") committed `research/weighing/
country_SCI.csv` — the Facebook SCI file PLAN §11 says must never be
redistributed. It is untracked *now*, but any clone/fork carries it. PLAN
§11's own `git filter-repo` recipe must run **before the repo is shared**,
and since the PR will eventually make `main` public-facing, before that.
Check the other weighing/nature files in history at the same time
(`git log --all --diff-filter=A -- research/weighing/ research/nature/`).

**1.2 `data/chronology/ccpcce_v6.csv` (704 KB) is tracked**, but CLAUDE.md
claims both CCP CSVs are gitignored "for consistency". Either untrack it (and
strip history, same pass as 1.1 — CC BY-NC caution) or amend CLAUDE.md. I
recommend untracking: the manifest + download instructions are enough.

**1.3 Two `.DS_Store` files are tracked** (`.DS_Store`,
`research/.DS_Store`) and show as perpetually modified. `git rm --cached`
both; the ignore rule already exists.

**1.4 No LICENSE file exists** — README.md links to one. The licence choice
itself is a human decision (the constitutional text wants something like
CC BY-SA 4.0 or CC0; code wants MIT/Apache); flagged, not chosen here.

**1.5 Stale public-facing docs.**
- **CLAUDE.md** still says "Drafting has not yet started" and "second-pass
  research in preparation" — two phases out of date; the protocol sections
  also describe per-article sessions that the actual practice (batched
  in-session waves) has superseded.
- **SOURCES.md** lists 8 consulted constitutions; the draft cites ~30 (the
  frontmatter `primary_sources` across `articles/` is the true list and can
  generate this file mechanically).
- **README.md / CONTRIBUTING.md** describe a `translation/` folder that does
  not exist, use the repo name `uj-magyar-alkotmany` (actual:
  `hungarian-constitution`), and CONTRIBUTING's example article filename is
  Hungarian (`15-kornyezetvedelmi-rendelkezesek.md`) although articles are
  English-named. The repo structure block in README is accurate only by
  luck.

→ **CS-1 (hygiene):** filter-repo run + untrack chronology CSV + `git rm
--cached` the .DS_Store files. **CS-2 (docs):** rewrite CLAUDE.md's status
and protocol sections; regenerate SOURCES.md from frontmatter (small script
or manual); fix README/CONTRIBUTING structure, repo-name, and example
references; add LICENSE once you choose one.

---

## 2. The prompt/script pipeline — built for a run-mode that never ran

The deepest structural observation: the per-article prompt + shell-runner +
worktree design assumed 103 unattended `--print` sessions. In practice every
batch was drafted *in one interactive session reading the scaffolding once*
— faster, cheaper, and with better cross-article consistency (the per-wave
consistency logs prove it). The pipeline files were never load-tested, and
they contain bugs that confirm it:

**2.1 `scripts/generate-article-prompts.py` defects:**
- (a) Required-reading lists `research/hungarian-baseline.md` — the file is
  at `research/topics/hungarian-baseline.md`. Every one of the 102 prompts
  points at a nonexistent path.
- (b) The topic-file list never includes the 16 `*-pass2.md` quantitative
  complements — a drafting session following the prompt literally would
  never see the second-pass evidence.
- (c) `format_ref_articles` filters `isinstance(r, int)` — string refs like
  `"42a"` are silently dropped from the reading list (bites Articles 42 and
  95 today).
- (d) The frontmatter template hardcodes `status: draft-v1`; for the 33
  articles now at v2/v3 a regenerated prompt instructs a future session to
  regress the status.
- (e) The Preamble's commit-message template renders as
  `feat(article-P (Preamble)): …` — malformed; practice used
  `feat(preamble)`.
- (f) The prompt template still "encourages freely spawning subagents" and
  carries Session-Name/Resume headers — both artifacts of the abandoned
  run-mode.

**2.2 Plan-mode deadlock in workflow prompts.** `adversarial-review.txt`,
`cross-reference-audit.txt`, and `consistency-pass.txt` all instruct "Begin
in Plan Mode… wait for approval", while RUNNER §3–4 pipes them through
`run-drafting-one.sh --print` — a non-interactive mode in which approval can
never arrive. Had anyone run the documented pipeline, it would have hung.

**2.3 `resume-after-interruption.txt`** points to `articles-prompts/` and
`workflow-prompts/` — directories that have never existed (actual:
`prompts/drafting/`, `prompts/workflow/`).

**2.4 RUNNER.md drift.** Mode A/B/C instructions describe worktree
parallelism never used (the merge-conflict pain on four shared appendix
files is understated — HANDOFF conflicts would have been brutal); `claude
model list` is not a real command; cost estimates are Opus-era; `logs/
drafting/` is empty because the in-session practice replaced the scripts.

→ **CS-3 (generator):** fix (a)–(e); replace the subagent section with a
short "read everything, draft inline" instruction; have the template read
the article's *current* status from `articles/` when the file exists.
**CS-4 (prompts):** delete the Plan-Mode-and-wait paragraphs from the three
workflow prompts (replace with "state your plan in the output file's
header"); fix the resume prompt's paths. **CS-5 (RUNNER):** rewrite around
the proven practice — interactive batch sessions as the primary mode, the
script/worktree path demoted to an appendix for true parallelism, honest
cost notes. *Decision needed:* keep the per-article prompt machinery at all?
My recommendation: **keep but demote** — the prompts remain useful as
self-contained briefs for targeted redrafts of single articles (draft-v3+
work), which is exactly the mode the project is entering.

---

## 3. Scaffolding architecture debt

**3.1 HANDOFF.md is two documents fighting in one file** (~1,500 lines): a
status pointer (the pin, the next actions) and a permanent project journal
(every batch's summary, sixteen pass-2 digests). Every session pays to read
all of it; CLAUDE.md says HANDOFF is "current state and next action".
→ **CS-6:** split — `HANDOFF.md` keeps the pin + current status + pointers
(~80 lines); everything dated moves to `research/HANDOFF-archive.md`
verbatim. Zero information loss, large per-session cost reduction.

**3.2 Edges are hand-maintained in three places** (SKELETON yaml ×2
directions, article frontmatter ×2 directions, CROSS-REFS tables) and only
`articles/` is machine-checked. The triage round proved the cost: 13 edge
updates needed five manual mirror edits each.
→ **CS-7:** extend `scripts/check-cross-refs.py` with two layers: SKELETON
`cross_refs_out/in` ↔ article frontmatter equality, and CROSS-REFS table
parsing ↔ derived edges; optionally a `--write` flag that *regenerates* the
CROSS-REFS tables and all `cross_refs_in`/`referenced_by` mirrors from the
two authoritative out-edge sources. Hand-maintenance of derived data ends.

**3.3 Frontmatter schema smells.** `hungarian_baseline_used` mixes types
(`True` bool / `"partial"` string / `False`); the GLOSSARY "Appears in"
column is hand-maintained and already drifts (spot-checks found it correct
only because we patched it twice). PLAN §4c moreover specifies a richer
`inspired_by` record (what was borrowed, what adapted and why, durability
bucket) and §5e a robustness-status field — **none of the 102 articles
records the durability bucket**, although the site plan (§9a) wants to
render it per article.
→ **CS-8:** (i) normalize `hungarian_baseline_used` to strings
`"full"/"partial"/"none"`; (ii) add an optional `durability:` line per
primary source (the buckets exist in the topic files — backfilling is a
patch, not a re-research); (iii) teach the checker to validate GLOSSARY
"Appears in". *(ii) is the one item the site build will actually miss.*

**3.4 DECISIONS.md is "append-only" by charter but was edited mid-file**
during the batch rounds (per-article entries inserted into dated sections).
The convention should match reality: dated sections are append-only once
*closed*; the current section is editable. One sentence in the header fixes
the charter. (CS-2 scope.)

---

## 4. Substantive text findings (fresh max-effort read of all 102 units)

None of these contradicts a logged decision; all escaped six consistency
waves and the audits. Two are interaction bugs, the rest polish.

- **T-1 (bug) — Art 53(3) × Art 46(3)/88(3).** If government formation fails
  *during a state of exception*, 53(3) commands dissolution while 46(3) and
  88(3) prohibit it. Unprovided collision. Fix: one clause in 53(3) — "The
  period, and the duty to dissolve, are suspended during a state of
  exception."
- **T-2 (bug) — Art 90(3) omits local elections.** The post-emergency
  moratorium covers "general election and referendum"; a government could
  hold (or force) *municipal* elections under emergency conditions — exactly
  what cluster 6 protected elsewhere. Fix: "No general election, local
  election, or referendum…".
- **T-3 — Art 47(3)** uses "two-thirds of the members" — the only departure
  from the standard "of all the members" formula; a members-present reading
  is colorable. Align it.
- **T-4 — Art 45(3)** labels Articles 56 *and 57* as "means of oversight";
  57 is the Government-powers article. Keep the edge, fix the description
  ("…the vote of no confidence under Article 56; the Government acts within
  Article 57").
- **T-5 — Art 40(1)** "shall be convened at the request of one-fifth" names
  no convener (President convenes per 49(1)(e); Speaker presides). Assign
  it: "the Speaker convenes it within fifteen days".
- **T-6 — Art 44 / Art 93(4).** A treaty transferring competences is
  ratified under 44(2) (no special majority stated) while 93(4) requires
  two-thirds. Lex specialis resolves it, but one pointer in 44(2) ("subject
  to Article 93") removes the argument. (Adds a 44→93 edge.)
- **T-7 — Art 97(1)** uses both "proclamation" and "promulgation" without
  defining either; a D-persona reader cannot tell them apart. Either define
  in GLOSSARY or collapse to one term + "official publication".
- **T-8 — GLOSSARY gaps:** "registered voters" (76, 77), "political groups"
  (41), "general election" (38, 46, 53, 90), "national assets" (82) are
  load-bearing but undefined.
- **T-9 (design question, PLAN divergence) — Article 96 vs PLAN §8 Phase 7.**
  PLAN's stated *minimum* unamendable core includes **separation of powers**
  and **EU membership**. EU was consciously excluded (triage, logged).
  Separation of powers was **never decided** — it entered the text later
  (Art 3(2)) and nobody asked whether 96(2) should name it. "Democratic and
  parliamentary character" arguably covers it; arguably not (a 2/3 majority
  merging powers into a parliamentary executive is textually a "parliamentary
  character" preserved). Needs an explicit human call + a PLAN annotation
  either way.
- **T-10 — Art 51 × 48(2) × 87(4) edge case:** with the President suspended,
  the Speaker both certifies non-convening and, as acting President,
  declares the temporary emergency — one office holds both keys. Note for
  the next adversarial cycle; a fix (Deputy Speaker certifies when the
  Speaker acts as President) is available if wanted.

→ **CS-9 (text micro-round):** T-1–T-7 as one wave (statuses bump; SKELETON
sync; prompts regen; checker; assembler; consistency log — the same
machinery as the triage round). T-8 as GLOSSARY additions. T-9 to you as a
decision question. T-10 recorded for adversarial round 2.

---

## 5. Methodology debt

**5.1 The quantitative layer was never independently verified.** Every
pass-2 prevalence/durability number was computed by earlier-model sessions;
the logs (`logs/pass2*`) hold the scripts, so the claims are *reproducible
in principle* but nobody re-ran them. The load-bearing ones (the ≥66% EUw
candidate bar, `VOTEMIN` 73%, `IMMUNITY` 100%, the Art 75 20%-EUw minority,
`CONTERM` 5.4%) shaped real text. → **CS-10:** a
`scripts/verify-pass2-claims.py` that re-derives the ~10 decision-critical
numbers from the local CSVs and prints PASS/FAIL against the values quoted
in DECISIONS/HANDOFF. Half a day of compute, closes the "lesser models did
the sums" exposure.

**5.2 The triage/revision rounds have no consistency log.** Batches 1–6 each
got a formal wave review; the 2026-06-09 flag round and 2026-06-10 triage
round were checked inline only. → fold into CS-9's wave log (one
consolidated `consistency-2026-06-10.md` over all v2/v3 articles).

**5.3 The adversarial loop was run once, pre-revision.** The 23 revised
articles answer the findings, but nobody verified the *fixes* (do the new
holdover clauses interact with Art 99? does 76(5)'s "may not be reversed"
bind a referendum-repealing referendum?). A focused **verification pass**
(one session, diff-driven, not seven personas) is the right size. → CS-11.

**5.4 PLAN.md is mostly excellent and should be lightly annotated, not
rewritten** — the §5e meta-science calibration and §3b durability buckets
are better methodology than the field standard. Needed annotations: Phase 7
core vs Art 96 outcome (T-9); §8's phase→SKELETON mapping is now historical;
§11 must gain the chronology CSV; the `inspired_by` spec should be
reconciled with the actual frontmatter schema (CS-8). (CS-2 scope.)

---

## 6. Missing-phase scaffolding (prepare now, use next)

- **Translation pipeline (the actual next phase) does not exist**: no
  `prompts/translation/`, no translation style guide (STYLE.md promises
  one), no generator, no `translation/` directory, GLOSSARY's Hungarian
  column is the only asset. → **CS-12:** `research/STYLE-HU.md` (from PLAN
  §6's rules 1–5), `scripts/generate-translation-prompts.py` (per-article,
  embedding the English text + GLOSSARY HU column + the 1989/2011 reference
  pointers), a `prompts/translation/RUNNER.md` reflecting the *proven*
  batch-session practice rather than the per-file script mode.
- **`site/ARCHITECTURE.md`** — PLAN §9 is effectively the draft; extracting
  it is an hour. Not urgent until translation lands.
- **Civic edition** — commissioned at triage; belongs in the translation
  phase plan.

---

## 7. What I would have planned differently (for the record)

1. **Batch-session drafting should have been the documented mode from day
   one.** The 103-prompt architecture optimized for parallelism the shared
   scaffolding files structurally cannot support (four append-targets shared
   by every session). The waves that actually happened — one context, whole
   batch, shared files updated once — are the right design; the docs should
   stop describing the other one.
2. **Derived data should never have been hand-maintained.** `cross_refs_in`,
   `referenced_by_articles`, CROSS-REFS tables, GLOSSARY "Appears in" — all
   derivable; all hand-synced for five weeks. CS-7 ends it.
3. **The eternity clause and the referendum should have been red-teamed at
   reconciliation, not after drafting.** The two structural holes the
   adversarial round found (42a expandable without referendum; the
   plebiscite engine) were visible at SKELETON level; a one-hour "attack the
   SKELETON" session between reconciliation-2 and Batch 1 would have caught
   them before 100 articles referenced the texts.
4. **Quantitative claims should have carried machine-checkable receipts**
   (a CSV of claim → variable → filter → value next to each pass-2 file)
   instead of prose numbers. CS-10 retrofits the critical subset.
5. **HANDOFF as journal was the wrong call from Batch 1**; archive splits
   should be automatic at each phase end.

---

## 8. Prepared change sets (pending approval — nothing applied)

| CS | Contents | Touches | Risk |
|---|---|---|---|
| CS-1 | History strip (SCI + check weighing/nature), untrack chronology CSV + .DS_Store | git history, .gitignore | **Destructive (force-push); do last, after PR strategy is set** |
| CS-2 | CLAUDE.md status/protocol rewrite; SOURCES.md regenerated; README/CONTRIBUTING fixes; PLAN annotations (T-9, §8 historical note, §11 chronology); DECISIONS charter sentence | docs only | low |
| CS-3 | Generator fixes (path, pass-2 files, 42a refs, status, preamble commit, subagent section) + regen prompts | scripts, prompts/drafting | low |
| CS-4 | Workflow-prompt plan-mode removal; resume-prompt paths | prompts/workflow | low |
| CS-5 | RUNNER.md rewrite around batch-session practice | docs | low |
| CS-6 | HANDOFF split (pin+status stays; journal → HANDOFF-archive.md) | scaffolding | low |
| CS-7 | check-cross-refs.py: SKELETON↔articles↔CROSS-REFS layers (+ optional --write regeneration) | scripts | low |
| CS-8 | Frontmatter normalization + per-source durability backfill + GLOSSARY appears-in check | 102 articles (mechanical), scripts | medium (wide diff, zero semantics) |
| CS-9 | Text micro-round T-1…T-8 (+T-9 decision, T-10 record) | ~8 articles, SKELETON, GLOSSARY | medium (normal wave machinery) |
| CS-10 | verify-pass2-claims.py for the ~10 load-bearing numbers | scripts | low |
| CS-11 | Adversarial verification pass over the 23 revised articles | review file | low |
| CS-12 | Translation scaffolding (STYLE-HU, generator, RUNNER) | new files | low |

**Suggested order:** CS-9 (text) → CS-2/3/4/5 (docs+pipeline, belong in the
PR) → CS-6/7/8 (scaffolding) → CS-10/11 (verification) → CS-12 (next phase)
→ CS-1 (history, immediately before going public).

## 9. Re-run vs patch

| Pipeline part | Verdict |
|---|---|
| First-pass research (16 topic files) | **Keep.** Qualitative, source-quoted, no defects found in the portions exercised. |
| Pass-2 quantitative layer | **Patch:** spot-verify the ~10 decision-critical numbers (CS-10). Full re-run unnecessary — outcomes were triaged by a human against the numbers, and only a FAIL would reopen one. |
| Reconciliations 1–2 | **Keep.** Decisions logged and since stress-tested by adversarial review. |
| Drafting prompts | **Patch + regen** (CS-3). No article re-draft needed: articles were drafted from the scaffolding directly, not from the buggy prompt text. |
| Drafted text (102 units) | **Patch:** the CS-9 micro-round. Nothing warrants re-drafting from scratch. |
| Audits/checker | **Patch:** extend (CS-7); the existing clean results stand. |
| Adversarial review | **Patch:** one verification pass (CS-11); a full 7-persona re-run only after translation-driven changes, if any. |
| Master document/assembler | **Keep** (works; optional TOC nicety). |
| Translation phase | **Build new** (CS-12) — nothing exists to re-run. |
