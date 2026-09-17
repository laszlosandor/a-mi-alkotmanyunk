# Hogyan javasolj változtatást?

Válassz egy mondatot vagy problémát. Írd le, mit változtatnál, és miért.
Nem kell hozzá jogásznak vagy programozónak lenned. Magyarul és angolul
is írhatsz; nem várunk fordítást vagy kész jogi szöveget.

## A legegyszerűbb út: nyilvános javaslat

1. Nyisd meg a [magyar űrlapokat](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues/new/choose).
   A beküldéshez jelentkezz be egy GitHub-fiókkal.
2. Válassz szövegjavaslatot, általános észrevételt vagy hibajelentést.
3. Add meg a cikk számát vagy linkjét, és fogalmazd meg a problémát.
   Ha nincs konkrét új mondatod, attól még hasznos lehet az észrevételed.
4. Küldd be. A javaslat és a hozzászólások nyilvánosak lesznek.

Például: „A 67. cikkben nem értem, mikor jár le egy későn megválasztott
alkotmánybíró megbízatása. A választástól számít a kilenc év?”

Előbb érdemes megnézni a [meglévő vitákat](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues).
Ha már van ilyen téma, ott folytasd. Személyes adatot, más magánlevelét
vagy bizalmas ügyiratot ne tegyél a nyilvános felületre.
A GitHubon kívüli, már működő lehetőségeket a
[részvételi oldalon](https://amialkotmanyunk.hu/reszvetel/) találod.

## Mi történik a javaslattal?

Sándor László szerkeszti a karbantartott változatot; később meghatározott
feladatokat másoknak is átadhat. Megkülönböztetjük a hibajavítást, a
fordítás pontosítását és a tartalmi változtatást. Az érdemi döntéshez
indoklás tartozik; összetartozó észrevételeket együtt is kezelhetünk.
Nem ígérünk minden hozzászólásra azonnali vagy külön választ.

A [szerkesztési rend](SZERKESZTES.md) írja le a teljes folyamatot.
A politikai nézetkülönbség önmagában nem ok egy javaslat kizárására.
Az érvet vitasd, ne a hozzászóló személyét. Fenyegetést, személyeskedést,
kéretlen reklámot és személyes adatokkal való visszaélést eltávolíthatunk.

## Ha magát a szöveget szerkesztenéd

A magyar cikkek a `translation/`, az angolok az `articles/` mappában vannak,
azonos fájlnéven. A teljes `alkotmany.md` és `constitution.md` ezekből készül;
közvetlenül a cikkfájlt javítsd.

1. Nyisd meg a fájlt a [projektben](https://github.com/laszlosandor/a-mi-alkotmanyunk),
   és válaszd a szerkesztést (ceruza ikon).
2. Ha nincs írási jogosultságod, a GitHub saját másolatot, azaz forkot ajánl fel.
3. Írd át a szöveget, majd mentsd rövid leírással. A projektben angol
   commitcímeket használunk, például `fix: clarify appointment deadline`.
4. Nyiss pull requestet: ez a változtatásod beemelésére tett nyilvános kérés.
   Írd le a kívánt hatást és az indokát. A későbbi javításaid ugyanebben
   a kérésben folytathatók.

Az aktuális felülethez a GitHub [fájlszerkesztési útmutatója](https://docs.github.com/en/repositories/working-with-files/managing-files/editing-files)
és [hibajegy-útmutatója](https://docs.github.com/en/issues/tracking-your-work-with-issues/using-issues/creating-an-issue)
ad részletes segítséget.

**Elég egy nyelven dolgoznod.** Az elfogadott jelentést mindkét szövegben
érvényesítjük. A mondatok szerkezete eltérhet; a jogok, kötelezettségek,
kivételek és határidők jelentése nem. A `needs-sync` címke és az ellenőrzések
elmaradt egyeztetésre figyelmeztethetnek, de nem végeznek jogi lektorálást.

Új cikk vagy átszámozás előtt nyiss javaslatot. A jelenlegi szerkezet
preambulumból és 101 cikkből áll; az átszervezés sok hivatkozást érinthet.

## Források és technikai fejléc

Egy olvasói kérdéshez nem kötelező külföldi példa. Ha más szövegből
merítesz, jelöld meg a forrást és a pontos rendelkezést. Új megoldást is
lehet javasolni; ne tulajdonítsunk neki nem létező előzményt.

A cikkek elején a forrásokat és a kapcsolatokat YAML-fejléc rögzíti.
Ezt nem kell kitöltened egy egyszerű javaslathoz. A szerkesztők a meglévő
cikk fejlécéből indulnak ki; például:

```yaml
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
```

A magyar fájl ugyanennek a fejlécnek a másolatát kapja, két további mezővel:

```yaml
translated_from: draft-v1
translation_status: hu-v1
```

A kettőspontot és szóközt tartalmazó értékeket idézőjelek közé kell tenni.
A példában szereplő verziók nem írják felül a meglévő cikk verzióját.
A forrásadatokat, hivatkozásokat, generált dokumentumokat és az ellenőrzött
szövegváltozatok nyilvántartását a karbantartók egyeztetik.
