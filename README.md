# A mi alkotmányunk

**Nyilvános, közösen javítható alkotmánytervezet.** A szöveget az
[amialkotmanyunk.hu](https://amialkotmanyunk.hu/) honlapon érdemes olvasni:
ott találod a [teljes szöveget](https://amialkotmanyunk.hu/alkotmany/), a
[közérthető kiadást](https://amialkotmanyunk.hu/kozerthetoen/), a
[vitakérdéseket](https://amialkotmanyunk.hu/vitakerdesek/) és azt is, hogyan
[szólhatsz hozzá](https://amialkotmanyunk.hu/reszvetel/).

Ez a projekt egy teljes magyar alkotmánytervezetet ad közre: egy preambulumot és
101 cikket, magyarul és angolul. Nincs mögötte alkotmányozói felhatalmazás, és
nem hatályos jog. Most, hogy a 2026. decemberi kormányzati eljárási javaslattal
elindul a hivatalos alkotmány-előkészítés – amelyben a tanácsadó testület és az
online véleményezés mellett maga a Kormány írja a koncepciókat és a
szövegtervezetet –, különösen fontos, hogy a nyilvános vita ne egy üres lappal
induljon: itt mondatról mondatra vizsgálható, mitől működne jobban egy szabály,
és hol hagyna kiskaput a hatalommal való visszaélésre. A tervezet az új
alkotmány szövegére ad független civil mércét; az elfogadás eljárási kérdéseiről
és az átmeneti szabályokról a
[vitakérdések oldala](https://amialkotmanyunk.hu/vitakerdesek/) szól.

## Mire épül?

- **Vállalt alapelvekre.** A tervezet polgári közösségként tekint Magyarországra.
  Az összetartozás alapja a közös állampolgárság és az itt élők egyenlősége, nem
  a származás vagy a vallás. Parlamentáris demokráciából, erős alapjogi
  védelemből, egymást ellensúlyozó intézményekből és az európai uniós tagságból
  indul ki.
- **Bevált mintákra.** A [kutatási terv (angolul)](research/PLAN.md) ötven
  szabad, virágzó, demokratikus, kulturálisan hozzánk közel álló és
  Magyarországhoz sűrű társadalmi szálakkal kötődő ország alkotmányát
  rangsorolta, az uniós tagállamokat előnyben részesítve, a nyilvános
  [összehasonlítás (angolul)](research/reviews/public-alignment-2026-11-24.md)
  pedig mind az ötven országgal méri az egyezést. Ez a nemzetközi mérce
  fegyelmez: az alapváltozat első olvasásra néhol óvatosnak tűnhet, mert
  kevesebbet kísérletezik a napi politikai kihívásokra szabott egyszeri
  megoldásokkal (például képviselői és miniszterelnöki cikluskorláttal vagy
  határozott idejű megbízatások lerövidítésével), és a szerkesztő saját szakmai
  érdeklődését – a közpolitikák nyilvános kiértékelését vagy a költségvetési
  szabályokat – is a kipróbált külföldi előképek határán belül tartja. A
  módszerről és a korlátairól a honlap
  [módszertani oldala](https://amialkotmanyunk.hu/modszertan/) szól.
- **Mesterséges intelligenciára és nyilvános naplóra.** A kutatást, a
  szövegezést, a fordítást és a honlapot nyelvi modellekkel készítettük, végig
  emberi irányítással. Minden nem magától értetődő döntés indoka a
  [döntésnaplóban (angolul)](research/DECISIONS.md) olvasható. A gépi ellenőrzés
  nem pótolja a független alkotmányjogi és jognyelvi lektorálást.

## Hogyan szólhatsz hozzá?

Nem kell hozzá jogi vagy programozói tudás: egy konkrét élethelyzet leírása,
amelyre egy szabály rossz választ adna, éppolyan értékes, mint egy kész
szövegjavaslat. A legegyszerűbb út a honlap [fiók nélküli űrlapja](https://amialkotmanyunk.hu/javaslat/),
amelyet az egyes cikkek saját (*Részletek*) oldalának aljáról is megnyithatsz.
Ha a nyilvános vitát választod, itt, a GitHubon
[három magyar űrlap](https://github.com/laszlosandor/a-mi-alkotmanyunk/issues/new/choose)
vár. A szöveget közvetlenül is szerkesztheted: a magyar változat a
`translation/`, az angol az `articles/` mappában van, cikkenként egy fájlban.
Elég az egyik nyelven dolgoznod.

Ha szívesen használsz forrástárat is olvasó MI-eszközt, a
[Claude Code-hoz és a Codexhez készült mintakérésekkel](prompts/olvasok/README.md)
a saját beszélgetésedben összevetheted más országok alkotmányait, vagy
kipróbálhatod a saját példádat a tervezeten. Semmi sem kerül ide vissza automatikusan.

A tervezet felelős szerkesztője egyelőre **Sándor László**. Ugyanakkor a projekt teljes egészében újrakezdhető (forkolható), később visszaolvasztva vagy akár örökre külön tartva.

Egy javaslat beküldése még
nem módosítja a szöveget; minden érdemi döntés indoklása nyilvánosan olvasható a
GitHub-vitaszálakban és a [döntésnaplóban (angolul)](research/DECISIONS.md).

## Mit találsz ebben a tárolóban?

| Fájl vagy mappa | Tartalom |
|---|---|
| `translation/` és `articles/` | A magyar és az angol szöveg cikkenként. Itt érdemes javítani. |
| [`alkotmany.md`](alkotmany.md) és [`constitution.md`](constitution.md) | A teljes magyar és angol szöveg egyben, a cikkekből összeállítva. |
| `tartalom/` | A honlap kísérő oldalai: közérthető kiadás, részvétel, vitakérdések, szerkesztés, módszertan, mintakérések. |
| `research/` | Kutatási terv, témadossziék, fogalomtár, stíluskalauz, döntésnapló, ellenőrzések (angolul). |
| [`SOURCES.md`](SOURCES.md) | A cikkeknél hivatkozott külföldi alkotmányok jegyzéke (angolul). |
| [`site/`](site/README.md) | A honlap forráskódja. |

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

*Ez a projekt senki megbízásából nem készül, és egyetlen pártot vagy szervezetet sem képvisel. Célja, hogy legyen min közösen gondolkodni.*
