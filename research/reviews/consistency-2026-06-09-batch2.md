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

## Wave 2d — President II + Government I (Arts 49–53)

**2 low (sentence-length), fixed; 0 high, 0 medium open.**

- Fixed (low): Art 51(2) removal grounds (35w → split); Art 53(1) formation
  (37w → split).
- Cross-references resolve: 49→{42,44,46,50,87}; 50 self-contained; 51→{65,67};
  52→{54,55}; 53→{54,56}. All match frontmatter and SKELETON.
- Style: no "must"; enumerations lettered; all sentences within the cap.
- Substance: 49 (powers, decree power omitted) ↔ 50 (countersignature, exemptions
  centralised) ↔ 51 (CC-tried removal, 2/3 initiative) cohere; 52 (Government =
  PM+Ministers) → 53 (formation, 60-day/3-attempt, caretaker clause) → 54/56.
  Reciprocal links 49↔42/46 and 53→54/56 consistent.

Items flagged / resolved for human decision:
- [Art 49] presidential **decree power omitted** (vindicated by pass-2) — confirm.
- [Art 50] Norway Art 31 personal-liability-for-unconstitutional-countersignature
  **not** added — accept omission or add?
- [Art 51] interim **suspension** by the Court during proceedings (DE Art 61(2))
  added — confirm.
- [Art 53] **caretaker-government clause accepted** from `candidate-additions.md`
  (row removed); confirm.

## Wave 2e — Government II (Arts 54–58)

**Clean: 0 high, 0 medium, 0 low.** No fixes required.

- Cross-references resolve: 54→{55}; 56→{46}; 57→{86,87}; 55 and 58 self-contained.
  All match frontmatter and SKELETON.
- Style: no "must"; all sentences within the 30-word cap; enumeration uniform.
- Substance: 54 (PM + *Richtlinienkompetenz*) → 55 (Ministers responsible to NA) →
  56 (constructive no-confidence + confidence-to-dissolution → 46) → 57 (Government
  powers, regulation subordinate to law → 86/87) → 58 (merit civil service). The
  executive chain (52–58) and its links to the legislature (45, 46) and President
  (49, 50) are internally consistent.

Items flagged for human decision (carried to HANDOFF):
- [Art 54] full *Richtlinienkompetenz* written in (DE Art 65, the named source) —
  confirm; and confirm direct PM appointment/dismissal of Ministers (per summary)
  rather than presidential appointment on PM proposal.
- [Art 55] **numeric cabinet cap not adopted** (Ireland 7–15, executive §15.2.1) —
  `candidate-additions.md` row retained; decide whether to add and at what number.
- [Art 56] proposal threshold (one-fifth) and the Art 68 confidence-to-dissolution
  companion added beyond the bare summary — confirm.
