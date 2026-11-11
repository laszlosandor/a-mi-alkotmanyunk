# Hungarian translation style guide (STYLE-HU)

Governs every file in `translation/`. Companion to `research/STYLE.md` (which
governs the English originals) and to PLAN §6, whose rules this file makes
operational. Read this file, `research/GLOSSARY.md`, and the article's
DECISIONS entries before translating a word.

## 1. Reference texts and their order of authority

1. **`research/GLOSSARY.md`, Hungarian column** — the binding terminology.
   If a term's Hungarian rendering is wrong or missing, fix the GLOSSARY
   first (separate commit, logged in DECISIONS), then translate. Never
   introduce a competing rendering in a translation file.
2. **Magyarország Alaptörvénye (2011)** — main reference for legal
   vocabulary the contemporary reader expects
   (net.jogtar.hu/jogszabaly?docid=a1100425.atv).
3. **A Magyar Köztársaság Alkotmánya (1949/XX, 1989 text)** — preferred
   wherever the 2011 text politicised, narrowed, or loaded a formulation
   (alkotmanybirosag.hu/alkotmany-1989). PLAN §6b(3) decides ties: 1989 for
   preamble themes, family, heritage; 2011 for EU mechanics, modern rights
   vocabulary, data protection.

## 2. Register

Solemn but modern Hungarian; the model is the cleaner passages of the 1989
text and modern Hungarian scholarly constitutional prose. Avoid the
Horthy-era ceremonial register and the abbreviation-heavy register of recent
statutes. A thoughtful sixteen-year-old must be able to read every sentence.

## 3. Modal verbs and normative force (maps STYLE.md §Modal verbs)

| English | Hungarian rendering |
|---|---|
| bare indicative (declaration) | kijelentő mód ("A bíró független.") |
| shall (binding duty) | kijelentő mód where the actor is named ("az Országgyűlés megalkotja…"); "köteles" only where the duty itself is the point |
| may (permission/discretion) | -hat/-het ("feloszlathatja") |
| may not / no … may (prohibition) | "nem …hat/-het" or "tilos"; prefer the verbal form ("nem fosztható meg") |
| may be limited only… | "kizárólag … korlátozható" |

Never use "kell, hogy" constructions; never "szükséges". One idea per
sentence; the 30-word cap applies to the Hungarian too (Hungarian compounds
count as one word; do not chain clauses to stay under it).

## 4. Names, capitalization, numbers

- Named bodies per GLOSSARY, capitalised: az Országgyűlés, a Kormány, az
  Alkotmánybíróság, a Kúria, az Állami Számvevőszék, a Nemzeti Választási
  Bizottság, az Országos Bírói Tanács, a Magyar Nemzeti Bank.
- Offices are lower-case, as in the 1989 and 2011 texts and in Hungarian
  orthography: a köztársasági elnök, a miniszterelnök, az Országgyűlés
  elnöke, a legfőbb ügyész, az alapvető jogok biztosa; likewise az
  ügyészség and az állam (owner decision 2026-11-10; the earlier capitals
  read as translated English).
- "this Constitution" → "ez az Alkotmány" (nagy A); "the State" → "az
  állam"; "an objective of the State" → "államcél"; "the People" → "a
  nemzet" (lowercase; GLOSSARY convention, owner-settled 2026-06-11 — the
  capital-N "Nép" register was rejected for its state-socialist echo; the
  civic sense is fixed by the GLOSSARY definition; nép- statutory compounds
  like népszavazás and népakarat are unaffected).
- "cardinal Act" → "sarkalatos törvény"; "ordinary law" → "törvény";
  "transitional constitutional Act" → "átmeneti alkotmányerejű törvény".
- Spelled-out numbers follow the English original's practice (egyszázkilencvenkilenc
  → "százkilencvenkilenc képviselő"); dates as "március 15." etc.
- Article/paragraph citations: "a 24. cikk (3) bekezdése"; cross-references
  render as "a 46. cikk szerint" / "a 24. cikkben foglaltak szerint".

## 5. File format (mirrors `articles/`)

Same filename in `translation/` (e.g. `translation/32-environment.md`).
Frontmatter: copy the English file's frontmatter verbatim and append two
fields:

```yaml
translated_from: draft-v2        # the English status you translated
translation_status: hu-v1        # hu-v1 → hu-v2 → hu-final
```

Body: `## 32. cikk — A környezet védelme és a fenntarthatóság` heading, then
`(1)`, `(2)` paragraphs and `(a)`, `(b)` items mirroring the English
structure exactly — same paragraph count, same item count, no merged or
split sentences unless Hungarian grammar forces it (log any forced split in
the translation commit message).

The Preamble translates last, after the operative parts have settled the
vocabulary.

## 6. New vocabulary

For genuinely novel concepts (e.g. "Boundary Commission" →
"Választókerületi Bizottság" per GLOSSARY), the GLOSSARY rendering is
created first and used everywhere. Explanatory notes belong in a commentary
file, never in the constitutional text (PLAN §6b(5)).

## 7. Per-wave discipline

Translation proceeds in the drafting batches' part-order (Part I–II first to
settle core vocabulary; Preamble last). After each wave: a consistency pass
over terminology (every GLOSSARY term rendered identically everywhere),
logged in `research/reviews/translation-consistency-<date>.md`; update the
GLOSSARY "Hungarian" column status notes; commit per article
(`feat(translation-NN): translate <title>`).

## 8. Közérthetőségi minimumok (kozerthetofogalmazas.hu nyomán; 2026-06-11)

Kötelező a kísérő szövegekre: `kozertheto-kiadas.md`, README,
CONTRIBUTING, a website teljes szövege, Issue-sablonok. Az
alkotmányszövegre a §2–4 az úr; e lista ott annyiban él, amennyiben
nem ütközik a normatív pontossággal (az igeközpontúság ott is jót tesz).

**Mondat:**

- Minden mondatban van ige: a töredék („Tizenöt bíró, kilenc évre.”) nem
  rövid mondat, hanem hiányos. Egy mondat egy gondolat. 15–20 szó fölött bontsd; legfeljebb két
  tagmondat, a harmadikhoz erős indok kell.
- Cselekvő szerkezet. A „kerül"-körülírás tilos: „kifizetésre kerül" →
  „kifizetik"; a cselekvő megnevezése nem udvariatlanság, hanem
  felelősség.
- Állító mondat tagadó helyett; tiltásnál persze tilts.
- A feltétel a mondat elejére („Ha…, akkor…") — az olvasó tudja,
  rá vonatkozik-e.
- Alany és állítmány minél előbb; a fontos információ a mondat elején
  vagy végén, sosem középre temetve.
- Kötőszóval kezdeni szabad. Felszólító módot használni szabad.

**Szó:**

- Töltelék el: „Tájékoztatjuk arról, hogy…" → mondd a tényt.
- Erős ige a névszós szerkezet helyett: „előadást tart" → „előad";
  „vallomás tételének megtagadása" → „nem tesz vallomást".
- Fölös igekötő el: „kihangsúlyoz" → „hangsúlyoz".
- „számára" → részeshatározó rag („a közönség számára" → „a
  közönségnek"); „amennyiben" → „ha"; „tekintettel arra, hogy" →
  „mert".
- A közönség szavát használd („jogosítvány", nem „vezetői engedély");
  szakszó csak definiálva, először kiírva (mozaikszó is).
- Egy fogalom — egy szó; ne válts szinonimára változatosságból.
- Idegen szó helyett magyar, ha van bevett („alkalmazás", nem
  „applikáció"); a meghonosodott kivétel („fájl").
- A kétértelmű szót kerüld („szignifikáns": a laikus „nagyot" ért).
- „Választás" ebben a projektben csak szavazást jelent; a „choice" magyarul
  döntés vagy megoldás. Tükörfordított képet ne használj („zsebre teszi a
  törvényt", „ketyeg az óra", „elakadásoldó"): mondd ki, mi történik.
