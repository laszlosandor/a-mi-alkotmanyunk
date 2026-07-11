# Hogyan járulj hozzá? — Lépésről lépésre, böngészőből

Ez az útmutató **nem feltételez semmilyen programozói tudást**. Mindent el lehet végezni egy böngészőből, regisztrált GitHub-fiókkal.

Ha bármi nem világos, nyiss egy [Issue-t](../../issues/new) és megpróbálunk segíteni.

---

## Tartalomjegyzék

1. [GitHub-fiók létrehozása](#1-github-fiók-létrehozása)
2. [A projekt forkolása](#2-a-projekt-forkolása)
3. [Meglévő fájl szerkesztése](#3-meglévő-fájl-szerkesztése)
4. [Új fájl létrehozása](#4-új-fájl-létrehozása)
5. [Pull request beküldése](#5-pull-request-beküldése)
6. [A visszajelzés kezelése](#6-a-visszajelzés-kezelése)
7. [Issue nyitása vita vagy hibajelzés céljából](#7-issue-nyitása)
8. [Tartalmi elvárások](#8-tartalmi-elvárások)

---

## 1. GitHub-fiók létrehozása

Ha még nincs GitHub-fiókod:

1. Nyisd meg: **github.com**
2. Kattints a **„Sign up"** gombra (jobb felső sarok)
3. Add meg az e-mail-címedet, válassz jelszót és felhasználónevet
4. Erősítsd meg az e-mail-címedet a kapott levélben
5. Az ingyenes („Free") csomag teljesen elegendő

> A GitHub egy ingyenes, széles körben használt platform, ahol sok nyílt projekt él. Regisztráció nélkül olvasni lehet, de szerkeszteni és javaslatot küldeni csak bejelentkezve lehet.

---

## 2. A projekt forkolása

A „fork" egy saját másolat a projektből, amelyen szabadon dolgozhatsz anélkül, hogy az eredeti dokumentumot megváltoztatnád.

1. Győződj meg róla, hogy be vagy jelentkezve a GitHubon
2. Nyisd meg a projekt főoldalát: **github.com/laszlosandor/a-mi-alkotmanyunk**
3. Keresd meg a **„Fork"** gombot — a jobb felső sarokban található, egy elágazó nyíl ikon mellett
4. Kattints rá. Megjelenik egy „Create a new fork" oldal
5. Hagyd az alapértelmezett beállításokat, és kattints a **„Create fork"** gombra
6. Néhány másodperc múlva a saját fiókodban megjelenik a másolat: `github.com/TE-FELHASZNALONEVED/a-mi-alkotmanyunk`

**Kész! Ez most a te saját másolatod.** Bátran szerkesztheted — az eredetit nem fogja érinteni.

---

## 3. Meglévő fájl szerkesztése

### Hol vannak a cikkelyek?

- **`articles/`** mappa: az alkotmánycikkelyek angolul
- **`translation/`** mappa: a magyar fordítások

A fájlnevek angolul, a cikkely számával kezdődnek: pl. `articles/32-environment.md` a 32. cikkely (környezetvédelem). A magyar fordítások ugyanezzel a fájlnévvel a `translation/` mappában készülnek.

> **A két nyelv együtt mozog.** A magyar és az angol változatnak mondatról
> mondatra egyeznie kell. Ha egy cikkely szövegén változtatsz, a legtöbbet
> azzal segítesz, ha ugyanazt a változtatást a másik mappában lévő párján is
> elvégzed. Ha ez nem megy, semmi gond: írd bele a javaslatba, hogy csak az
> egyik nyelven készült el, és a karbantartók átvezetik. Egy automatikus
> ellenőrzés (`needs-sync` címke) is jelzi, ha a két nyelv eltért egymástól.

### A szerkesztés lépései

1. A saját forkolásodban (`github.com/TE-FELHASZNALONEVED/a-mi-alkotmanyunk`) kattints a kívánt mappára (pl. `articles/`)
2. Kattints a szerkeszteni kívánt fájl nevére
3. A fájl megjelenik. Keresd a **ceruza ikont (✏️)** a jobb oldalon, a fájl tartalma felett — ez a „Edit this file" gomb
4. Kattintás után egy szövegszerkesztő nyílik meg
5. Végezd el a módosításokat
6. Ha kész, görgess a lap aljára

### Változtatás mentése (commit)

A szerkesztő alatt megjelenik a **„Commit changes"** panel:

- **Első sor (kötelező):** Rövid leírás a változtatásról, pl.:
  `"Alapjogok — 3. bekezdés pontosítása"`
- **Második mező (opcionális):** Részletesebb magyarázat, ha szükséges
- Hagyd bejelölve: **„Commit directly to the `main` branch"**
- Kattints: **„Commit changes"**

---

## 4. Új fájl létrehozása

Ha teljesen új cikkelyt szeretnél javasolni:

1. A saját forkolásodban navigálj a megfelelő mappába (pl. `articles/`)
2. Kattints az **„Add file"** gombra (jobb oldal, a ceruza közelében)
3. Válaszd: **„Create new file"**
4. A fájlnév mezőbe írd be a fájl nevét a mappa megadásával együtt, pl.:
   `articles/102-uj-cikkely-javaslat.md` (a tervezet preambuluma és 101 cikkelye már elkészült —
   új cikkely javaslata előtt nyiss Issue-t, hogy megbeszélhessük a helyét)
5. Az alatta lévő nagy mezőbe írd a tartalmat (Markdown formátumban)

### Minden cikkelyfájl így kezdődik (YAML-fejléc):

```markdown
---
article: 32
title: Environmental protection and sustainability
part: III — Social, Economic, and Cultural Rights
primary_sources:
  - country: DE
    article: 20a
    why: a környezetvédelem állami kötelezettségként
hungarian_baseline_used: full
references_articles: []
referenced_by_articles: []
status: draft-v1
---

## Article 32 — Environmental protection and sustainability

(1) ...
```

A meglévő fájlok formátuma a minta — másold egy hasonló cikkely fejlécét.

6. Mentsd el ugyanúgy, mint a szerkesztésnél (ld. fentebb)

---

## 5. Pull request beküldése

A pull request (PR) a hivatalos módja annak, hogy a saját módosításaidat beküld a fő projektbe.

1. Menj a saját forkolásod főoldalára: `github.com/TE-FELHASZNALONEVED/a-mi-alkotmanyunk`
2. A lap tetején megjelenik egy **sárga vagy zöld sáv**, ami azt mondja:
   `"This branch is X commit(s) ahead of sandorl:main"`
3. Mellette van a **„Contribute"** gomb — kattints rá
4. Kattints az **„Open pull request"** gombra
5. Megjelenik a „Comparing changes" oldal. Ellenőrizd, hogy a módosításaid látszanak-e a lap alján

### A PR leírása

- **Cím:** Legyen egyértelmű és rövid, pl. `"feat: Alkotmánybírósági függetlenség megerősítése"`
- **Leírás:** Válaszolj röviden ezekre a kérdésekre:
  - Mit változtattál?
  - Miért gondolod, hogy ez jobb?
  - Van-e konkrét külföldi alkotmány, amelyre hivatkozol?

6. Kattints: **„Create pull request"**

**Kész!** A beküldött javaslat most már látható mindenki számára. A szerkesztők és a közösség reagálni fognak.

---

## 6. A visszajelzés kezelése

Előfordulhat, hogy a szerkesztők visszajelzést küldenek a PR-odhoz — ezt a pull request oldalán, a „Conversation" fülön fogod látni.

### Ha módosítást kérnek:

1. Menj vissza a saját forkolásodhoz
2. Szerkeszd az érintett fájlt (ugyanúgy, mint korábban)
3. Mentsd el a változtatást (commit)
4. A PR **automatikusan frissül** — nem kell új PR-t nyitni

### Ha elfogadják (merge):

A változtatásod bekerül a fő tervezetbe. Gratulálunk, mostantól részese vagy az alkotmánytervezetnek!

### Ha visszautasítják:

A döntés mindig indoklással jár. Ha nem értesz egyet, kérheted a vita folytatását az Issue-ban vagy a PR kommentjei között.

---

## 7. Issue nyitása

Az Issue egy nyilvános vitaszál. Akkor nyiss Issue-t, ha:

- Kérdésed van egy cikkellyel kapcsolatban
- Hibát, ellentmondást fedeztél fel
- Ötleted van, de még nem vagy készen megírni
- Vitát szeretnél indítani egy alkotmányos kérdésről

### Hogyan nyiss Issue-t:

1. Nyisd meg: **github.com/laszlosandor/a-mi-alkotmanyunk/issues**
2. Kattints a zöld **„New issue"** gombra
3. Adj egy rövid, leíró címet
4. Írj egy részletesebb magyarázatot
5. Kattints: **„Submit new issue"**

---

## 8. Tartalmi elvárások

### Stílus

- Írj **egyszerű, közérthető magyar nyelven** — nem jogi zsargonban
- Kerüld a túlzottan elvont megfogalmazásokat
- Az angol változatban: világos, modern alkotmányjogi próza

### Hivatkozások

- Minden új vagy módosított cikkely esetén jelöld meg a forrást a fájl elején lévő `primary_sources` blokkban
- Ha egy külföldi alkotmányból veszel át gondolatot, add meg az ország nevét és az alkotmány évszámát

### Mit előnyben részesítünk

- Olyan rendelkezéseket, amelyeket stabil demokráciákban hosszú ideje alkalmaznak
- Olyan cikkelyeket, amelyek EU-tagság esetén is érvényesek
- Olyan megoldásokat, amelyek visszaélésre nehezebben adnak lehetőséget

### Mit kerüljünk

- Olyan rendelkezéseket, amelyeket más országokban bevezettek, majd visszavontak
- Erősen vitatott, megosztó politikai tartalmakat — az alkotmánynak hosszú időre kell szólnia
- Párt- vagy ideológiapropagandát

---

## Kérdésed van?

Nyiss egy [Issue-t](../../issues/new) a „kérdés" vagy „segítség" felirattal. Megpróbálunk válaszolni.

Köszönjük, hogy időt szántál erre! Minden hozzájárulás számít.
