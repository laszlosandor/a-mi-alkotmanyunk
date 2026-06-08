# Pass-2 research session — methodology template

This template defines the procedure every pass-2 session follows.
Per-topic session files (`session-pass2-NN-<slug>.txt`) reference this
template and supply only the topic-specific parameters.

---

## Required reading (in this exact order, before writing any prose)

1. `CLAUDE.md` — current project conventions.
2. `research/PLAN.md` §1, §3, §7, §10, §12 — local-data workflow,
   provision-durability bucket scheme, abuse-resistance watchlist,
   query patterns, and the pass-2 methodology.
3. `research/SKELETON.md` — locate every article tagged with this
   topic; read those articles' summary paragraphs and YAML metadata.
4. `research/DECISIONS.md` — design choices already made and binding.
5. `research/country-weights.md` — composite ranks 1–50; weighting
   scheme for "weighted prevalence" in §3 below.
6. `research/topics/hungarian-baseline.md` — what to keep, modify,
   discard from Hungarian constitutional history.
7. The first-pass file(s) for this topic (named in the session-specific
   prompt).
8. `data/characteristics/codebook_v5.pdf` — locate the variables that
   cover this topic. The codebook TOC is hierarchical (Basic Principles
   → State Definition → … → Citizen Rights → …) and the variable names
   in the CSV mirror it.
9. The first 20 lines of `data/characteristics/ccpcnc_v5.csv` to confirm
   column names match what the codebook indicates.

## Required tools

- Python 3 with `pandas`, `pypdf`. Standard library suffices.
- Read-only access to the two CCP CSV files and the two codebook PDFs.
- No internet calls. The Constitute API is *not* used in pass-2;
  verbatim text already lives in the first-pass topic file.

## Procedure

### Step 1 — Identify the relevant CCP variables

Open `data/characteristics/codebook_v5.pdf`. Locate the section(s) that
cover this topic. Record each relevant variable's:
- name (e.g. `nofcv`, `amndproc`, `cccourtex`)
- codebook page reference
- value range / coding scheme
- whether it is binary, categorical, or continuous

Document this in §1 of the output file.

### Step 2 — Build the in-force snapshot

```python
import pandas as pd
df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
latest = (df[df["c_inforce"] == 1]
            .sort_values("year")
            .drop_duplicates("cowcode", keep="last"))
```

Confirm `latest.shape` and `latest["country"].nunique()` are in the
expected range (~193 in-force constitutions).

### Step 3 — Compute raw and weighted prevalence

For each variable identified in Step 1:

```python
# Raw count and rate
print(latest[var].value_counts(dropna=False, normalize=True))

# Weighted by country-weights composite score
weights = parse_country_weights_table()   # 50-row table extracted from research/country-weights.md
m = latest.merge(weights, left_on="country", right_on="country", how="left")
weighted = (m.groupby(var)
              .apply(lambda g: (g["score"].fillna(0).sum() / m["score"].fillna(0).sum())))
```

Cross-tab the categorical variables against the EU/non-EU/candidate
split (the status column is derived from the country list in
`research/country-weights.md`).

Write §2 of the output file with two tables per variable:
- raw count, raw rate, EU rate, non-EU rate
- score-weighted rate

### Step 4 — Provision durability (chronology evidence)

```python
chr_df = pd.read_csv("data/chronology/ccpcce_v6.csv")
```

For each pattern in §2, identify constitutional systems where the
relevant variable's value *changed* across events. The chronology file
gives event years; the characteristics file gives the variable's value
at each year (one row per country-year). Join them.

Specifically:
- A **stable adoption** is a variable value that has not flipped across
  any event in any system that adopts it.
- A **fragile adoption** is one that has been adopted-then-repealed in
  at least one system.
- A **contentious flip-flop** is one that has been adopted-then-repealed
  in three or more systems (the threshold STYLE.md uses implicitly).

Document this in §3 of the output file. Name the specific systems for
each flip-flop pattern; the Hungarian drafter should be able to read
them and decide whether the reasons for repeal apply to Hungary.

### Step 5 — SKELETON design check

For each SKELETON article in scope (listed in the session-specific
prompt):

a. Identify the design choice the article's summary expresses (e.g.
   "constructive vote of no confidence", "indirect presidential
   election by the National Assembly", "narrow eternity clause").
b. Map it to a value-set of the CCP variable(s) from §1.
c. Look up that value-set's prevalence (§2) and durability (§3).
d. Verdict per article (one of):
   - **Mainstream** — present in ≥50% of weighted EU pool, stable.
   - **Defensible minority** — 20–50% of weighted EU pool, durable
     where adopted, justified by a topic-file argument or DECISIONS
     entry.
   - **Outlier** — <20% of weighted EU pool, OR adopted-then-repealed
     in three or more systems. Flag for human review.

Document this in §4 of the output file as a table:

```
| Article | Design choice | Weighted EU prevalence | Durability | Verdict |
```

### Step 6 — Candidate additions

Identify variables / patterns where:
- ≥66% of the weighted EU pool adopts the pattern, AND
- No SKELETON article covers it (or the relevant article omits it).

For each candidate:
- Describe the pattern in one sentence.
- Cite the prevalence cell.
- Apply the abuse-resistance test from `PLAN.md` §7 (and §4 of
  `topics/hungarian-baseline.md`).
- Recommend: *propose adding*, *propose not adding* (with reason), or
  *defer to human decision* (with the open question stated clearly).

Document in §5 of the output file.

### Step 7 — Write the output file

Output: `research/topics/<topic>-pass2.md` with the structure given in
`PLAN.md` §12a. Use the same tone and section conventions as the
first-pass topic files. Quote variable names verbatim from the
codebook; never paraphrase a coded category.

### Step 8 — HANDOFF update

Append to `research/HANDOFF.md` under a new entry dated today:

```
## YYYY-MM-DD — Pass-2 quantitative findings for <topic>
- Outliers flagged: <list of article numbers>
- Candidate additions: <list>
- Open questions for human decision: <list>
```

### Step 9 — Commit

```
git add research/topics/<topic>-pass2.md research/HANDOFF.md
git commit -m "research: pass-2 quantitative complement for <topic>"
```

## Discipline

- **No edits** to SKELETON, STYLE, DECISIONS, GLOSSARY, CROSS-REFS, or
  any article file. Surface items in the pass-2 output and HANDOFF.
- **No internet calls** during the pass-2 session. Local data + the
  first-pass topic file are sufficient.
- **Quote codebook variable names verbatim.** Never invent a variable
  name to describe a concept; if the codebook doesn't cover something,
  say so.
- **Cite cells, not impressions.** Every claim in §4 and §5 must point
  to a specific number in §2 or §3.
- **Use the codebook to interpret values.** Many variables encode "in
  the constitution" as 1 and "not in the constitution" as 0, but some
  use richer schemes (categorical values for "absolute", "qualified",
  "permissive" etc.). Read the codebook entry, do not assume the
  encoding.

## Hostile-witness rule

This pass exists to **test** SKELETON, not to **defend** it. Surface
every outlier and every contentious flip-flop, even if the topic file
or DECISIONS make the case for keeping it. The human reader will weigh
the surfacing against the prior reasoning; do not pre-empt that
weighing.
