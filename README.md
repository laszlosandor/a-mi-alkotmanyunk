# Új Magyar Alkotmány — Közösségi alkotmánytervezet

> **Ez a dokumentum egy munka folyamatban.** Mindenki hozzájárulhat — nem kell jogász, politikus vagy programozó ahhoz, hogy a véleményed számítson.

---

## Miért létezik ez a projekt?

Magyarországnak szüksége van egy olyan alkotmányra, amelyet nem egy párt ír, nem egy éjszaka alatt, hanem amelyet a társadalom közösen gondol végig — nyugodtan, érvelve, egymásra figyelve.

Az alaptörvényeket hagyományosan szűk szakértői csoportok vagy kormányzati bizottságok készítik. De a 21. században van egy eszközünk, amellyel ez másképp is lehetséges: a nyílt, verziókezelt, bárki által szerkeszthető dokumentum.

Ez a projekt azt kísérli meg, amit eddig nem próbáltak Magyarországon: **egy alkotmánytervezetet, amelyet bárki javasolhat, vitázhat meg és finomíthat** — nyilvánosan, átláthatóan, visszakövethetően.

Nem ígérünk csodát. Nem ez lesz automatikusan Magyarország következő alkotmánya. De lehet egy komoly, gondos, sokszor átgondolt javaslat — és az is valami.

---

## Mit építünk?

Egy teljes alkotmánytervezetet, amely:

- **Egyszerű, érthető magyar nyelven** íródik — nem bürokratikus zsargonban
- **A stabil demokráciák bevált megoldásaira** támaszkodik (elsősorban EU-tagállamokéra)
- **EU-tagsággal kompatibilis** és nem mond ellent a hatályos magyar jognak
- **Visszaélés-resistens** — olyan cikkelyeket keresünk, amelyeket más országokban is hosszú ideje alkalmaznak anélkül, hogy eltörölték volna őket

A tervezet cikkelyenként épül fel, mindegyik fájl tartalmazza, hogy melyik ország alkotmányából merített ihletet és miért.

---

## Hogyan segíthetsz?

Nincs szükséged programozói tudásra. Minden a böngészőből elvégezhető.

**Lehetőségek:**
- 📝 Javasolj módosítást egy meglévő cikkelyen
- ➕ Írj teljesen új cikkelyt
- 🔍 Jelezz hibát, ellentmondást, hiányosságot
- 🌐 Fordíts, javíts a magyar fordításon
- 💬 Nyiss vitát egy Issue-ban (ld. „Issues" fül fent)

**Hogyan kell ezt csinálni?** Olvasd el a [CONTRIBUTING.md](CONTRIBUTING.md) fájlt — lépésről lépésre megmutatjuk, programozói tudás nélkül.

---

## Gyors útmutató a böngészős közreműködéshez

Az alábbiakban bemutatjuk, hogyan tudsz **bármilyen fájlt szerkeszteni és javaslatot beküldeni**, kizárólag a böngészőből.

### 1. lépés — GitHub-fiók létrehozása (ha még nincs)

Nyisd meg a [github.com](https://github.com) oldalt, kattints a **„Sign up"** gombra, és hozz létre egy ingyenes fiókot. Elegendő egy e-mail cím és egy jelszó.

### 2. lépés — A projekt „forkolása" (saját másolat készítése)

1. Térj vissza erre az oldalra (a projekt főoldalára).
2. Keresd meg a jobb felső sarokban a **„Fork"** gombot — olyan, mint egy elágazó nyíl.
3. Kattints rá. A GitHub létrehoz egy saját másolatot a te fiókodban. Ez a te „homokozód" — bátran szerkeszthetsz benne, az eredeti projektet nem befolyásolja.

> 💡 **Mi az a fork?** Képzeld el, hogy van egy közös füzetünk. Te kiveszed, lefénymásolod, és a saját másolatodat szerkeszted. Aztán visszahozod a javított verziót, mi megnézzük, és ha tetszik, beillesztjük az eredetibe.

### 3. lépés — A kívánt fájl megkeresése és szerkesztése

1. A saját forkolásodban (pl. `github.com/te-neved/uj-magyar-alkotmany`) keresd meg a szerkeszteni kívánt fájlt.
2. Az `articles/` mappában vannak az egyes cikkelyek, a `translation/` mappában a magyar fordítások.
3. Kattints a fájl nevére, majd a megjelenő oldalon keresd a **ceruza ikont** (✏️) a jobb oldalon — ez a „Edit this file" gomb.
4. Elvégzed a módosításokat a szövegszerkesztőben.

### 4. lépés — A változtatás mentése (commit)

1. A szerkesztő alatt görgess le a **„Commit changes"** részhez.
2. Az első sorban adj egy rövid leírást, pl.: `"Alapjogok cikkely 3. bekezdésének pontosítása"`
3. Kattints a **„Commit changes"** gombra.

### 5. lépés — Beküldés a fő projektbe (pull request)

1. Menj vissza a saját forkolásod főoldalára.
2. Megjelenik egy sárga sáv: **„Your branch is 1 commit ahead"** — és mellette egy **„Contribute"** vagy **„Open pull request"** gomb.
3. Kattints rá, majd a következő oldalon a **„Create pull request"** gombra.
4. Írj egy rövid magyarázatot: miért javasoljad ezt a változtatást?
5. Kattints újra a **„Create pull request"** gombra.

Kész! A javaslatod beérkezett. A közösség és a szerkesztők megtekintik, megvitatják, és ha megfelelő, beillesztik a tervezetbe.

---

## A projekt felépítése

```
articles/          — Alkotmánycikkelyek angolul (egy fájl = egy cikkely)
translation/       — Magyar fordítások (tükrözi az articles/ struktúráját)
research/          — Háttéranyagok, összehasonlító elemzések
constitution.md    — Az összefűzött teljes tervezet
SOURCES.md         — Hivatkozott alkotmányok és források
CONTRIBUTING.md    — Részletes közreműködési útmutató
```

---

## Licenc és források

Az összehasonlító alkotmányjogi kutatáshoz a [Constitute Project](https://constituteproject.org) adatbázisát használjuk (CC BY-NC 3.0 licenc). Az itt létrehozott szöveg nyílt és közösségi: az alkotmányszöveg, a fordítások és a kutatási anyagok **CC BY-SA 4.0**, a szkriptek **MIT** licenc alatt állnak — részletek a [LICENSE](LICENSE) fájlban. A felhasznált alkotmányok teljes listája a [SOURCES.md](SOURCES.md) fájlban található.

---

*Ez a projekt senki nevében, semmilyen párt vagy szervezet megbízásából nem működik. Egyetlen célja: gondolkodni együtt.*
