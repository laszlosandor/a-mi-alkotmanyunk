# Bilingual review wave — 2026-06-11 (RUNNER step 4; hu-v1 → hu-v2)

Question asked of every unit: **does every Hungarian paragraph carry exactly
the English normative content — no more, no less?** All 102 EN/HU pairs were
re-read side by side (frontmatter stripped, bodies aligned), focusing on
normative operators: actor, modality (may / shall / may not), quantifiers
(all / at least / only), deadlines, definite vs indefinite article where the
English chooses deliberately, and cross-reference numbers.

Run after the 2026-06-11 owner terminology round (a nemzet; Article 4
national holidays), which is reflected in the reviewed text.

## Findings — five fixes applied (each as `fix(translation-NN)`)

| Art. | English | Was | Now | Class |
|---|---|---|---|---|
| 3(4) | "has no force" | érvénytelen | hatálytalan | strength of legal consequence (invalid ≠ without force); aligns with 72(3) |
| 26(2) | "health-care **system**" | egészségügyi ellátást | egészségügyi ellátórendszert | object of the State duty |
| 29(2) | "**a** primary consideration" | az elsődleges szempont | elsődleges szempont | definite article overstated the CRC standard |
| 30(2) | "**a** primary consideration" | az elsődleges szempont | elsődleges szempont | same |
| 43(2) | "expenditure **is** scaled to each month" | időarányosan teljesíthetők | teljesítése havonta időarányos | permissive -hat for an indicative rule |

## Reviewed and deliberately kept (not drift)

- **95(4) "csak akkor tekinthető elfogadottnak"** for "is adopted only if":
  the -hat in "tekinthető" is deeming language, standard in Hungarian
  adoption/validity clauses; the condition gates adoption identically.
- **"kell + infinitive"** (21(3) ártatlannak kell tekinteni; 44(2)/24 "kell
  alkalmazni"; 80(1) "kell tartani"; 88(1) "kell lennie"; 95(2)-(3)):
  distinct from the banned "kell, hogy" construction; used only where the
  English is itself an impersonal mandate.
- **39(1) "bíróság vagy más hatóság"** for "any court or authority": the
  1989 immunity formula; "más" treats courts as authorities, no scope
  change.
- **13(3) "államvallást vagy hivatalos meggyőződést nem létesít"** for
  "does not establish any religion or belief": the establishment-clause
  sense requires the state/official qualifier in Hungarian.
- **2(1)/37(1) "a nemzeté" / "a nemzet"** per the owner round; 47(1)
  formula unchanged.
- **Verdicts**: Preamble clause-for-clause faithful; every enumerated list
  (8(2) grounds, 20(2), 24(3), 42(1), 42a(2), 49(1), 50(2), 67(1), 75,
  84(1), 85(1), 87(1), 96(2), 100(2)) item-complete; every number,
  threshold, and deadline verified (15 nap, 60 nap, 90 nap, hat hónap, egy
  év, négy/öt/hat/kilenc év, 1/5, 1/4, 1/3, 2/3, 3/5, 5/6, 199, 100 000,
  200 000); every cross-reference number matches layer-9-checked
  frontmatter.

## Status

All 102 units bumped `hu-v1` → `hu-v2`. `scripts/check-cross-refs.py`
clean (102 units, 102 translated, layers 1–9). `alkotmany.md` regenerated.
The translation remains a faithful mirror of the frozen English text; no
English-side defects surfaced in this wave.
