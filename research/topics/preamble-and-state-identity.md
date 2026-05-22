# Topic 01 — Preamble and State Identity

*Comparative research for Art. 1 of the new Hungarian constitution (PLAN.md Phase 1).*
*Constitute Project topic keys used: `preamble`, `auth`, `motive`, `system`, `prevcond`, `god`, `lang`, `flag`, `capital`, `anthem`, `motto`.*
*Primary sources flagged in PLAN.md §8: Germany Art. 20, Ireland Arts. 5–6, Finland §§ 1–2. Adaptation governed by PLAN.md §4a.*

---

## 1. Scope and method

This note surveys how the peer pool handles the opening of a constitution: the preamble, the definition of the state, the source of authority, official language, and state symbols. This is the material destined for **Art. 1** of the draft.

All texts below were pulled from the Constitute Project API (`sectionstopicsearch`), CC BY-NC 3.0, and are quoted **verbatim** where they appear in quotation marks. Where the API tags only the single core sentence of a multi-paragraph article (the `system` key behaves this way), the remaining paragraphs are described at the level of *mechanism* per PLAN.md §4c step 2, not invented.

Two facts about the source data shape this note:

1. **The API uses a finer topic taxonomy than PLAN.md anticipated.** The PLAN.md keys `Basic_Principles` and `State_Definition_and_Symbols` do not exist; the live keys are `preamble`, `auth` (source of authority), `motive` (framing context), `system` (form of government), `prevcond` (historical reference), `god`, `lang`, and the symbol keys. Croatia's famous preamble is tagged under `motive`/`prevcond`, **not** `preamble` — a trap for anyone querying only `preamble`.
2. **Constitution IDs are version-stamped and inconsistent.** The `constitutions` index returns `Slovenia_1991` and `Slovakia_2002`, but the topic-tagged text lives under `Slovenia_2016` and `Slovakia_2017`. Both were checked; the working IDs are recorded here for reproducibility.

Ranking and weighting follow PLAN.md §2c (composite score; EU multiplier). The central analytic lens is **PLAN.md §4a**: how each constitution defines "the people," and whether that definition is civic, ethnic, or a hybrid — because that is the single highest-risk drafting decision for Hungary.

---

## 2. Does a peer even have a preamble?

This is the first finding, and it is decision-relevant: **there is no consensus that a constitution needs a preamble at all.**

| Has a substantive preamble | Minimal / by-reference only | **No preamble** |
|---|---|---|
| Ireland, Germany, Slovenia, Slovakia, Spain, Portugal, Poland, Lithuania, Estonia, Czech Rep., Latvia, Croatia, Bulgaria, Switzerland, Japan, South Africa | Greece (Trinity invocation only), France (one sentence referring to the 1789 Declaration) | Austria, Malta, Finland, Luxembourg, Sweden, Denmark, Netherlands, Belgium, Italy, Norway, Iceland, Romania |

Of the **top 10** ranked constitutions, four carry substantive preambles — Ireland (1), Germany (4), Slovenia (7), Slovakia (8) — and six carry none — Malta (2), Austria (3), Luxembourg (5), Finland (6), Sweden (9), Denmark (10). The no-preamble model is not a sign of a thin constitution — Austria, Finland, and Sweden are among the highest-quality democracies in the pool. It is the model of polities with **unbroken institutional legitimacy**, where the text need not narrate its own authority.

Hungary's situation differs: a new constitution would be *replacing a contested 2011 text*, and a short preamble is the natural place to mark that democratic renewal and the European commitment. So the live question for Hungary is not "preamble: yes or no" but "**how restrained**."

---

## 3. The central question: who are "the people"? (PLAN.md §4a)

Every preamble names a constituent subject. The pool sorts into four models. This taxonomy is the heart of the topic for Hungary.

### Model A — Civic ("the citizens / all who live here")

The constituent subject is defined by **citizenship or residence**, not descent.

- **Czech Republic** (rank 18): *"We, the citizens of the Czech Republic in Bohemia, in Moravia, and in Silesia [...] As the homeland of free citizens enjoying equal rights [...] As a free and democratic state founded on respect for human rights and on the principles of civic society, As part of the family of democracies in Europe and around the world [...] Through our freely-elected representatives, do adopt this Constitution of the Czech Republic."* No God, no ethnicity, no mythology; community defined by territory and citizenship; explicit European anchoring. **The cleanest civic model in the pool.**
- **South Africa** (rank 49, but text-quality benchmark): *"We, the people of South Africa [...] Believe that South Africa belongs to all who live in it, united in our diversity."* The strongest *belonging* formula in comparative constitutional law: belonging by presence, not blood.
- **Bulgaria** (rank 25): enacted in the name of "the will of the people of Bulgaria," anchored on "universal human values" rather than ethnos.

### Model B — Ethnic-nation with explicit civic broadening

Opens with the titular nation, then **deliberately redefines** the enacting agent as the citizenry. This is the bridge model and the most relevant precedent for Hungary's specific bind.

- **Slovakia** (rank 8): *"We, the Slovak nation, bearing in mind the political and cultural heritage of our ancestors [...] mindful of the spiritual heritage of Cyril and Methodius and the historical legacy of Great Moravia, recognizing the natural right of nations to self-determination, **together with members of national minorities and ethnic groups living on the territory of the Slovak Republic** [...] that is, **we, the citizens of the Slovak Republic**, adopt through our representatives this Constitution."* The "that is, we, the citizens" pivot is the key device: it subordinates the ethnic opening to a civic operative subject, and explicitly co-enacts with minorities.
- **Croatia** (rank 21): the most instructive case for Hungary — see §4 below. Its operative clause: *"the Republic of Croatia is hereby established as the nation state of the Croatian nation **and the state of the members of its national minorities**: Serbs, Czechs, Slovaks, Italians, Hungarians, Jews, Germans, Austrians, Ukrainians, Rusyns, Bosniaks, Slovenians, Montenegrins, Macedonians, Russians, Bulgarians, Poles, Roma, Romanians, Turks, Vlachs, Albanians and others who are its citizens and who are guaranteed equality."*

### Model C — Constituent power / popular sovereignty (no ethnos)

The subject is "the people" as the bearer of constituent power, without ethnic content.

- **Germany** (rank 4): *"[...] the German people, in the exercise of their constituent power, have adopted this Basic Law. Germans in the Länder of Baden-Württemberg, Bavaria, Berlin, Brandenburg, Bremen, Hamburg, Hesse, Lower Saxony, Mecklenburg-Western Pomerania, North Rhine-Westphalia, Rhineland-Palatinate, Saarland, Saxony, Saxony-Anhalt, Schleswig-Holstein and Thuringia have achieved the unity and freedom of Germany in free self-determination. This Basic Law thus applies to the entire German people."* "German people" is defined by the *Länder* enumeration (territory), not descent. The 1990 revision replaced the old reunification *aspiration* with this completed-fact statement — a model for retiring resolved historical claims.
- **Japan** (rank 37): *"We, the Japanese people, acting through our duly elected representatives [...] do proclaim that sovereign power resides with the people."* Pure popular-sovereignty framing; the substance is the pacifist commitment, not identity.
- **Spain** (rank 12): *"The Spanish Nation, desiring to establish justice, liberty, and security [...] in the exercise of its sovereignty, proclaims its will to [...] Protect all Spaniards and peoples of Spain in the exercise of human rights, of their culture and traditions, languages and institutions [...] Therefore, the Cortes pass and the Spanish people ratifies the following."* "Nation" used, but immediately pluralised ("peoples of Spain," plural cultures/languages).

### Model D — Ethnic-national, without civic broadening

The titular nation runs through the whole preamble; minorities and non-co-ethnic residents are not the constituent subject.

- **Slovenia** (rank 7): *"[...] the fundamental and permanent right of the Slovene nation to self-determination; and [...] the historical fact that in a centuries-long struggle for national liberation **we Slovenes** have established our national identity and asserted our statehood [...]"* — though phrased as completed historical fact, not a membership test.
- **Lithuania** (rank 16): *"THE LITHUANIAN NATION — having created the State of Lithuania many centuries ago [...] embodying the innate right of the human being and the Nation to live and create freely in **the land of their fathers and forefathers** [...] by the will of the citizens of the reborn State of Lithuania, adopts and proclaims this [Constitution]."* The "fathers and forefathers" phrase is the pool's clearest descent-tinged formulation; partly offset by the closing "will of the citizens."
- **Estonia** (rank 17): *"[...] which must guarantee the preservation of the Estonian people, the Estonian language and the Estonian culture through the ages, the people of Estonia [...] have adopted the following Constitution."* The "preservation through the ages" imperative is ethno-cultural in tone.

### Implication for Hungary (binding, per PLAN.md §4a)

PLAN.md §4a is categorical: avoid ethnic/genealogical claims; frame belonging civically and by linguistic-cultural participation in the *present* community, with the diaspora handled in a *separate, narrower* clause.

- **Model A (Czech) is the safest target.** "We, the citizens of Hungary" with a territorial gloss-free phrasing.
- **Model B (Slovak "that is, we, the citizens" pivot) is the most realistic template** if a national-identity sentiment must be acknowledged: it lets the text say something about Hungarian language and culture *and then* subordinate it to a civic operative subject co-enacted with national minorities.
- **Poland's believer/non-believer construction (see §5) is the model for any heritage or transcendence reference.**
- **Model D is the failure mode** — and is precisely the register of the 2011 Fundamental Law's "National Avowal." It is to be avoided.

---

## 4. Croatia in depth — the most instructive case for Hungary

Croatia is ranked 21 and its preamble is famously long, but it is the single most useful comparator because it solves, in constitutional text, the exact problem Hungary faces: **a titular-nation self-understanding combined with significant national minorities, in a post-Yugoslav state with neighbours.**

The preamble is tagged `motive`/`prevcond` (not `preamble`). It has two parts:

**(a) The "millennial statehood" enumeration** (`prevcond`). It grounds continuity in a chain of *documented constitutional-legal acts*, not myth: 7th-century principalities; the 9th-century mediaeval state; the 10th-century kingdom; the Croatian–Hungarian personal union; the Sabor's 1527 election of a Habsburg king; the 1712 Pragmatic Sanction; the 1848 conclusions; *"The Croatian–Hungarian Compromise of 1868 on the relations between the Kingdom of Dalmatia, Croatia and Slavonia and the Kingdom of Hungary"*; the 1918 dissolution of relations with Austria-Hungary; the 1939 Banovina; the WWII Antifascist Council; the 1990 Constitution and the 1991–1995 Homeland War.

Two lessons: (i) it ties identity to **dated legal instruments**, which satisfies PLAN.md §4a's verifiability rule far better than ancestral myth; (ii) it shows that the Hungarian constitutional relationship is part of *Croatia's* self-narration — useful context, and a caution that long historical enumerations age into contested territory.

**(b) The operative establishment clause** (`motive`), §17–18:

> "Considering the presented historical facts [...] and the inalienable [...] right of the Croatian nation to self-determination and state sovereignty [...] the Republic of Croatia is hereby established as the nation state of the Croatian nation and the state of the members of its national minorities: Serbs, Czechs, Slovaks, Italians, Hungarians, Jews, Germans, Austrians, Ukrainians, Rusyns, Bosniaks, Slovenians, Montenegrins, Macedonians, Russians, Bulgarians, Poles, Roma, Romanians, Turks, Vlachs, Albanians and others who are its citizens and who are guaranteed equality with citizens of Croatian nationality [...]"
>
> "Respecting the will of the Croatian nation and all citizens [...] the Republic of Croatia is hereby founded and shall develop as a sovereign and democratic state in which equality, freedoms and human rights are guaranteed [...]"

**Assessment for Hungary.** The dual formula ("nation state of the X nation **and** the state of the members of its national minorities") is the comparative pool's most explicit attempt to be simultaneously national and inclusive. Its strength is the unambiguous guarantee of minority equality *in the founding clause itself*. Its weaknesses are two, and both matter for Hungary: (i) the **closed enumeration of 22 named minorities** freezes a list that demography will outdate and that implicitly subordinates the unnamed; (ii) it still privileges one "nation" rhetorically. For Hungary, borrow the **mechanism** (minority equality guaranteed in the foundational article) but **not the form** (no closed ethnic list; no "nation state of the Magyars"). This is a textbook PLAN.md §4c adaptation: take the mechanism, discard the wording.

---

## 5. God, transcendence, and religious neutrality

| Approach | Constitutions | Verbatim anchor |
|---|---|---|
| **Explicitly denominational** | Ireland, Greece | Ireland: *"In the Name of the Most Holy Trinity [...] our Divine Lord, Jesus Christ"*; Greece: *"In the name of the Holy and Consubstantial and Indivisible Trinity"* |
| **Non-denominational deism** | Germany, Switzerland | Germany: *"Conscious of their responsibility before God and man"*; Switzerland: *"In the name of Almighty God!"* |
| **Balanced believer/non-believer** | Poland | *"Both those who believe in God as the source of truth, justice, good and beauty, As well as those not sharing such faith but respecting those universal values as arising from other sources [...] Recognizing our responsibility before God or our own consciences"* |
| **No reference** | Czech Rep., Finland, Austria, Sweden, Netherlands, Italy, Slovenia, Estonia, Lithuania, Bulgaria, Japan, South Africa (closing blessing only) | — |

The post-1990 trend is unmistakable: new democracies either omit God or use the **Polish symmetric construction**, which is the only formula in the entire pool that explicitly includes the non-religious *in the same breath* as believers. The Czech Republic — one of Europe's most secular societies — substitutes *"the sanctity of human dignity"* for any divine reference.

**For Hungary** (religiously plural: Catholic, Reformed, Lutheran, Greek Catholic, Jewish, and a large non-religious share — PLAN.md §2b, §7): the only defensible options are (i) the **Poland model** (symmetric believer/non-believer), or (ii) **omission** (Czech/Austrian model). The 2011 Fundamental Law's *"Isten, áldd meg a magyart"* — a hymn line — is a denominational artifact of the Model-D register and should not recur. Per PLAN.md §7 (Church recognition) and the ECtHR's findings against Hungary's 2011 church law, religious neutrality in the opening article is an abuse-resistance requirement, not a stylistic choice.

---

## 6. The state-definition clause (Art. 1 core)

This is the **most convergent provision in the entire pool**. The `system` key returns, for almost every constitution, a single canonical sentence:

| Constitution | Verbatim core clause | ID |
|---|---|---|
| Germany | "The Federal Republic of Germany is a democratic and social federal state." (Art. 20(1); full Art. 20 also vests all authority in the people, binds the branches to law, and grants a right to resist — Art. 20 is unamendable via Art. 79(3)) | German_Federal_Republic_2014 |
| Ireland | "Ireland is a sovereign, independent, democratic state." (Art. 5) | Ireland_2019 |
| Finland | "Finland is a sovereign republic." (§1; §2 vests state powers in the people, represented by Parliament) | Finland_2011 |
| Austria | "Austria is a democratic republic. Its law emanates from the people." (Art. 1) | Austria_2013 |
| France | "France shall be an indivisible, secular, democratic and social Republic. It shall ensure the equality of all citizens before the law, without distinction of origin, race or religion. It shall respect all beliefs. It shall be organised on a decentralised basis." (Art. 1) | France_2008 |
| Italy | "Italy is a democratic Republic founded on labour." (Art. 1; sovereignty belongs to the people) | Italy_2020 |
| Czech Rep. | "The Czech Republic is a sovereign, unitary, and democratic state governed by the rule of law, founded on respect for the rights and freedoms of man and of citizens." (Art. 1) | Czech_Republic_2013 |
| Estonia | "Estonia is an independent and sovereign democratic republic wherein the supreme power of state is vested in the people." (Art. 1) | Estonia_2015 |
| Slovakia | "The Slovak Republic is a sovereign, democratic state governed by the rule of law. It is not linked to any ideology, nor religion." (Art. 1) | Slovakia_2017 |
| Slovenia | "Slovenia is a democratic republic." (Art. 1) | Slovenia_2016 |
| Poland | "The Republic of Poland shall be the common good of all its citizens." (Art. 1); "shall be a unitary State." (Art. 3) | Poland_1997 |
| Sweden | "Swedish democracy is founded on the free formation of opinion and on universal and equal suffrage. It is realised through a representative and parliamentary form of government and through local self-government." (Instrument of Government, Ch. 1 Art. 1) | Sweden_2012 |
| Romania | Art. 1: "The form of government of the Romanian state is the Republic." (full Art. 1 also declares Romania a sovereign, independent, unitary "National State" and a democratic rule-of-law state with human dignity among supreme values) | Romania_2003 |
| South Africa | "The Republic of South Africa is one, sovereign, democratic state founded on the following values: (a) Human dignity, the achievement of equality and the advancement of human rights and freedoms; (b) Non-racialism and non-sexism; (c) Supremacy of the constitution and the rule of law; (d) Universal adult suffrage [...]" (§1) | South_Africa_2012 |

**Convergent elements (frequency across the 26-EU pool):**

| Element | ~Frequency | Notes |
|---|---|---|
| Democratic | 26/26 | Universal. |
| Republic | 19/26 | The 7 monarchies (ES, SE, DK, NL, BE, LU, + the 1937 IE drafting note) use other forms. |
| Rule of law | ~18/26 | "governed by the rule of law" / "state based on the rule of law." |
| Sovereignty in the people | ~20/26 | "all power derives from the people" / "law emanates from the people." |
| Social state | ~12/26 | DE, FR, ES, PT, IT, PL, CZ, SK, SI, RO, HR, BG. |
| Unitary | ~10/26 | Relevant for Hungary (PL, CZ, RO, HR formulas). |
| Express ideological/religious neutrality | ~5/26 | FR (*laïque*), **SK Art. 1 ("not linked to any ideology, nor religion")** — strongest. |

**Recommended Hungarian core (synthesised, not copied):** *"Hungary is a sovereign, democratic republic governed by the rule of law. All public authority derives from the people."* — Germany Art. 20 + Austria Art. 1 mechanism. Add the **Slovakia Art. 1 neutrality clause** ("not linked to any ideology or religion") as a discrete sentence — it directly answers the PLAN.md §7 abuse-resistance watchlist. "Social" is defensible (DE/FR/ES precedent) but weigh against judicial over-expansion; "unitary" is factually correct for Hungary.

---

## 7. Official language and minority languages (PLAN.md §4b)

PLAN.md §4b names **Estonia, Finland, Slovenia** as the models for minority-language design for very small communities. Verbatim findings:

- **Estonia** (strongest mechanism, fully tagged): Art. 6 — *"The official language of Estonia is Estonian."* Art. 51 — *"Everyone has the right to address state agencies [...] in Estonian [...] In localities where at least one-half of the permanent residents belong to a national minority, everyone has the right to also receive responses [...] in the language of the national minority."* Art. 52 — *"In localities where the language of the majority of the residents is not Estonian, local governments may [...] use the language of the majority of the permanent residents [...] as an internal working language."* The **"one-half of permanent residents" threshold** is a clean, administrable trigger — directly portable to Hungary.
- **Finland**: §17 — *"The national languages of Finland are Finnish and Swedish."* (plus constitutionally guaranteed Sami and Roma language/culture rights, in the same section). A *two national languages* model, not directly transferable, but the embedding of Sami/Roma rights in the rights chapter (not the symbols article) is the structural lesson.
- **Ireland**: Art. 8 — *"The Irish language as the national language is the first official language. The English language is recognised as a second official language. Provision may, however, be made by law for the exclusive use of either [...]"* — a national-vs-official distinction Hungary does not need.
- **Latvia**: Art. 4 — *"The Latvian language is the official language"* (single-official model, paired with the preamble's "only official language" emphasis — a more defensive register).
- **Estonia/Latvia "single official + statutory minority protection"** is the recommended Hungarian architecture: declare Hungarian the official language in Art. 1; place minority-language rights in the rights chapter with an Estonian-style residency-threshold trigger operationalised by ordinary law. **Do not name minority languages in the constitutional text** (the Croatia closed-list problem).

---

## 8. State symbols

Practice splits between constitutionalising symbols and delegating them to ordinary law.

- **Consolidated single article** — France Art. 2 (language, flag = tricolour, anthem = *La Marseillaise*, motto = *Liberté, Égalité, Fraternité*, principle of government) is the model of economical drafting.
- **Selective constitutional naming** — Germany Art. 22: *"Berlin is the capital of the Federal Republic of Germany [...] The federal flag shall be black, red and gold."* Latvia Art. 4 bundles language + flag description.
- **Delegated to statute** — many constitutions say nothing, leaving heraldic detail to law.

**For Hungary:** one consolidated article on the model of France Art. 2 — naming the flag, the coat of arms, the anthem (*Himnusz*), the capital (*Budapest*), and the official language (*magyar nyelv*) — with heraldic/technical detail delegated to a cardinal or ordinary law. Per PLAN.md §6b the Hungarian wording for these is pre-existing and must be reused, not back-translated.

---

## 9. Historical references

| Register | Constitutions | Drafting verdict |
|---|---|---|
| **Exhaustive narrative** | Croatia (7th c.→1995), Latvia (1918→1990 with totalitarian-regime condemnation), Lithuania (centuries of statehood) | Ages into contested territory; avoid. |
| **Brief factual transition marker** | Germany (reunification, completed-fact), Czech Rep. ("restoration of an independent Czech state"), Portugal (the 25 April 1974 revolution), South Africa ("injustices of our past"), Slovenia (the 1991 Charter) | **Preferred.** Forward-looking, verifiable. |
| **Post-authoritarian "never again"** | Poland ("bitter experiences of the times when fundamental freedoms and human rights were violated"), Japan ("never again [...] the horrors of war"), Portugal ("overthrowing the fascist regime") | Use sparingly; a single dignified clause. |
| **No history at all** | Austria, Finland, Sweden, Netherlands, Switzerland, Italy | Viable; the restraint model. |

Latvia (2014, the freshest EU preamble) is the only one to **expressly condemn both the Communist and the Nazi totalitarian regimes** — a directly relevant precedent for Hungary, but to be rendered as one restrained clause, not a catalogue.

**For Hungary:** at most a brief, forward-looking reference to the 1989–90 democratic transition ("resolved to renew and secure the democratic order regained in 1989"). No St. Stephen, no Holy Crown doctrine, no Conquest-era ancestry — those fail the PLAN.md §4a verifiability rule and recreate the 2011 "National Avowal" register.

---

## 10. Provision-durability classification (PLAN.md §3b)

| Provision type | Bucket | Evidence |
|---|---|---|
| Civic-citizen enacting subject (Czech, Poland) | **Durable under revision** | Poland's 1997 preamble survived the 2015–2023 PiS constitutional pressure unamended; Czech 1993 preamble never amended. |
| State as "democratic republic, rule of law, sovereignty in the people" | **Durable under revision** | Germany Art. 20 unamended in 75+ years and entrenched by Art. 79(3); Austria Art. 1 stable since 1920. |
| Symmetric believer/non-believer clause (Poland) | **Widely-spreading, recent** | A 1997 innovation; influential but not yet multi-decade-tested across many states. Use with explicit reasoning. |
| Express ideological/religious neutrality (Slovakia Art. 1) | **Durable under revision** | Stable since 1992 through multiple amendment cycles. |
| Closed enumerated minority list (Croatia) | **Adopted, contested** | Workable but criticised for rigidity; borrow the equality *mechanism*, not the list. |
| Frozen ideological phrase (Portugal "socialist society") | **Adopted and not removed despite being anachronistic** | Survived seven revisions only because removal is politically costly — a cautionary example of time-bound language in a preamble. |
| No-preamble opening (Austria, Finland, Sweden) | **Durable under revision** | Decades stable; but presupposes uncontested legitimacy Hungary lacks post-2011. |

---

## 11. Gaps and silences

- **Romania**: no preamble; Art. 1 uses *"National State"* (`stat naţional`) — judicially read as civic but textually ambiguous; a usage to avoid.
- **Netherlands, Belgium**: no preamble, and (NL) no state-definition clause at all — identity established by practice. Belgium's silence reflects an inability to agree a shared narrative; an instructive negative.
- **Cyprus**: opening provisions are structured around the bi-communal settlement; not transferable.
- **Norway, Iceland, Denmark**: monarchical opening articles; no usable preamble model.
- **Malta, Greece**: state-religion / prevailing-religion clauses (Malta Art. 2; Greece Art. 3) — explicitly on the PLAN.md §7 avoid-list.

---

## 12. Recommendations for drafting Art. 1

### 12a. Structure

1. **Preamble** — short (4–8 clauses): a civic enacting subject; a single dignified transition reference (1989–90); core values (human dignity, freedom, rule of law, solidarity); an explicit European commitment; an inclusive belonging clause; *no* ethnic/genealogical claim; God only via the Poland symmetric construction or not at all.
2. **State-definition article** — name; "sovereign, democratic republic governed by the rule of law"; "all public authority derives from the people"; the Slovakia ideological/religious-neutrality sentence; "unitary."
3. **Language** — Hungarian as the official language here; minority-language rights deferred to the rights chapter (Estonian residency-threshold mechanism), operationalised by law.
4. **Symbols** — one consolidated article (France Art. 2 model): flag, coat of arms, *Himnusz*, *Budapest*; technical detail to statute.

### 12b. Strongest precedent per element

| Element | Primary model | Secondary | Why |
|---|---|---|---|
| Enacting subject | **Czech Rep.** ("we, the citizens") | Slovakia "that is, we, the citizens" pivot | Civic, tested, no descent test (PLAN.md §4a). |
| Belonging clause | **South Africa** ("belongs to all who live in it") | — | Strongest inclusive formula in the pool. |
| God / transcendence | **Poland** (believer + non-believer) | Omit (Czech) | Only formula that includes the non-religious explicitly. |
| Transition reference | **Germany** (completed-fact) / Czech | South Africa | Brief, factual, forward-looking. |
| European commitment | **Germany** ("equal partner in a united Europe") | Czech ("family of democracies in Europe") | Explicit EU anchor (PLAN.md §7). |
| State definition | **Germany Art. 20** + **Austria Art. 1** | France Art. 1 | Democratic, rule-of-law, sovereignty in the people. |
| Anti-capture clause | **Slovakia Art. 1** ("not linked to any ideology, nor religion") | — | Directly answers PLAN.md §7. |
| Minority language | **Estonia Arts. 6/51/52** | Finland §17 structure | Administrable residency threshold; statutory, unnamed. |
| Symbols | **France Art. 2** | Germany Art. 22 | One economical article. |

### 12c. Explicit avoid-list

| Feature | Where seen | Why to avoid for Hungary |
|---|---|---|
| Denominational invocation | Ireland, Greece | Excludes non-Christians and the non-religious. |
| Descent language ("fathers and forefathers") | Lithuania | Ethno-genealogical; fails PLAN.md §4a. |
| Closed enumerated minority list | Croatia | Freezes demography; subordinates the unnamed. |
| "National State" terminology | Romania | Ambiguous; invites ethnonationalist reading. |
| State / prevailing religion | Malta, Greece | ECtHR-vulnerable; PLAN.md §7. |
| Frozen ideological phrase | Portugal ("socialist society") | Becomes anachronistic, politically un-removable. |
| Exhaustive historical narrative | Croatia, Latvia | Ages into contested claims; recreates the 2011 "Avowal" register. |

---

## 13. Sources and attribution

All constitutional text from the **Constitute Project** (constituteproject.org), CC BY-NC 3.0, retrieved via the `sectionstopicsearch` API. Working IDs (some differ from the `constitutions` index): `German_Federal_Republic_2014`, `Ireland_2019`, `Finland_2011`, `Austria_2013`, `Malta_2016`, `Luxembourg_2009`, `Denmark_1953`, `Greece_2008`, `Spain_2011`, `Portugal_2005`, `Poland_1997`, `Netherlands_2008`, `Lithuania_2019`, `Estonia_2015`, `Czech_Republic_2013`, `Latvia_2016`, `Cyprus_2013`, `Croatia_2013`, `France_2008`, `Italy_2020`, `Bulgaria_2015`, `Belgium_2014`, `Slovenia_2016`, `Slovakia_2017`, `Romania_2003`, `Sweden_2012`, `Switzerland_2014`, `Norway_2016`, `Iceland_2013`, `Japan_1946`, `South_Africa_2012`.

Ranking/weighting: PLAN.md §2c. Preamble adaptation constraints: PLAN.md §4a (binding). Mechanism-not-wording rule: §4c. Durability buckets: §3b. Abuse-resistance cross-checks: §7. Hungarian-translation reuse rule: §6b.

Note for the drafter: the Constitute API tags only the single canonical sentence per constitution under the `system` key; multi-paragraph articles (e.g. Germany Art. 20, Romania Art. 1) are described here by mechanism where the API did not return the full text verbatim. Before relying on any *exact* multi-clause wording in a draft `inspired_by` block, re-verify against the full constitution text.
