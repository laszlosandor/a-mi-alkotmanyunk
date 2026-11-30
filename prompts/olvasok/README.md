# Nézz utána egy alkotmányos kérdésnek

Mi változna, ha nálunk is érvényes lenne egy másik ország szabálya? Az alábbi két kérés bármelyikét bemásolhatod a Claude Code-ba vagy a Codexbe. Az elsővel körülnézhetsz, a másodikkal kipróbálhatsz egy konkrét változtatást. Az eredményt a beszélgetésben kapod meg. Te döntöd el, küldesz-e belőle javaslatot.

Nyisd meg a projekt mappáját az eszközödben. Ha még nincs saját példányod, kérd meg az eszközt, hogy töltse le a [nyilvános tárolót](https://github.com/laszlosandor/a-mi-alkotmanyunk). Terminálból így kezdheted:

```sh
git clone https://github.com/laszlosandor/a-mi-alkotmanyunk.git
cd a-mi-alkotmanyunk
```

## 1. Keress egy ötletet más országokban

> Olvasd el a projekt AGENTS.md fájlját és a prompts/olvasok/README.md forrásútmutatóját. A kérdésem: **Mikor korlátozhatja az állam, hogy új versenytárs lépjen egy piacra?** Keresd meg, mit mond erről a tervezet magyar és angol szövege. Nézd meg a témához tartozó kutatási dossziékat és döntéseket is. Hozz két eltérő vagy egymást kiegészítő külföldi alkotmányos szabályt. Keress a cikk mellett már felsorolt forrásokon túl, az Unión kívüli országokban is. Mutasd meg az eredeti rendelkezéseket, és mondd el magyarul, mi történne ugyanabban a helyzetben az egyes szabályok szerint. Mi hiányzik a megítélésükhöz? A választ itt mutasd meg, a tervezetet hagyd a helyén.

A kiemelt kérdést cseréld ki a sajátodra. Kiindulhatsz egy olvasmányélményből, egy hétköznapi esetből vagy a [vitakérdésekből](https://amialkotmanyunk.hu/vitakerdesek/).

## 2. Próbálj ki egy változtatást

> Kövesd az AGENTS.md és a prompts/olvasok/README.md forrásútmutatóját. Ezt szeretném kipróbálni: **a meglévő vállalkozások kérésére a település korlátozná az új üzletek számát**. Olvasd el az érintett magyar és angol cikket, a kapcsolódó szabályokat és a korábbi szerkesztői döntéseket. Mutasd meg a mondatot, amelyen az eset eldőlhet. Elég-e a mostani szöveg? Ha változtatnál rajta, mi a legkisebb javítás? Próbáld ki a javasolt szabályt azon az eseten is, amikor a korlátozásnak jó oka van.
>
> Keress egy külföldi alkotmányos rendelkezést, amely hasonló jogot ad vagy hasonló korlátot szab. Add meg az országot, a cikket és a forrás linkjét. Mi a közös a két szabályban? Hol vezethetnek más eredményre? Ha nem találsz közeli példát, írd le, hol kerested. Mi szól amellett, hogy erről Magyarországon az alkotmány rendelkezzen? Mit bízhatnánk a törvényhozásra? Foglald rövid magyar javaslatba az esetet, a szöveget és az indokot. Add meg a tervezet érintett cikkének linkjét is. Én döntök a beküldésről.

## Forrásútmutató az eszköznek

1. **Keresd meg a kiinduló szöveget.** A magyar cikkek a `translation/`, az angol párjuk az `articles/` mappában vannak. A cikk számát és a bekezdést is add meg. Olvasd el a vonatkozó forrásjegyzéket, a témához tartozó anyagokat a `research/topics/` mappában és az előzményeket a `research/DECISIONS.md` fájlban. A `research/country-weights.md` a kutatás sorrendjét indokolja. A közzétett rangsor ötven országot tartalmaz. Keress azon kívül is, ha például a szingapúri szabály válaszol pontosabban a kérdésre.
2. **Nézd meg, mi van már a gépen.** A `data/constitute/` mappa XML-fájljai országokat, szövegváltozatokat, témákat és történeti eseményeket írnak le. A külföldi alkotmányok szövegét a `data/constitute_cache/` mappában keresd. Egy friss klónban ezek a mappák hiányoznak. Ha van internet, az alábbi két paranccsal töltheted le a katalógust és a kutatáshoz kiválasztott országok angol szövegeit. Ha a letöltés nem sikerül, dolgozz a tárolóban mellékelt cikkekből és dossziékból. Jelezd, melyik forrást nem tudtad közvetlenül ellenőrizni.

   ```sh
   python3 scripts/constitute_client.py sync-xml
   python3 scripts/peer_corpus.py sync
   ```

3. **Olvasd el a rendelkezést a szövegkörnyezetében.** Letöltés után az alábbi példa internet nélkül is végigvihető. A dán alkotmány 74. §-a az iparűzéshez való szabad és egyenlő hozzáférést védi. A szlovén 74. cikk a vállalkozás szabadsága mellett a tisztességtelen versenyt is tárgyalja. Mi következik ebből az új üzlet példájában? A `peers` megadja a felhasznált kiadások azonosítóját. Ha egy téma szerinti keresés üres, próbáld a szöveg más kifejezéseit vagy az adott cikk számát is.

   ```sh
   python3 scripts/peer_corpus.py peers
   python3 scripts/constitute_client.py topics --query competitive
   python3 scripts/peer_corpus.py topic freecomp --pool DK,SI
   python3 scripts/peer_corpus.py search 'free and equal access' --pool DK
   python3 scripts/peer_corpus.py read 19 --no-body
   ```

   Ebben a példában a témacímke a szlovén szabályhoz vezet, a dán mondatot a szöveges keresés találja meg. Az olvasó észrevétele például így kezdődhet: „A [19. cikk (1) és (3) bekezdése](https://amialkotmanyunk.hu/alkotmany/19-a-foglalkozas-es-a-vallalkozas-szabadsaga/) a piacra lépést és a tisztességes versenyt védi. A meglévő üzletek bevételének megóvása önmagában kevés ahhoz, hogy a település megtiltsa új boltok nyitását. Mi változna, ha tűzveszélyre hivatkozna, de azt egy egyszerű ellenőrzéssel is ki lehetne zárni?” A két értelmezést ellenőrizheted a [dán parlament](https://www.thedanishparliament.dk/-/media/sites/ft/pdf/publikationer/the-constitutional-act-of-denmark.pdf) és a [szlovén alkotmánybíróság](https://www.us-rs.si/en/legal-basis/constitution) szövegében.

   Ha csak néhány ország érdekel, a teljes szöveggyűjtemény letöltését kiválthatja a Constitute nyilvános szövegkeresője. A `python3 scripts/constitute_client.py resolve-peers` kiírja mind az ötven rangsorolt ország szövegváltozatának azonosítóját. A `peer_corpus.py peers` ezenfelül Magyarországot és Szingapúrt is megmutatja. Az alábbi parancs a szlovén alkotmány megjelölt szakaszait kéri le. Más országhoz a listából válassz azonosítót. Az első lekéréshez internet kell.

   ```sh
   python3 scripts/constitute_client.py sectionstopicsearch --key freecomp --cons-id Slovenia_2021
   ```

4. **A kérdéshez válassz adatot.** Ha az a kérdés, hány alkotmány tartalmaz egy megoldást, először a Comparative Constitutions Project *Characteristics v5* adatállományát és kódkönyvét keresd. A `data/characteristics/ccpcnc_v5.csv` külön szerezhető be a [CCP adatoldaláról](https://comparativeconstitutionsproject.org/download-data/). Ha megvan a CSV, a `python3 scripts/peer_alignment.py --lists` a tervezet és mind az ötven rangsorolt ország 2023-as válaszait összesíti. A `--pool eu` kapcsolóval a 26 uniós országot külön is megnézheted. Egy szűkebb kérdéshez olvasd el a kódkönyv megfelelő tételét. Add meg az évszámot, az országkört, a kérdés kódját, a nevezőt és a hiányzó válaszokat. Ha a fájl hiányzik, a közzétett [összehasonlítás](../../research/reviews/weighted-alignment-2026-11-22.md) eredményét annak saját korlátaival idézheted. A Constitute keresési találataiból ne számolj gyakoriságot. A szabály hatásához külön kutatási bizonyíték kell.
5. **Tedd visszakereshetővé a választ.** Minden példánál add meg az országot, a cikket, a szövegváltozat évét és a forráshivatkozást. Jelöld, mit olvastál a helyi példányban, mit ellenőriztél az interneten, és mi a saját következtetésed. Ha azóta változhatott a jog, keress frissebb hivatalos szöveget. A Constitute és a CCP adatait a forrás és a [CC BY-NC 3.0 licenc](https://creativecommons.org/licenses/by-nc/3.0/) feltüntetésével használd. A teljes letöltött adatállományok maradjanak helyben.

A kész észrevételt a cikk saját oldaláról küldheted be magyarul a felkínált űrlapon vagy nyilvánosan a GitHubon. A [részvételi oldalon](https://amialkotmanyunk.hu/reszvetel/) mindkét utat megtalálod.
