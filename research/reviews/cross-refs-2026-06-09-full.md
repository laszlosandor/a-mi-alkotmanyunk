# Full cross-reference and coherence audit — 2026-06-09 (draft-complete scope)

Per `prompts/workflow/cross-reference-audit.txt`, run after assembly of
`constitution.md` and before the adversarial review. Scope: all 102 units
(Preamble + Articles 1–100 + 42a, eleven at draft-v2 after the flag-resolution
round), the assembled master document, and lower-law compatibility.

## 1. Method

- **Mechanical layers** — `scripts/check-cross-refs.py` (new, committed with
  this audit; reusable). Four checks across every article file: prose ↔
  `references_articles`; dangling targets; `referenced_by_articles` ↔ inbound
  sets regenerated from all outbound declarations (the CROSS-REFS.md authority
  rule); master-document completeness against `articles/`.
- **Judgment layers** — reciprocal-reference content resolution, implicit
  dependencies, unprovided cases, and lower-law compatibility, reviewed
  article by article against the scaffolding and current Hungarian law.

## 2. Reference resolution — CLEAN

`check-cross-refs.py`: **102 units, prose/frontmatter/inbound/master all
consistent. 0 mismatches, 0 dangling references.** Every "as provided in
Article X" was also read for content: each target says what the referring
article assumes (notably 42(3)(b)→65/67 referral jurisdiction via 67's
catch-all head; 95(3)→96(2) "enumerated" resolves to a lettered list;
35→9 non-refoulement; 88(2)→24(3) floor).

## 3. Reciprocal references and implicit dependencies

Verified pairs (both directions): 24(3)↔87/88 (floor binds declaration and
powers); 46(2)↔53(3)/56 (dissolution cases exist and are exhaustive);
42↔43/44 (budget and treaties carved out of ordinary process); 6↔33 (verbatim
deprivation sentence); 12↔84 (DPA limb present); 22↔74↔38 (franchise →
principles → system); 78↔79–82 (pointer matches four institution articles);
42a's eleven reservations ↔ the eleven articles' cardinal-Act referrals
(exact, none missing, none extra); 100(2)↔65/47/38 bridges.

Emergency dependency chain explicit at every link: 87 (declaration) → 88
(powers, 24-bound) → 89 (CC + courts) → 90 (termination + moratorium), with
46(3)/88(3) no-dissolution, 49(1)(h)/57(2) executive links, and 95(5)
amendment freeze. Constitutional Court appointment chain complete: 65
(composition) → 66 (election/nomination gate) → 100(2)(a) (first
staggering).

**Findings (surfaced, not fixed — each alters meaning or adds an edge):**

- **F1 (medium) — Article 88(1) vs Article 24(1) legal-basis chain.** 24(1)
  permits limitation "only by law"; 88(1) lets the Government "take the
  measures necessary". The chain that makes such measures lawful runs through
  the 42a(h) cardinal Act, but only implicitly. Worst-case reading: 88(1) is
  a free-standing measure power. Suggested fix: "…may, on the basis of the
  cardinal Act provided for in Article 87, take the measures necessary…"
  (adds an 88→87 edge). Queued for the adversarial review (personas A/B/E).
- **F2 (medium) — Article 87(4) confirmation majority unspecified.** "Unless
  the National Assembly confirms it within fifteen days" does not say by
  what majority; a bare-majority reading would bypass 87(2)'s two-thirds.
  Suggested fix: "…confirms it within fifteen days under paragraph (2)."
- **F3 (low) — Article 100(2)(a)** cites Article 65 for the staggered first
  appointments, though the term/rotation machinery lives in Article 66. Not
  wrong (65 is the Court), but 66 is the more precise target.

## 4. Unprovided cases

- **F4 (medium) — promulgation failure has no backstop in Article 42.** The
  President promulgates within fifteen days or (once) returns/refers — but
  if the President does none of the three, the law hangs. STYLE.md's own
  example sentence is the missing rule ("Where the President fails to sign a
  law within fifteen days…, the Speaker shall sign and promulgate it"), and
  GLOSSARY already lists the Speaker as appearing in Article 42 — evidence
  the backstop was planned and dropped. Suggested fix: add the Speaker
  sentence to 42(4). (GLOSSARY's "Appears in" column is left as is pending
  this decision.)
- **F5 (medium) — amendment promulgation/entry into force unspecified.**
  Article 95 covers initiative → adoption → referendum, but not who
  promulgates an adopted amendment or when it takes effect; Article 42(3)
  textually covers "laws". Suggested fix: one sentence in 95 (amendments are
  promulgated under Article 42(3)–(4), or by the President within fifteen
  days of adoption or of the referendum).
- Institutions: every body named in the text is established by it or by an
  Act it provides for (Curia 60; NCJ 62; NEC + Boundary Commission 75;
  National Bank 81; Audit Office 82; Commissioner 83; commissioners/
  regulators 84/85 permissive; transitional constitutional Act 100). No
  orphan institutions.
- Enforcement paths: every Part II right reaches a court (20), the
  individual complaint (68(1)), and the Commissioner (83); abstract review
  floor 68(2). No right is declared without a path.
- **F6 (low) — Article 53(3)** "This period may be refined by law" — odd
  register ("refined"); suggest "adjusted by law" at the next touch of the
  file. Style-level only.

## 5. Lower-law compatibility

Method: for each Part, the principal interacting statutes were identified
and each article classified — **compatible** (survives Art 98 untouched),
**intended supersession** (contrary by design; lapses or must be amended,
mostly via the Art 100(3) cardinal-Act conformity review), or **flag**.

Compatible (selection): Art 18(3) "fair compensation" — the Expropriation
Act's *full* compensation exceeds the floor and survives; Art 29 — the Civil
Code's marriage rules survive precisely because Art 29 defines nothing
either way (the design working as intended); Arts 10/20/21 — Be./Btk.
aligned; Art 22 — voting age 18 matches; Art 25 — schooling framework
compatible; Art 36 — peacetime conscription suspension compatible ("under
law"); Art 71(4) — Mötv's Budapest dual status matches; Art 5(3) — Sign
Language Act aligned; Art 4 — symbols/holidays Acts aligned.

Intended supersessions (each traceable to a logged decision): church
recognition tiering (Act CCVI/2011) vs Art 13 neutrality/no-tiering; Media
Council composition (Act CLXXXV/2010) vs Art 85(3) anti-capture rule;
electoral administration and boundary rules (Acts CCIII/2011, XXXVI/2013) vs
Art 75; NA inquiry rules vs Art 41(3) minority trigger; immunity rules vs
Art 39 five-sixths waiver; CC Act standing (¼ of members) vs Art 68(2)
one-fifth floor — a widening; OBH single-president administration (Act
CLXI/2011) vs Art 62 (the central intended restructuring; first NCJ
composition must be in the Art 100 transitional Act); referendum validity
quorum (Act CCXXXVIII/2013, 50%) vs Art 76(4) one-third rule; referendum
subject exclusions broader in current law than Art 76(3)'s closed list — the
narrower constitutional list governs (intended widening of direct
democracy); Prosecutor General election route vs Art 63; Audit-president
term vs Art 82 (incumbents bridged by Art 99).

**F7 (medium) — Article 72(3) and pre-existing single-community laws.** "A
law directed at a single named local community has no effect without the
consent of that community" + Art 98 (only non-contrary law survives) would,
on entry into force, suspend existing single-municipality statutes — the
abusive ones by design (the special-economic-zone pattern), but also benign
capital-specific legislation. Suggested fix: no constitutional change;
instead the Art 100 transitional constitutional Act should expressly bridge
pre-existing single-community laws (deemed-consent unless the community
objects within a fixed period). Add to the transitional Act's checklist.

## 6. Master document

`constitution.md` regenerated by `scripts/assemble-constitution.py`:
Preamble + 17 parts + 101 articles in order 1–42, 42a, 43–100; the checker's
layer 4 confirms heading-for-heading match with `articles/`. CROSS-REFS.md
tables remain those generated 2026-06-08 (no out-edge has drifted through
two draft rounds).

## 7. Verdict

**Mechanical: clean (0 findings).** **Judgment: 7 findings surfaced — 5
medium (F1, F2, F4, F5, F7), 2 low (F3, F6) — none fixed in this pass**
because each either changes meaning, adds a reference edge, or belongs in
the transitional Act. F1/F2 join the Part XIV adversarial queue; F4/F5 are
recommended one-sentence fixes for the post-adversarial revision round; F7
is a transitional-Act checklist item.
