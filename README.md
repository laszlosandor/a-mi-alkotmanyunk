# A mi alkotmányunk

**Nyilvános, közösen javítható alkotmánytervezet.** A szöveget az
[amialkotmanyunk.hu](https://amialkotmanyunk.hu/) honlapon érdemes olvasni:
ott találod a [teljes szöveget](https://amialkotmanyunk.hu/alkotmany/), a
[közérthető kiadást](https://amialkotmanyunk.hu/kozerthetoen/), a
[vitakérdéseket](https://amialkotmanyunk.hu/vitakerdesek/) és azt is, hogyan
[szólhatsz hozzá](https://amialkotmanyunk.hu/reszvetel/).

Ez a projekt egy teljes magyar alkotmánytervezetet ad közre: egy preambulumot és
101 cikket, magyarul és angolul. Nincs mögötte alkotmányozói felhatalmazás, és
nem hatályos jog. Arra való, hogy a közös gondolkodás konkrét mondatokból
indulhasson ki: hol pontos a szöveg, mitől működne jobban, és hol hagyna
kiskaput a hatalommal való visszaélésre.

## Mire épül?

- **Vállalt alapelvekre.** A tervezet polgári közösségként tekint Magyarországra.
  Az összetartozás alapja a közös állampolgárság és az itt élők egyenlősége, nem
  a származás vagy a vallás. Parlamentáris demokráciából, erős alapjogi
  védelemből, egymást ellensúlyozó intézményekből és az európai uniós tagságból
  indul ki.
- **Bevált mintákra.** A [kutatási terv](research/PLAN.md) a demokratikus
  országok alkotmányait rangsorolta, az uniós tagállamokat előnyben részesítve.
  Az [összehasonlítás](research/reviews/public-alignment-2026-11-24.md) mind az ötven közzétett súlyt figyelembe veszi.
  A tervezet nem újat akar kitalálni, hanem megmondja, honnan vette a
  megoldásait. A módszerről és a korlátairól a honlap
  [módszertani oldala](https://amialkotmanyunk.hu/modszertan/) szól.
- **Mesterséges intelligenciára és nyilvános naplóra.** A kutatást, a
  szövegezést, a fordítást és a honlapot nyelvi modellekkel készítettük, végig
  emberi irányítással. Minden nem magától értetődő döntés indoka a
  [döntésnaplóban](research/DECISIONS.md) olvasható. A gépi ellenőrzés nem
  pótolja a független alkotmányjogi és anyanyelvi jogi lektorálást.

## Hogyan szólhatsz hozzá?

A legegyszerűbb út a honlap: minden cikk oldalán van egy gomb, amellyel
javaslatot küldhetsz, fiók nélkül is. Ha a nyilvános vitát választod, itt, a
GitHubon [három magyar űrlap](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues/new/choose)
vár. A szöveget közvetlenül is szerkesztheted: a magyar változat a
`translation/`, az angol az `articles/` mappában van, cikkenként egy fájlban.
Elég az egyik nyelven dolgoznod.

A [Claude Code-ban és a Codexben használható mintakérésekkel](prompts/olvasok/README.md)
összevetheted más országok alkotmányait, vagy kipróbálhatod a saját példádat a tervezeten.
Te döntöd el, melyik észrevételt küldöd be.

A tervezet felelős szerkesztője **Sándor László**. Egy javaslat beküldése még
nem módosítja a szöveget; minden érdemi döntéshez nyilvános indoklás tartozik.

## Mit találsz ebben a tárolóban?

| Fájl vagy mappa | Tartalom |
|---|---|
| `translation/` és `articles/` | A magyar és az angol szöveg cikkenként. Itt érdemes javítani. |
| [`alkotmany.md`](alkotmany.md) és [`constitution.md`](constitution.md) | A teljes magyar és angol szöveg egyben, a cikkekből összeállítva. |
| `tartalom/` | A honlap kísérő oldalai: közérthető kiadás, részvétel, vitakérdések, szerkesztés, módszertan, mintakérések. |
| `research/` | Kutatási terv, témadossziék, fogalomtár, stíluskalauz, döntésnapló, ellenőrzések. |
| [`SOURCES.md`](SOURCES.md) | A cikkeknél hivatkozott külföldi alkotmányok jegyzéke. |
| [`site/`](site/README.md) | A honlap forráskódja. |

A tervezet az új Alkotmány szövegére tesz javaslatot. Az elfogadás jogi útja és
az átmeneti törvények kidolgozása külön feladat.

## Szabadon felhasználható

A projekt saját szövegei szabadon másolhatók és továbbfejleszthetők, ha a
forrást megjelölöd, és a változatodat ugyanilyen feltételekkel adod tovább
([CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/deed.hu)). A
szkriptek és a honlap kódja szabadon felhasználható
([MIT](https://opensource.org/license/mit)). A külföldi alkotmányokból vett
idézetek és adatok nem kereskedelmi célra használhatók
([CC BY-NC 3.0](https://creativecommons.org/licenses/by-nc/3.0/deed.hu)). A
részletek a [LICENSE](LICENSE) fájlban vannak.

---

*Ez a projekt senki megbízásából nem készül, és egyetlen párt vagy szervezet
nevében sem beszél. Célja, hogy legyen min közösen gondolkodni.*
