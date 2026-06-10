# Consistency review — 2026-06-10 (triage round + CS-9 micro-round)

Consolidated consistency log covering the two revision waves that previously
had only inline checks (review finding 5.2): the 2026-06-10 adversarial-triage
round (23 articles) and the CS-9 micro-round (8 articles + GLOSSARY).

## Scope

- Triage round: Preamble, 34, 35, 38, 40, 41, 42, 53, 62, 63, 66, 71, 73, 75,
  76, 78, 81, 82, 83, 87, 88, 89, 95, 96, 100 (+ mirrors 42a, 61, 72, 80, 93).
- CS-9: 40, 44, 45, 47, 53, 90, 96 (+ mirror 93), GLOSSARY (8 rows), SKELETON
  (7 summaries + 2 edge sets, including the Article 47 threshold sentence that
  the flag round had left out of SKELETON — a sync gap closed here).

## Checks

**Terminology.** New GLOSSARY rows (registered voter, political group, general
election, national assets, promulgation, proclamation) match the exact usage in
the articles cited; the "justice" row corrected (67 → 69 — Article 67 never
uses the word). The standard formulas verified across every text touched:
"a majority of two-thirds of all the members" (now uniform — Article 47(3) was
the last variant), "a majority of three-fifths of all the members" (the five
escalation-valve sites read identically), "remains in office until the
successor takes office" (uniform across 62, 66, 82, 83, 99-adjacent).

**Style.** All new and amended sentences ≤30 words; no "must"; "shall" only
for genuine obligations (40(1) Speaker duty rendered indicative "convenes" —
the request triggers it). One register note: 53(3) now carries three short
sentences; acceptable under the one-idea-per-sentence rule.

**Substance.**
- T-1: the suspension clause in 53(3) resolves the 46(3)/88(3) collision; the
  caretaker rule in 53(4) covers the suspended period. No counter-interaction
  found (a no-confidence vote remains available during an emergency — 88(3)
  keeps the chamber sitting).
- T-2: 90(3) now matches the cluster-6 protection scope; checked against
  71(2)'s five-year term — the extension sentence covers local terms too
  ("an electoral term").
- T-6: 44(2)'s pointer removes the lex-specialis argument; 93(4) is the only
  majority rule for competence transfers.
- T-9: 96(2)(d) protects Article 3(2)'s separation clause; 95(3)'s referendum
  trigger now shields it; letter reletterings checked — no text cites 96(2)
  by letter.
- Triage-round items re-verified at wave scope: the five holdover/valve
  paragraphs are textually identical mutatis mutandis; 76(3)'s second
  sentence does not collide with 95's amendment referendum (different
  instruments); 42(4)–(5) renumbering broke no citation (mechanical check
  clean).

**Cross-references.** `check-cross-refs.py` clean after both waves (102
units; prose ↔ frontmatter ↔ derived inbound ↔ master). CROSS-REFS tables
updated for 44→93.

**Verdict: clean** (0 high; the flag-round SKELETON-47 sync gap found and
fixed; 1 GLOSSARY correction).
