# Translation consistency pass — 2026-06-10

Covers everything translated so far. Required by RUNNER step 3 /
STYLE-HU §7 after each wave; one dated file per session, extended per wave.

## Scope

| Wave | Articles | Part |
|---|---|---|
| 1 | 1–6 | I — Foundational Provisions |
| 2 | 7–12 | II — Fundamental Rights and Freedoms |
| 3 | 13–18 | II — Fundamental Rights and Freedoms |
| 4 | 19–24 | II — Fundamental Rights and Freedoms |
| 5 | 25–28 | III — Social, Economic, and Cultural Rights |
| 6 | 29–32 | III — Social, Economic, and Cultural Rights |
| 7 | 33–36 | IV — Duties and Citizenship |
| 8 | 37–41 | V — The National Assembly |
| 9 | 42, 42a, 43–46 | V — The National Assembly |
| 10 | 47–51 | VI — The President of the Republic |
| 11 | 52–58 | VII — The Government |
| 12 | 59–64 | VIII — The Judiciary |
| 13 | 65–69 | IX — The Constitutional Court |
| 14 | 70–73 | X — Local Self-Government |
| 15 | 74–77 | XI — Elections and Direct Democracy |
| 16 | 78–82 | XII — Public Finances |
| 17 | 83–85 | XIII — Independent Oversight Bodies |
| 18 | 86–90 | XIV — National Defence and Emergency Powers |
| 19 | 91–94 | XV — International Relations and EU Membership |
| 20 | 95–96 | XVI — Amendment of the Constitution |
| 21 | 97–100 | XVII — Final and Transitional Provisions |
| 22 | Preamble | (last, per RUNNER) |

Final mechanical state (2026-06-11): `scripts/check-cross-refs.py` clean —
**102 units, 102 translated**, layers 1–9 (incl. the translation layer:
mirror, staleness, schema, heading, paragraph markers) all consistent.
`alkotmany.md` assembled by `scripts/assemble-constitution.py --hu`.
Layer 9 caught one real defect during the run (a line-wrap in 42(5) that
created a phantom paragraph marker) — fixed before commit.

## Terminology checks run (grep over `translation/*.md`)

- **Limitation formula**: every cross-reference to the general limitations
  clause renders as "kizárólag a 24. cikk szerint korlátozható(k)"; subject
  variants ("E jog…", "Az e cikkben foglalt jogok…", named right) mirror the
  English subjects exactly. No competing wording.
- **Non-derogability formula**: "a 24. cikk szerint még különleges jogrend
  idején sem függeszthető fel és nem korlátozható" used identically in 7(3),
  9(4), 21(4); 13(5) uses the suspension-only limb, mirroring the English.
  "State of exception" is uniformly "különleges jogrend", time-adverbial form
  "különleges jogrend idején" (not "jogrendben") — fixed choice.
- **"by law / set out in law" family**: "törvényben meghatározott
  feltételek/eljárás/korlátok"; "törvény állapítja meg"; "törvény
  biztosítja"; "törvény alapján". No "jogszabályban" variant anywhere.
- **Rights formula**: "Mindenkinek joga van…" for "Every person has the
  right…"; citizens' rights use "Minden magyar állampolgár(nak)…".
- **Banned constructions** (STYLE-HU §3): zero "kell, hogy"; zero "ésszerű"
  (modern orthography "észszerű" throughout); "szükséges" appears exactly
  once — see deliberate choices below.
- **GLOSSARY terms**: az Állam, a Nép, az Alkotmány, az Alkotmánybíróság,
  az Alapvető Jogok Biztosa, különleges jogrend, népszavazás, hátrányos
  megkülönböztetés contexts all match the settled GLOSSARY column.

## Deliberate choices to carry forward (binding for later waves)

1. **"szükséges" is allowed where substantive, banned as a modal.** The
   STYLE-HU §3 ban targets "szükséges" as a device for *shall/must*. Two
   substantive uses stand: the 24(1) necessity test ("…amennyiben az e cél
   eléréséhez szükséges és azzal arányos" — the 1989 8. § register,
   "szükségességi-arányossági teszt") and attributive "necessary for"
   (30(1) "a jólétéhez szükséges gondoskodáshoz és védelemhez" — the
   1989 67. §/2011 XVI anchor phrase). Waves 7–21 added two more attributive
   uses of the same kind: 73(2) "az ellátásához szükséges forrásokat" and
   88(1) "a veszély elhárításához szükséges intézkedéseket" (where
   "szükséges…arányos" is the substantive emergency-proportionality pair).
   Nothing else.
2. **"this Constitution" inflection** per the settled GLOSSARY convention:
   "Ez az Alkotmány" in subject position (3(1)); plain "az Alkotmány"
   (capital A) in oblique cases (1(3), 3(3)–(5), 16(2), 24(1), 24(4)).
3. **Predicate-position lowercase "állam"** in 1(3) ("Magyarország egységes
   és oszthatatlan állam"): the capital marks the defined term *as actor*
   ("Az Állam…", 1(2), 5(2), 8(3), 13(3)); a predicate nominal describing
   Hungary is not the defined term in use. Same logic as lowercase
   "köztársaság" in 1(1).
4. **"correspondence" → "kapcsolattartás"** (11): the 2011 VI. cikk /
   modern-rights register (covers all communications), per PLAN §6b(3);
   not the narrower "levelezés/levéltitok".
5. **"search" → "átkutatás"** (11(2)): covers home, person, and effects;
   "házkutatás" would narrow to premises, and bare "kutatás" (the Be.
   umbrella term) reads as "research" to the lay reader.
6. **"integrity of person and mind" → "testi és szellemi sérthetetlenség"**
   (9, 24(3)(b)): EU Charter Art 3 official Hungarian; modern rights
   vocabulary per PLAN §6b(3).
7. **"guaranteed" → predicate "biztosított"** where English is agentless
   ("A tulajdonhoz való jog biztosított", 5(2), 14(2), 18(1), 18(4));
   active "törvény biztosítja" where law is the named guarantor (14(3)).
8. **"public authorities" → "közhatalmi szervek"** (14(5), 23); abstract
   singular "a közhatalom" for "public authority" as power (20(3)).
9. **"választó és választható"** (22(1)): the 1989 70. § pair for "to vote
   and to stand for election"; "választójogi korhatár" for voting age.
10. **Established anchors used verbatim where substance survives** (PLAN
    §6b(1)): "A törvény előtt mindenki egyenlő" (8(1) = 2011 XV);
    "Senki sem fosztható meg szabadságától másként, mint…" (10(2) = 1989
    55. §/2011 IV); "Mindenkinek joga van a rá vonatkozó személyes adatok
    védelméhez" (12(1) = Charter 8); "részrehajlás nélkül, tisztességesen
    és észszerű időn belül" (23(2) = 2011 XXIV); "lényeges tartalma nem
    korlátozható" (24(2) = 1989 8. §(2)); "békésen és fegyver nélkül"
    (15(1)); kisajátítás "közérdekből, törvény alapján, azonnali és
    méltányos kártalanítás mellett" (18(3), adapted from 1989/2011 13. §
    with the draft's own fair-compensation standard).
11. **Title smoothing without normative drift**: 6 "Citizenship — basic
    principles" → "Az állampolgárság alapelvei"; 24 → "Az alapvető jogok és
    korlátozásuk általános szabályai". Body headings are the Hungarian
    titles; frontmatter `title:` stays English (copy-verbatim rule).
12. **Lexical pairs kept apart**: "védelmezi" reserved for protecting
    citizens (6(2), 2011 G register); "védi" elsewhere (7(1), 5(2));
    "kinyilvánítani" both for manifesting religion (13) and expressing
    opinion (14(1)) — the 1989/2011 verb in both contexts.
13. **fair → "méltányos" mapping is fixed** (18(3) kártalanítás, 19(3)/27
    munkafeltételek); "just remuneration" → "igazságos díjazás" (27(2)) —
    *just* and *fair* stay distinguishable in Hungarian.
14. **"parenthood" renders by context**: the social-security contingency in
    28(2) is "gyermekvállalás"; the institution in Article 29's title is
    "szülőség". Not a competing-rendering defect — different referents;
    "parenthood" is not a GLOSSARY-defined term.
15. **International-instrument anchors** (waves 5–6): "a gyermek mindenek
    felett álló érdeke" (CRC Art 3 official Hungarian; 29(2), 30(2));
    "fogyatékossággal élő személyek" (CRPD register; 31); "kollektív
    tárgyalás és kollektív fellépés" (EU Charter Art 28; 27(4)); "Aki a
    környezetben kárt okoz, viseli a helyreállítás költségét" (adapted
    2011 XXI(2); 32(3)); "Mindenkinek joga van az egészséges környezethez"
    (1989 18. § = 2011 XXI(1); 32(2)).

## Deliberate choices, waves 7–22 (institutional parts; binding)

16. **"42/A. cikk"** is the Hungarian rendering of "Article 42a" — the
    statutory convention for inserted articles; the filename stays `42a-`.
17. **States of exception keep the established names** (87(1)): state of
    war → "hadiállapot", state of emergency → "szükségállapot", state of
    natural disaster → "veszélyhelyzet" (the 2011 triad, which the draft's
    three-tier structure matches; "veszélyhelyzet" is the lay-readable
    disaster tier).
18. **1989/2011 institutional anchors used verbatim**: "tetten érik"
    (39(2), flagrante delicto, 1989 20. §); "házszabály" (40, 45);
    "alakuló ülés" (46(1)); "az egyéni kegyelmezés jogát" (49(1)(f) =
    1989 30. § (1) k); "ellenjegyzés" (50); "konstruktív bizalmatlansági
    indítvány" (56 title; 1989 39/A. § mechanics); "zárszámadás" (79);
    "ítélőtábla" (60(1)); "vizsgálóbizottság" (41); "interpelláció" (45(2));
    "alkotmányjogi panasz" (68); "különvélemény"/"párhuzamos indokolás"
    (69(3), AB-statute terms); "soron kívül" (42(4), 89(4): priority
    matter); "hatályát veszti" (69(2), 90(4), 97(2), 100(3): ceases to
    have effect); "teherbíró képesség szerint" (36(2), 78(2) = 2011 XXX);
    "népi kezdeményezés" (77 title, the 1989 term).
19. **47(1) "the unity of the nation" → "a nemzet egységét"** — the
    unbroken 1989/2011 head-of-state formula. *(2026-06-11 owner round:
    "the People" itself now renders "a nemzet" everywhere — see the
    Corrections section — so this formula is the rule, not an exception.)*
20. **"megbízatás" carries mandate/term-of-office uniformly** (members 37,
    39; President 48; Prosecutor General 63(4); justices 66; Commissioner
    83(2)); "tisztség" is the *office* itself (vacancy: 48(2), 53(1)).
21. **Coined institutions stay GLOSSARY-coined**: Választókerületi
    Bizottság (75(2)); átmeneti alkotmányerejű törvény (100); kihirdetési
    nyilatkozat (97(1)).
22. **Body-text headings translate the office, not the person**: "Az
    Országgyűlés Elnöke" only as the defined office (40(1), 42(5), 48(2),
    87(4)); the presiding-officer sense never paraphrased.
23. **Numbers written out as in the English**: százkilencvenkilenc (37(2)),
    kétszázezer/százezer választópolgár (76, 77), öthatod (39(3)),
    háromötöd (62(2), 66(6), 82(5), 83(5)), kilenc év (63(4), 82(3)).
24. **Preamble**: civic enacting subject "Mi, Magyarország polgárai";
    closing performative "elfogadjuk ezt az Alkotmányt"; participial
    clause chain mirrors the English semicolon structure one-for-one.

## Corrections (2026-06-11 owner round — binding, supersede the above)

- **"the People" = "a nemzet"**, not "a Nép" (DECISIONS 2026-06-11: the
  capital-N "Nép" carries a state-socialist echo; civic sense secured by
  the GLOSSARY definition and the Preamble). Applied in 2(1)-(2) and
  37(1); the "GLOSSARY terms" line and the waves-1–4 settled-decisions
  bullet above read accordingly.
- **Article 4 title fixed in the English too** ("official holidays" →
  "national holidays", the flagged cosmetic mismatch; owner-instructed
  frozen-text exception). Hungarian title: "a nemzeti ünnepek" —
  "nemzeti ünnep" (the three commemorative holidays) stays distinct from
  "munkaszüneti nap" (ordinary bank holiday), which remains in ordinary
  law under 4(5).

## English-side flags (translation does NOT edit `articles/`)

- The Article 4 title mismatch ("official holidays" vs the body's
  "national holidays") was flagged here on 2026-06-10 and resolved by the
  owner round above. No other English-side defects found.
