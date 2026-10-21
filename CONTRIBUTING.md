# Hogyan javasolj változtatást? — Lépésről lépésre

Ez az útmutató megmutatja, hogyan tudsz javaslatot, észrevételt vagy szövegjavítást
beküldeni az alkotmánytervezethez. **Nem kell hozzá sem jogásznak, sem
programozónak lenned.** Mindent elintézhetsz a böngésződből.

Magyarul és angolul is írhatsz. **Elég egyetlen nyelven dolgoznod:** nem várunk
tőled fordítást vagy kész jogi szaknyelvet. Ha csak egy kérdésed van, vagy
rámutatsz egy hibás ösztönzőre, már azzal is sokat segítesz.

---

## Melyik utat válaszd?

- **1. út: Nyilvános javaslat vagy észrevétel űrlapon (a legegyszerűbb).**
  Akkor válaszd, ha kérdésed van, hibát találtál, vagy leírnád, mit és miért
  változtatnál meg egy cikken.
- **2. út: A szöveg közvetlen szerkesztése (pull request).** Akkor válaszd, ha
  konkrét szövegmódosításod van, és szívesen átírod magát a fájlt a GitHub
  webes felületén.

*(A GitHubon kívüli, aktuálisan elérhető beküldési lehetőségeket mindig a
honlap [részvételi oldala](https://amialkotmanyunk.hu/reszvetel/) mutatja.)*

---

## Előkészület: ingyenes GitHub-fiók

A tervezet fájljai és nyilvános vitái a GitHubon élnek. Olvasni regisztráció
nélkül is lehet, de javaslat beküldéséhez be kell jelentkezned. Ha még nincs
fiókod, két perc alatt létrehozhatsz egyet:

1. Nyisd meg a **[github.com](https://github.com)** oldalt, és kattints a jobb
   felső sarokban a **„Sign up”** gombra.
2. Add meg az e-mail-címedet, válassz jelszót és felhasználónevet.
3. Erősítsd meg a regisztrációt a kapott e-mailben. Az ingyenes (*Free*) fiók
   mindenre elegendő.

---

## 1. út: Javaslat beküldése magyar űrlapon

1. Nyisd meg a **[magyar nyelvű javaslati űrlapokat](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues/new/choose)**.
2. Válaszd ki a három lehetőség közül azt, amelyik illik a felvetésedhez:
   - **Szövegjavaslat egy cikkhez** — ha egy konkrét mondaton vagy szabályon változtatnál;
   - **Általános észrevétel** — ha hiányolsz egy témát, vagy átfogóbb kérdést vetnél fel;
   - **Hibajelentés** — ha elírást, ellentmondást vagy magyar–angol eltérést találtál.
3. Add meg az érintett cikk számát (például `67. cikk`), és írd le a
   észrevételedet. Ha nincs kész új mondatod, elég, ha a problémát pontosan
   megfogalmazod.
   > *Példa:* „A 67. cikkben mi történik, ha egy alkotmánybíró helye megüresedik,
   > és hónapokig nem sikerül utódot választani? Az új bíró kilenc évre kap
   > megbízatást, vagy csak a megüresedett helyből hátralévő időre?”
4. Kattints a zöld **„Create”** / **„Submit new issue”** gombra.

**Mire figyelj?**
- Beküldés előtt érdemes átfutni a [meglévő felvetéseket](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues)
  és a [nyitott vitakérdéseket](VITAKERDESEK.md). Ha már van ilyen vitaszál,
  érdemes ott hozzászólni.
- A GitHub nyilvános felület: saját személyes adatot, magánlevelezést vagy
  másra vonatkozó bizalmas információt ne írj a bejegyzésbe.

---

## 2. út: A szöveg közvetlen szerkesztése (Pull Request)

A magyar cikkek a `translation/`, az angol cikkek az `articles/` mappában
találhatók, azonos fájlnéven (például `translation/32-environment.md` és
`articles/32-environment.md`). A teljes `alkotmany.md` és `constitution.md`
automatikusan ezekből áll össze, ezért **mindig az egyes cikkfájlt szerkeszd**,
ne az egybefűzött fődokumentumot.

### A szerkesztés lépései a böngészőben

1. Nyisd meg a módosítani kívánt cikket a
   [translation/](https://github.com/laszlosandor/a-mi-alkotmanyunk/tree/main/translation)
   (magyar) vagy az
   [articles/](https://github.com/laszlosandor/a-mi-alkotmanyunk/tree/main/articles)
   (angol) mappában.
2. Kattints a jobb felső sarokban lévő **ceruza ikonra (✏️ — „Edit this file”)**.
   A GitHub automatikusan felajánlja, hogy készít neked egy saját másolatot
   (*fork*), amelyben szabadon dolgozhatsz.
3. Írd át a szöveget a szerkesztőablakban.
4. Kattints a jobb felső **„Commit changes…”** gombra. A felugró ablakban adj
   rövid leírást a változtatásról (a projektben angol commitcímeket használunk,
   pl. `fix(article-32): clarify polluter-pays rule`, de ha magyarul írod, a
   szerkesztő átfésüli), majd válaszd a **„Propose changes”** gombot.
5. A megjelenő oldalon kattints a **„Create pull request”** gombra, és röviden
   írd le:
   - mit változtattál,
   - miért jobb így (milyen visszaélést zár ki, vagy miért világosabb),
   - ha külföldi vagy hazai példára támaszkodsz, melyikre.

### Egy nyelven vagy két nyelven?

A magyar és az angol szövegnek ugyanazokat a jogokat, kötelezettségeket,
határidőket és kivételeket kell kifejeznie. **Neked azonban elég egyetlen
nyelven beadnod a javaslatot.** Ha a javaslatot elfogadjuk, a másik nyelvi
változatot, a kereszthivatkozásokat és a közérthető kiadást a szerkesztő
egyezteti. (Egy automatikus ellenőrzés — a `needs-sync` címke — is figyelmeztet,
ha a két nyelv még nincs összehangolva.)

Új cikk beszúrása vagy átszámozás előtt mindenképpen nyiss előbb egy
[Issue-t](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues/new/choose),
mert a preambulumból és 101 cikkből álló szerkezetben egy átszámozás sok
kereszthivatkozást érint.

---

## Mi történik a beküldött javaslattal?

A karbantartott változatért **Sándor László** felel szerkesztőként. A beérkező
javaslatok nem kerülnek be automatikusan a szövegbe:

1. Megkülönböztetjük az elírások és fordítási pontatlanságok javítását az
   érdemi alkotmányos változtatásoktól.
2. Megvizsgáljuk, hogyan hat a javaslat más cikkekre, nem nyit-e új visszaélési
   lehetőséget, és összhangban áll-e az EU-joggal.
3. Az érdemi döntéshez — akár elfogadás, akár elutasítás, akár későbbre
   halasztás — **nyilvános indoklás** tartozik a vitaszálban, a jelentős
   választások pedig bekerülnek a [döntésnaplóba](research/DECISIONS.md).
   Az érdemi ellenvéleményeket is megőrizzük, hogy a későbbi olvasók is lássák,
   mi szólt egy másik megoldás mellett.

A részletes szabályokat a [szerkesztési rend](SZERKESZTES.md) tartalmazza.
Politikai világkép vagy eltérő intézményi vélemény miatt egyetlen érvet sem
zárunk ki — a vitában az érv számít, nem a tábor. Személyeskedést, fenyegetést,
reklámot vagy személyes adatokkal való visszaélést viszont eltávolítunk.

---

## Technikai tudnivaló: a cikkek fejléce (YAML)

Ha csak Issue-ban javasolsz változtatást, ezzel a résszel nem kell foglalkoznod.
Ha viszont közvetlenül szerkesztesz egy cikkfájlt, a fájl tetején egy `---`
jelek közötti adatblokkot (YAML-fejlécet) látsz:

```yaml
---
article: 32
title: Environmental protection and sustainability
part: III — Social, Economic, and Cultural Rights
primary_sources:
  - country: DE
    article: 20a
    why: "Environmental protection: a duty of the State"
hungarian_baseline_used: full
durability: "Scope and limits of the supporting evidence"
references_articles: []
referenced_by_articles: []
status: draft-v1
---
```

A magyar fájl (`translation/`) ugyanezt a fejlécet tartalmazza, kiegészítve a
`translated_from` és `translation_status` sorokkal. Ha a szövegtestet javítod,
a fejlécet nyugodtan hagyd változatlanul — a forrásjelöléseket, a
kereszthivatkozásokat és a verziószámokat a szerkesztő frissíti a beemeléskor.
(Ha mégis szerkeszted a fejlécet, ügyelj rá, hogy a kettőspontot és szóközt
tartalmazó szövegeket idézőjelbe tedd, különben a honlap építése hibát jelez.)

Köszönjük, hogy időt szánsz a szövegre — minden pontos kérdés és kritika
jobbá teszi a tervezetet!
