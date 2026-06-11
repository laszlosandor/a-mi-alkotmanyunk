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

Mechanical state after wave 6: `scripts/check-cross-refs.py` clean — 102
units, 32 translated (Parts I–III complete), layers 1–9 (incl. the new
translation layer: mirror, staleness, schema, heading, paragraph markers)
all consistent.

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
   1989 67. §/2011 XVI anchor phrase). Nothing else.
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

## English-side flags (translation does NOT edit `articles/`)

- None so far. (Article 4's title says "official holidays" while the body
  declares "national holidays" — rendered "hivatalos ünnepek" /
  "nemzeti ünnepek" respectively; cosmetic, no normative content.)
