# Consistency pass — Batch 2 (2026-06-09)

Scope: the Batch 2 core-institution articles — National Assembly (37–46, incl.
42a), President (47–51), Government (52–58). Run per
`prompts/workflow/consistency-pass.txt`, wave by wave, scoped to the new articles.
The full-draft pass (text-level reference resolution, lower-law compatibility,
master document) re-runs once all articles exist.

Items flagged for human decision accumulate in HANDOFF; mechanical fixes are
applied and committed per wave.

---

## Wave 2a — National Assembly I (Arts 37–41)

**Clean: 0 high, 0 medium, 0 low.** No fixes required.

- Cross-references resolve: 37→{38,39}, 38→{74}; 39/40/41 self-contained. Every
  prose reference matches frontmatter `references_articles` and SKELETON
  `cross_refs_out`. No outbound edge shifted.
- Terminology: "the People", "National Assembly", "cardinal Act" used per GLOSSARY;
  no "Parliament", no "must", no lowercase "the people" in any body.
- Style: third person; "shall"/"may"/indicative per STYLE; all normative sentences
  within the 30-word cap (Art 39(1) sentence 1 sits at exactly 30); lettered/numbered
  enumeration uniform with Batch 1.
- Substance: 37 (composition + free mandate) → 38 (election/term + PR floor) → 39
  (immunity + 5/6 waiver) → 40 (sessions/quorum/rules) → 41 (committees/inquiry)
  cohere; no contradiction.

Items flagged for human decision (carried to HANDOFF):
- [Art 38] PR floor rendered "proportional, or mixed with a proportional element"
  — deliberate counter to the split post-communist trend (pass-2 Defensible-minority).
- [Art 39] non-impedance clause (DE Art 48(2)) added beyond the one-paragraph
  summary, grounded in the article's title + source rationale.
- [Art 40] explicit public-sittings clause (`PUBMEET` 84% EUw) **not** added —
  accept omission or add?
- [Art 41] German Art 44 minority-trigger (¼ of members compel an inquiry) **not**
  added — a strong opposition-oversight feature; accept omission or add?

## Wave 2b — National Assembly II (Arts 42, 42a, 43, 44)

**3 low (sentence-length), all fixed; 0 high, 0 medium open.**

- Fixed (low): three normative sentences over the 30-word cap — Art 42(1) initiator
  list (33w → reformatted as lettered items (a)–(d)); Art 43(2) rollover rule (33w →
  split); Art 44(2) ratification trigger (31w → split). All now within cap.
- Cross-references resolve fully: 42→{42a,43,44,49,65,77}; 42a→{38,41,68,75,80,84,
  85,87,88,89,90,93} (states-of-exception written out as "87, 88, 89, and 90" so each
  resolves); 43→{79}; 44→{91,92}. Every prose reference matches frontmatter and
  SKELETON `cross_refs_out`.
- Terminology/style: "cardinal Act", "the Government", "National Assembly" per
  GLOSSARY; no "must"; no lowercase "the people". Enumerations use the lettered form.
- Substance: 42 (process, no absolute veto, CC pre-review) couples to 42a (closed
  cardinal-Act list), 43 (budget → 79), 44 (treaties → 91, 92). Internally coherent;
  the cardinal-Act threshold (2/3 of all members) is consistent with the GLOSSARY
  definition and Art 66's CC-election 2/3.

Items flagged for human decision (carried to HANDOFF):
- [Art 42] pre-promulgation CC referral written in to honour the 42→65 cross-ref,
  though the one-paragraph summary names only the political return — confirm intended.
- [Art 42a] states-of-exception rendered "87, 88, 89, and 90" rather than the range
  "87 to 90"; substance identical.

## Wave 2c — Assembly III + President I (Arts 45–48)

**1 low (sentence-length), fixed; 0 high, 0 medium open.** One substantive item
exceeds the summary and is escalated (Art 47).

- Fixed (low): Art 48(2) acting-President sentence (41w → split).
- Cross-references resolve: 45→{56,57}; 46→{49,56}; 47→{48,49}; 48 self-contained.
- Style: "shall reply" replaces the summary's banned "must"; no other "must"; "the
  unity of the nation" (Art 47) is the one use of "nation", deliberate and flagged
  for civic translation.
- Substance coheres: 45 (oversight → 56/57), 46 (conditional dissolution; no
  dissolution during emergency or pending no-confidence), 47 (indirect election,
  guardian role, oath), 48 (one re-election, Speaker acts).

**ESCALATED — needs human decision:**
- [Art 47] **election majority written in (two-thirds, absolute-majority fallback
  from the third ballot) though the summary is silent.** Rationale: an
  indirectly-elected president by simple majority is a capture point (structure §4a);
  parallels the CC and "2/3 for key offices". Confirm the threshold, or choose the
  Greek Art 32 dissolution-on-deadlock alternative. This is the most consequential
  Batch-2 addition beyond a summary.

Carried for human decision:
- [Art 46] "no dissolution while a no-confidence vote is pending" (Spain Art 115)
  added as a safeguard — confirm.
