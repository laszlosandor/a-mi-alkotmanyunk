# Round audit — 9 November 2026

Audit of the research plan, the past work and the website, written in response
to the owner's review notes of 4 November 2026. This is the public part
(sections 2–4 and 6 of the working audit; section numbers are kept). The
owner ruled on its recommendations on 10 November; what was then drafted is
recorded in `research/DECISIONS.md` under 2026-11-11.

Peer quotations were read from the cached Constitute English texts
(`scripts/peer_corpus.py`) unless marked **[memory]**; those need checking
before they are relied on. Hungary's 1989 text is not in Constitute, so every
1989 reference is **[memory]**.

**Status on 11 November 2026.** Done since the audit: `www` redirects to the
apex; HSTS raised from 0 to one week as a first step; the paired text round is
drafted on branch `round-2026-11`. Still open: the provenance rebuild (§2.1),
the remaining site phases (§6.4), and the later HSTS steps.

---

## 2. Audit of the plan and the past work

### 2.1 Cited sources against the weighting plan

`PLAN.md` §2c says ranks 1–26 are "always consult". This is what the article
frontmatter records (units citing each source, any position):

| Rank by weight | Peer | Units citing | | Rank | Peer | Units citing |
|---:|---|---:|---|---:|---|---:|
| 1 | Ireland | 4 | | 14 | Poland | 26 |
| 2 | Malta | 0 | | 15 | Netherlands | 2 |
| 3 | Austria | 4 | | 16 | Lithuania | 0 |
| 4 | Germany | 79 | | 17 | Estonia | 2 |
| 5 | Luxembourg | 0 | | 18 | Czech Rep. | 2 |
| 6 | Finland | 9 | | 19 | Latvia | 0 |
| 7 | Slovenia | 0 | | 20 | Cyprus | 0 |
| 8 | Slovakia | 1 | | 21 | Croatia | 0 |
| 9 | Sweden | 2 | | 22 | Romania | 1 |
| 10 | Denmark | 0 | | 23 | France | 2 |
| 11 | Greece | 2 | | 24 | Italy | 23 |
| 12 | Spain | 35 | | 25 | Bulgaria | 0 |
| 13 | Portugal | 27 | | 26 | Belgium | 0 |

Ten of the 26 EU peers are never cited. Seventy-two units list exactly two
sources.

Three things explain it, and none of them is a decision anyone took:

- **The sources were fixed at the skeleton stage**, before the pass-2 research
  and long before the September repairs. Many `why` fields are generic praise
  ("comprehensive but not prescriptive", "detailed but flexible system
  organization", "structured but adaptable system"), which describes a model
  one admired, not a mechanism one borrowed. Article 26 is three lines; it does
  not adapt Portugal's Article 64 in any meaningful sense.
- **The canon of post-authoritarian constitutions is easy to reach for.** DE,
  ES, PT, IT and PL are the texts every comparative handbook quotes. The
  weighting scheme was built precisely to counteract that habit, and was then
  not applied at the point where sources were chosen.
- **Constitute tags its texts unevenly.** Sweden has 275 tagged sections,
  Ireland 43, Denmark 14. A topic-key query therefore returns Swedish,
  Croatian and Slovenian text readily and Irish or Danish text rarely. Anyone
  relying on `sectionstopicsearch` alone under-consults exactly the top of your
  ranking.

On Portugal specifically: it is rank 13, cited in 27 units. Most of those
citations are the generic kind. The one place where Portugal was really
imported is Article 42. The September promulgation repair took Portugal's
preventive-review design (a protected interval for a minority referral,
reconsideration after a ruling) and that is why Article 42 now runs to ten
paragraphs and 428 words. That import deserves a second look on its own merits
(§4, note 4).

**Recommendation.** Treat the current `primary_sources` as unverified
"see also" pointers, and replace them in the next round with real provenance:
for each operative paragraph, the two to four best-weighted peers that actually
contain the mechanism, with the quoted text. The offline corpus makes this
mechanical: 215 of the 225 citations that point into the pool already resolve to
a section in the cached texts. Until that is done, change the public label
(§6.3).

### 2.2 The October alignment report

`scripts/compare_constitution_corpus.py` and
`research/reviews/corpus-alignment-2026.md` are presented as a Concept
Integration and Sartori Network analysis. What the script does is narrower.

| Claim in the report | What the code does |
|---|---|
| "Thematic alignment" with the EU-26 | Looks up 47 hand-picked CCP variables. All 47 have `draft_has_feature = 1`. The result is the average prevalence of things we chose to include. It cannot detect an omission. |
| "Segment-to-segment" comparison with peers | TF-IDF similarity among our own 102 units only. No peer text is compared. |
| "Sartori Network concept cross-walk" | A column of labels typed into the script. Nothing is fetched or computed. |
| "No two articles exceed 0.50 cosine similarity — confirming zero duplicate boilerplate" | The same report's table lists six pairs above 0.50, led by Articles 83 and 84 at 0.672. The sentence is a hard-coded string. The duplication is real: it is the holdover paragraphs repeated in 63, 67, 83 and 84. |
| "Highest-aligning peers are Lithuania, Portugal, Croatia…" | Also hard-coded. The computed table ranks Portugal, Slovenia, Slovakia, Poland, Croatia first; Lithuania is sixth. |
| Constitute topic keys for each feature | Five of 47 do not exist in `topics.xml` (`motives`, `censor`, `houses`, `votemin`, `judcrts`). `cabrest` means "eligibility for cabinet" but is used for dismissal of the Prime Minister. |
| "Prohibition of double jeopardy — Art. 21(3)" | Article 21(3) is the presumption of innocence. The draft has no *ne bis in idem* clause in either language. |

The CCP variable codes spot-checked against the codebook are right
(`votemin` 1 = 18, `housenum` 2 = one chamber, `hoselect` 3 = elected by an
elite group, `amndapct` 3 = two thirds, `immunity` 2 = limited). The prevalence
figures are usable as descriptions. The headline numbers ("65.9% alignment",
"zero outliers") should not be quoted publicly: they measure agreement with
ourselves.

The table does contain one useful finding nobody drew: the peers most like our
draft are Portugal, Slovenia, Slovakia, Poland and Croatia. Slovenia and
Slovakia are ranks 7 and 8 by weight, share our unicameral parliamentary design,
and are cited once between them.

### 2.3 Use of Constitute, and what is in place now

- `data/constitute/` held only its manifest; the XML dumps and the API cache
  from October were not on disk, so that round cannot be reproduced locally.
- `resolve_peer_cons_ids` matched peers by substring on the long country name.
  "Ireland" matched "United Kingdom of Great Britain and Northern Ireland" and
  resolved to `United_Kingdom_2013`. Every `--eu-peers` batch in October
  queried the UK in place of the top-ranked peer. Fixed and verified.
- The XML topic parser looked for a URI pattern that the file does not use, so
  it always fell through to the API.
- `site/src/lib/site.ts` links three sources to superseded versions
  (`Finland_2011`, `France_2008`, `Greece_2008`; current are 2018, 2024, 2019).

`scripts/peer_corpus.py` replaces the per-topic API habit. One `/service/html`
call per constitution returns the whole text with its per-section topic tags.
Thirty calls cached all 26 EU peers, Switzerland, Iceland, Norway and Hungary's
current text. Everything after that is offline:

```bash
python3 scripts/constitute_client.py sync-xml     # topic labels, metadata, chronology
python3 scripts/peer_corpus.py sync               # 30 calls, once
python3 scripts/peer_corpus.py matrix --min 6     # topic × peer presence
python3 scripts/peer_corpus.py topic bank --pool PL,SE,FI
python3 scripts/peer_corpus.py search "experimental basis" --pool all
```

Limits to keep in mind. Constitute's tags are a lower bound on presence, so use
the CCP characteristics file for prevalence and the corpus for wording. Several
texts are behind: Germany stops at 2014 (so the December 2024 court amendment is
missing), Luxembourg at 2009 (its 2023 revision is missing), Spain at 2011,
Portugal at 2005. `chronology.xml` gives event dates and is a partial substitute
for the absent CCP chronology CSV, but it does not say which clause changed.

### 2.4 Where the words went

| Block | Words | Share |
|---|---:|---:|
| Fourteen procedure-heavy articles (40, 42, 47, 48, 49, 52, 54, 57, 63, 67, 76, 83, 84, 91) | 3,275 | 34.8% |
| All of Parts II–IV, Articles 7–36 (every right, citizenship, duties) | 1,751 | 18.6% |
| Part III, social, economic and cultural rights | 357 | 3.8% |
| Article 42 alone | 428 | 4.6% |
| Article 91 alone | 382 | 4.1% |

The whole draft is about 9,400 words. Constitute's counts for comparison:
Latvia 5,200, Denmark 6,200, Slovenia 11,000, Estonia 11,300, Finland 13,100,
Poland 20,200, Hungary's current text 21,000. So the draft is short, and a
third of a short text is deadline choreography. The June adversarial round and
the September repairs each added defensive paragraphs; nothing in the protocol
ever asked whether the scenario being closed was likely.

That is the mechanism behind the owner's "rabbit holes" impression. The remedy is a
standing test for any procedural paragraph (§7, Gate 3) and consolidation of
the four near-identical holdover blocks into one article (§4, note 17).

### 2.5 Peer revisions the October track missed

The track audited FR, BE, FI, DE, GR, LV, LT and SI. Not covered **[memory —
verify against national sources, since Constitute lags]**:

- Spain, Article 49, February 2024: disability provision rewritten.
- Italy, Articles 9 and 41, 2022 (environment, animals, limits on enterprise);
  Article 33, 2023 (recognition of sport).
- Luxembourg, the 2023 general revision.
- Ireland, March 2024: both the family and the care amendments were rejected by
  referendum. That is durability evidence against redefining "family" in a
  constitution, and it supports the draft's choice to leave forms to law.

### 2.6 What is sound and should be kept

The scaffolding discipline (SKELETON, GLOSSARY, DECISIONS, CROSS-REFS), the
mechanical consistency checker, the bilingual revision ledger, the September
errata's honesty about denominators, the civic preamble, the closed cardinal-Act
list, and the separation of emergencies from election postponement. The
Two-Gate filter in `RESEARCH-UPDATE-PLAN.md` is the right idea; it lacked a
third gate for likelihood and a check in the reverse direction.

---

## 3. Gap scan: what peers have and the draft lacks

Prevalence is the share of the 26 EU peers coded "yes" in CCP v5 for 2023.
"HU" shows the CCP coding of Hungary's texts in force in 2010 and 2023.
Suggested level: **T** = text change worth drafting, **D** = put to public
debate first, **N** = note only.

| Feature | EU-26 | HU 1989 / 2011 | Peer anchors read | Draft now | Level |
|---|---:|---|---|---|:---:|
| Political parties: role, internal democracy, open finances | 22 | yes / yes | DE 21(1), PL 11(2), PT 51(6), HR 6, ES 6 | Named only in 16(1) and 68(1)(e) | **T** |
| Artistic freedom | 19 | yes / yes | FI 16 ("science, the arts and higher education") | 25(4) covers science only | **T** |
| State duty towards culture | 17 | yes / yes | SE 1:2, PL 6 **[memory]**, IT 9 **[memory]** | Only "cultural heritage" in 32(1) | D |
| Protection against unlawful administrative action; duty to give reasons | 15 | no / yes | IT 111, ES 120(3), NL 121; HU 2011 XXIV **[memory]** | 23(1) for petitions only; 20(2)(d) for criminal cases only | **T** |
| Regulation of evidence; unlawfully obtained evidence | 14 | no / no | HR 29, PT 32(8) | Absent | D |
| Right to form parties, stated as such | 14 | yes / yes | DE 21 | Inside 16(1) | N |
| Treaties reviewable before ratification | 13 | — | PL 133(2), CZ 87(2) | Absent from 68 | D |
| Redress for wrongful detention or conviction | 12 | yes / yes | SI 30 | Absent | **T** |
| Removal or incompatibility of individual members | 12 | yes / yes | PL 103 | 39 has immunity but no incompatibility rule | D |
| Right of appeal | 11 | — | (ECHR Protocol 7) | Absent | **T** |
| Double jeopardy | 10 | no / yes | (EU Charter 50) | Absent | **T** |
| Free and competitive market; consumer protection | 9; 5 | yes / yes | HU 2011 M(2), SK 55(2), LT 46, HR 49, BG 19(2), ES 51, PL 76, CH 94(4), CH 96 | Only the regulator in 86 | **T** |
| Reputation | 9 | yes / yes | PT 26(1) | 11 has private life, not reputation | **T** |
| Right to silence; interpreter | 9; 9 | no / no | (ECHR 6(3)) | 20(2) is a short list | D |
| Free development of personality | 7 | no / no | DE 2(1), ES 10(1), PT 26(1), BG 4(2) | Absent | D |
| Positive measures for equal opportunity (beyond sex) | 4 | no / no in CCP's narrower coding | IT 3(2), ES 9(2), CH 2(3), FI 16; HU 1989 70/A(3) and 2011 XV(4) **[memory]** | 8(3) covers women and men only | D |
| Housing | 5 | no / other | FI 19(4), NL 22(2), ES 47 | Absent | D |
| Rights of legal persons | — | — / yes | HU 2011 I(4), EE 9, DE 19(3) **[memory]** | Unaddressed | **T** |
| No imprisonment for debt | 2 | no / no | SK 17(2), EE 20, CZ Charter 8(2) | Absent | **T** |
| Local referendum | — | yes / yes | PL 170, SK 67(1), HR 128, BE 41, FI 14, HU 2011 XXIII(7) | Mentioned in 91(4), never established | **T** |
| Government's residual competence and limits on delegation | — | yes / yes | HU 2011 15(1), FI 65, PL 146(2), DE 80(1), BE 108, AT 18(1) | 53(1) and 58(3) only | **T** |
| Border changes only by treaty or statute | — | — | FI 4, CZ 11, HR 8, EE 122, LV 3 | 1(3) "single and indivisible" only | D |
| Rehabilitation as an aim of punishment | — | no / no | IT 27, ES 25(2) | Absent | D |
| Child's views heard according to maturity | — | — | FI 6, BE 22bis, NO 104, PL 48(1), IE 42A | 30 has best interests only | **T** |

Two readings of this table matter. First, most **T** rows are in one or both
Hungarian baseline texts; the draft dropped them, it did not decline them.
Second, none of the rows is a fad. The newest is the child's right to be heard.

---

## 4. The owner's 29 notes

Each entry gives the finding, the peer evidence, and a suggestion. "Level" is
as in §3.

**1. Two thirds falling to three fifths; dissolution as a sanction. — T**
The note is right on both counts. The step from 133 to 120 votes of 199 is modest,
and the companion oversells it. Peer practice on sanctions splits by who is at
fault:

- *Where the majority must act, peers dissolve.* Poland 225: no budget within
  four months, the President may shorten the Sejm's term. Estonia 119: no
  budget within two months of the year starting, extraordinary elections.
  Croatia 104: no budget within 120 days. Slovenia 117: no new Prime Minister
  within thirty days of a lost confidence vote. Hungary's current text has the
  31 March budget rule **[memory]**.
- *Where a supermajority must agree, dissolution was tried and withdrawn.*
  Greece dissolved Parliament if a third ballot failed to elect the President;
  a minority used it to force the 2015 election, and the 2019 revision replaced
  it with falling thresholds **[memory for the history]**. The current text,
  Articles 32(3)–(4), reads: three fifths on the third ballot, an absolute
  majority on the fourth. Under `PLAN.md` §3b that is an "adopted and repealed"
  provision. A dissolution threat hands a blocking third the power to call an
  election.
- *The newer answer is to move the choice elsewhere.* Germany's December 2024
  amendment lets the other chamber elect a Constitutional Court judge if the
  first fails in time **[memory; not in Constitute]**.

Suggestion: (a) add a budget sanction to Article 44 on the PL/EE/HR model,
which is the real analogue of the government-formation rule; (b) for
appointments, keep the falling threshold but consider a devolution step in
place of an indefinite three fifths (for example, the nominating body's
first-ranked candidate takes office if no election succeeds within the period);
(c) rewrite the companion to say plainly that the threshold falls slightly and
why dissolution was not chosen.

**2. Evidence-based policy. — T (small) and D**
Peer texts go further than expected:

- France 37-1: "Statutes and regulations may contain provisions enacted on an
  experimental basis for limited purposes and duration." France 72 allows local
  authorities to derogate experimentally.
- Switzerland 170: "The Federal Assembly shall ensure that federal measures are
  evaluated with regard to their effectiveness." Switzerland 65: the
  Confederation compiles statistics and may harmonise official registers "to
  reduce the cost of compiling data".
- France 24 and 47-2: Parliament "shall assess public policies"; the Cour des
  Comptes assists and informs citizens through public reports.
- Sweden IG 4:8 (committees follow up and evaluate decisions) and 7:2 (the
  Government must obtain the necessary information and opinions before
  deciding).
- Germany 91d: comparative performance studies of administrations, published.
- Portugal 35(3) and 41(3): data rules give way for "statistical data that
  cannot be individually identified".

None of these creates a veto point, which answers the worry about paperwork
and pretextual litigation: they are duties of Parliament and its auditor, not
conditions of validity. Suggestion: an experimentation clause (FR 37-1) in
Article 42 or 58; an evaluation duty placed on the National Assembly and the
State Audit Office (CH 170, FR 47-2), which gives Article 83 a second purpose;
and a statistics-and-research sentence in Article 12 with safeguards set by law
(PT 35(3), CH 65). A fiscal council or cost-benefit review should not be constitutionalised; neither is proposed a fiscal council or
cost-benefit review.

**3. State capacity. — D**
The peer vocabulary exists and is old: Italy 97 ("efficiency and impartiality
of administration"), Spain 103(1) and 31(2) ("criteria of efficiency and
economy"), Austria 51(8), Poland's preamble ("diligence and efficiency in the
work of public bodies"), Hungary 2011 XXVI. Article 59 has legality,
impartiality and merit. Adding "effectively" on the IT 97 model costs three
words. The stronger state-capacity provision is note 23: a government that can
act without a statute for each step, within limits.

**4. The oath scenario; likely abuses. — T**
Agreed. Article 48(6) spends 95 words on a Parliament that elects a President
and then refuses to hear the oath. Croatia 95 solves the whole problem in a
line: the President takes the oath before the President of the Constitutional
Court. Either adopt that as the ordinary rule or drop the fallback. Remove the
item from the companion.

The wider point needs a rule, proposed as Gate 3 in §7. Applied to the present
text it would shorten Articles 42, 48, 54, 57 and 91 and would promote things
the draft ignores: party and campaign finance, government by decree, conflicts
of interest of members, the reach of immunity.

One item is the reverse case. Article 39(3) requires five sixths of those
voting to lift immunity, copied from Sweden and Finland. There, consent is
routine. In Hungary, any party with a sixth of the votes could shield its own
members from prosecution, which is a lower bar to impunity than today's rule.
A top-ranked peer was followed without the abuse filter.

**5. Agency, loyalty, expats, punishment, disability, parents. — mixed**

- *The self.* Peers stop at "free development of personality": DE 2(1), ES
  10(1), PT 26(1), BG 4(2). Nothing on free will or moral psychology appears in
  any of the thirty texts. **D**.
- *Structural causes and personal responsibility.* Both sides have classic
  peer formulas. Italy 3 and Spain 9(2) oblige the State to "remove the
  obstacles" that constrain freedom and equality. Switzerland 6: "All
  individuals shall take responsibility for themselves and shall, according to
  their abilities, contribute to achieving the tasks of the state and society."
  A paired clause would say more in two sentences than a paragraph of theory.
  **D**.
- *Paternalism.* The draft has a real gap here. Article 24(1) allows a limit
  "in pursuit of a legitimate aim recognized by this Constitution", and the
  Constitution lists no aims. Poland 31(3) lists them (security, public order,
  environment, health, public morals, the rights of others). For treatment,
  Italy 32, Slovenia 51 and Bulgaria 52(4) say no one may be compelled except
  by law. **T**: name the aims in 24(1); add the IT 32 sentence to Article 26,
  which also settles vaccination.
- *Loyalty.* Article 36(1) says every person in Hungary "owes loyalty"
  ("hűséggel tartozik"). In peers loyalty is a citizen's duty (IE 9(3), PL 82,
  IT 54, RO 54) and everyone else's duty is to observe the law. A tourist does
  not owe fidelity. **T**: "Everyone in Hungary shall observe this Constitution
  and the laws."
- *Expats, visitors, dual citizens.* Left to law by Articles 6, 22, 24(4) and
  33–34, as in most peers. The live Hungarian question is the unequal voting
  methods of citizens abroad; Article 75's "equal" already bears on it. **D**.
- *Punishment.* Italy 27 and Spain 25(2) state re-education and reintegration
  as the aim. No other peer does. It would implicitly end life sentences
  without review. **D**.
- *Disability.* See note 9.
- *Parents and children.* The draft has best interests (30) but not the child's
  voice. FI 6, BE 22bis, NO 104 and PL 48(1) all tie it to maturity. **T**.

**6. Health; school choice and vaccination. — T**
The draft promises "a health-care system accessible to all". Peers that share
the owner's concern about promises word it three ways:

- *Scope set by statute.* Poland 68(2): equal access to publicly financed care
  irrespective of means; "the conditions for, and scope of, the provision of
  services shall be established by statute". Slovenia 51: "under conditions
  provided by law". Finland 19: "adequate" services "as provided in more detail
  by an Act".
- *An objective, not a claim.* Switzerland 41(1)(b) with 41(4): "No direct
  right to state benefits may be established on the basis of these social
  objectives." Ireland 45: directive principles "shall not be cognisable by any
  Court". Spain 53(3): invocable only through implementing laws.
- *A minimal duty.* Netherlands 22(1): the authorities "shall take steps to
  promote the health of the population".

Einav and Finkelstein propose automatic basic coverage for everyone, free at
the point of care, within a fixed public budget, with "an option to purchase
supplemental coverage", and with "basic" reassessed as budgets and technology
change. That maps onto the first model: guarantee access to a basic package
whose scope the law sets and revises, and say that the guarantee does not
exclude additional private provision.

The larger choice is structural and affects notes 21, 22, 24 and 25 too. Part
III mixes enforceable rights with open-ended promises. Splitting it into
"rights" and "objectives of the State", with a Swiss 41(4) or Spanish 53(3)
clause on the second group, is how careful peers make only the promises they
can keep. **D**, because it reorganises a Part.

Schooling: Article 25 is silent on both sides of the tension. Peers state both:
parents' choice and the freedom to found schools, under State supervision and a
compulsory minimum (PL 48(1); DE 7, PL 70 and IE 42 **[memory]**).
**T**.

**7. Higher education; affirmative action; continuity of the State. — T / D**
"Access to higher education rests on ability" reads as a selectivity mandate.
Peers phrase it as equal opportunity conditioned on ability and regardless of
means:

- Norway 109: "equal opportunities to higher education on the basis of
  qualifications".
- Finland 16: equal opportunity "in accordance with their ability and special
  needs… without being prevented by economic hardship".
- Malta 11: "Capable and deserving students, even if without financial
  resources, are entitled to attain the highest grades of education." Italy 34
  has the same formula **[memory]**.
- Slovakia 42(2): "depending on their abilities and society's resources".

**T**: adopt the NO/FI form. It binds public provision, leaves private
institutions alone, and does not forbid outreach.

On affirmative action the draft is silent except for sex (8(3)). A general
equal-opportunity clause was in the 1989 text **[memory]** and has peers
(IT 3, ES 9(2), CH 2(3)). Without it, a court could read 8(2) as banning
targeted programmes. **D**.

On continuity: no peer settles historical succession in operative text. Those
that speak of it do so in preambles (Croatia at length, Estonia, Latvia, the
Czech Republic). The draft's preamble already claims a thousand years of
statehood and renews 1989–90, and stops there, which should be kept. One legal
sentence would help in Article 99: entry into force does not affect the
State's existing rights, obligations or treaties. **T** (small).

**8. "A szociális biztonság rendszere." — T**
It is a calque of EU usage ("szociális biztonsági rendszerek"). The 1989 text
said the right is realised "a társadalombiztosítás útján és a szociális
intézmények rendszerével" **[memory]**. Also, the title announces a right and
the body grants none. Suggested: "(1) Mindenkinek joga van a szociális
biztonsághoz. Az állam ezt a társadalombiztosítással és a szociális ellátások
rendszerével biztosítja."

**9. Article 31(2). — T**
"Conditions appropriate to their dignity" has no object. The EU Charter gives
the content: independence, social and occupational integration, participation
(Article 26); for the elderly, a life of dignity and independence (Article 25).
Austria 7(1) adds equal treatment "in all spheres of everyday life" **[memory]**.
Split the article in two and replace 31(2) with accessibility and reasonable
accommodation, set out in law.

**10. Article 54(5), "nyugszik". — T**
It is correct legal Hungarian for a limitation period and odd anywhere else.
Suggested: "a kormányalakítási határidő addig nem telik, amíg…" and "a
feloszlatás kötelezettsége szünetel".

**11. Article 64(1). — T**
"Érvényesíti az Állam büntetőigényét" comes from the 2011 text. Plainer: "Az
ügyészség a közvádló: üldözi a bűncselekményeket, és képviseli a vádat a
bíróság előtt." Article 64(6) ("csak a törvénynek alávetve") needs the same
treatment: "Az ügyészség csak a törvénynek van alárendelve."

**12. Article 76 under full proportional representation. — T**
The note reads it correctly. 76(2)–(3) presuppose constituencies, while 38(2) allows a
single national list. Fix: "Where the electoral system uses constituencies,
their boundaries are drawn by…". The equality rule in 76(3) should also cover
the apportionment of seats among multi-member districts.

**13. Local referendums. — T**
Article 77 is national only. Article 91(4) postpones local referendums that no
article creates. Add one sentence to Article 71 (PL 170, SK 67(1), HR 128, BE
41; Hungary 1989 and 2011).

**14. Article 72 and "település". — T**
Two separate problems. The Hungarian word is wrong: "település" is a
settlement, and both baseline texts say "a főváros, a megyék, a városok és a
községek" **[memory]**. And the English "municipality" hides a choice the draft
has not made. Slovenia 139 makes it openly: "The territory of a municipality
comprises a settlement or several settlements bound together by the common
needs and interests of the residents." Poland 164 and the Czech Republic 99 name
a basic unit without tying it to a settlement. Suggested: name the local
government as the unit ("települési önkormányzat"), allow it to cover one or
several settlements, and require consultation for mergers (already in 73(2)).

**15. A single residence? — N**
The draft requires none; Article 17 only guarantees free choice. One peer does
constitutionalise it: Austria 6(3) defines the principal domicile as the place
where a person has set up "the centre of his relations of life", and goes on to
regulate the case of several domiciles. Leave to law.

**16 and 28. Unions without a counterweight; chambers and licensing. — T**
The draft constitutionalises collective bargaining (27(4)) and
self-regulating bar associations (65), and says nothing for competition or
consumers. Both Hungarian baselines did. Peers:

- Hungary 2011 M(2): "ensure the conditions for fair economic competition, act
  against any abuse of a dominant position, and defend the rights of
  consumers".
- Slovakia 55(2), Lithuania 46, Croatia 49, Bulgaria 19(2), Spain 51, Poland 76.
- Switzerland 94(4): measures "designed to restrain competition shall be
  permitted only if they are provided for in the Federal Constitution".
- Poland 22: limits on economic activity "only by means of statute and only for
  important public reasons".
- Poland 17(1): professional self-government only by statute and "for the
  purpose of protecting the public interest".
- Portugal 46(3), Lithuania 35, Cyprus 21(2): no one may be compelled to belong
  to an association.

Suggested: a competition-and-consumers paragraph in Article 19 (HU M(2) with PL
22); a public-interest condition on professional self-regulation in Article 65
(PL 17); the negative freedom in Article 16.

**17. Detail in 83(5)–(6), none for the central bank. — T**
The asymmetry is real. The Audit Office gets 131 words on holdover; the
Governor's appointment is not mentioned, while peers state it (Slovenia 152,
Lithuania 126). The Prosecutor General and the Election Commission are equally
bare. Suggested: one new article, "Independent constitutional offices", with
the common rules once (fixed non-renewable term, removal only by the stated
procedure, holdover, the anti-deadlock rule), applied by reference in 63, 64,
67, 76, 82, 83 and 84. The four existing blocks total 483 words; one shared
article would need about 130, and it closes the gap.

**18. Article 82 and the euro. — N, with one optional sentence**
Already compatible. The draft names neither the forint nor an exclusive right of
issue; those are what force amendments elsewhere (Poland 227, and Hungary 2011
Article K **[memory]**). Germany 88 shows the optional addition: powers "may be
transferred to the European Central Bank".

**19. Territory, the nation, and digital matters. — D / T (one word)**
Defining the people by citizenship (Article 2) is standard. On territory, peers
define procedure, not geography: Finland 4 ("The national borders cannot be
altered without the consent of the Parliament"), the Czech Republic 11 ("only by
constitutional act"), Croatia 8. Estonia 122 and Latvia 3 refer to treaties. A
Finnish-style sentence would be the quietest possible answer to territorial
nostalgia. **D**.

Digital: silence is still the norm. Greece 5A (a right to participate in the
information society) and Portugal 35 (computers) are the exceptions; Germany
91c concerns administrative IT **[memory]**. The draft's Article 12 is
sufficient. One fix: Article 11 protects "correspondence" ("levelezés"); the EU
Charter says "communications" and Hungary's 2011 text "kapcsolattartás"
**[memory]**. **T**.

**20. Epistemic practice. — T**
Four peer-anchored pieces, and the best one is Hungarian:

- "The State shall have no right to decide on questions of scientific truth;
  only scientists shall have the right to evaluate scientific research"
  (Hungary 2011 X(2), from the 1989 text). The draft dropped it from 25(4).
- All judgments state their reasons: Italy 111, Spain 120(3), Netherlands 121.
  The draft requires reasons only in criminal cases.
- Unlawfully obtained evidence is inadmissible: Croatia 29, Portugal 32(8).
- Policy evaluation, as in note 2.

**21. Spillovers and zoning. — T / D**
Three peers compensate regulatory takings, which is the case of land bought
before a restriction:

- Switzerland 26(2): "any restriction on ownership that is equivalent to
  compulsory purchase shall be compensated in full".
- Netherlands 14(3): compensation where the authority "restricts the exercise of
  the owner's rights".
- Sweden 2:15: where "on-going land use… is substantially impaired".

**T**: add the Swiss sentence to Article 18. On the supply side no peer writes a
pro-building rule. The nearest is Finland 19(4): promote "the right of everyone
to housing and the opportunity to arrange their own housing". Note that Article
73(1) gives "planning" to local government, and its wording leaves unclear
whether "within the limits of law" governs planning; make it plain that it does.

**22 and 24. Infrastructure, culture, public goods. — D**
Nothing in the draft creates a right to roads or museums, and nothing forbids
providing them. A unitary State needs no enumerated power to spend; it needs a
statute, a budget, and respect for rights and EU State-aid law. Peers that want
the expectation stated use objectives: Germany 87f(1) ("adequate and appropriate
postal and telecommunications services throughout the federal territory") and
87e(4), Switzerland 92 and 81a **[wording from memory]**, Italy 117(m) ("basic level of benefits…
throughout the national territory"), Sweden 1:2 for culture. This is the same
structural question as note 6.

**23. What "executive" means. — T**
The thinnest part of the draft relative to peers, and tied to a likely abuse:
the emergency-decree practice that began in 2020. Peers:

- Residual competence: Finland 65, Poland 146(2), Hungary 2011 15(1).
- Legality: Austria 18(1), "The entire public administration shall be based on
  law."
- Limits on delegation: Germany 80(1), "The content, purpose and scope of the
  authority conferred shall be specified in the law."
- No dispensing power: Belgium 108, regulations "without ever having the power
  either to suspend the laws themselves or to grant dispensation from their
  execution".

Suggested Article 58: the Government does what is not assigned elsewhere; it
acts on the basis of law; a law that authorises regulations states their
content, purpose and scope; a regulation can neither suspend a law nor exempt
anyone from it. This gives capacity and constraint together.

**25. Sport. — N**
Where peers mention it, the stated reason is health and education: Spain 43(3),
Poland 68(5), Lithuania 53. Silence permits policy and mandates nothing.

**26. Personal bankruptcy. — T (one sentence)**
Peers are silent on insolvency. The one relevant principle is that no one loses
liberty for inability to meet a contractual obligation (Slovakia 17(2), Estonia
20, Czech Charter 8(2); ECHR Protocol 4). Add to Article 10.

**27. Legal persons and corporate tax. — T**
Hungary 2011 I(4) and Estonia 9 extend rights and duties to legal persons where
their nature allows. Add to Article 24. There is also an inconsistency:
Article 36(2) puts the duty to share public burdens on "citizens", Article 79(2)
on "every person". The first would exempt foreign residents and companies. Align
on "everyone".

**29. Per-capita welfare or national greatness. — D**
Where peers state the purpose of the State, they state it per person. Sweden
1:2: "The personal, economic and cultural welfare of the individual shall be
fundamental aims of public activity." Poland 1 calls the Republic "the common
good of all its citizens"; Switzerland 2 speaks of common welfare **[memory
apart from 2(3)]**. An explicit population aim is rare: Hungary 2011 L(2)
("encourage the commitment to have children") and a line in Austria's
competence list. Estonia and Latvia state preservation of the nation in their
preambles **[memory]**. The draft's Article 1 rests the State on individual dignity but never
says what public power is for. A Swedish-style sentence would settle the
question without argument, and pairs naturally with the border clause in note
19.

---

## 6. The website

### 6.1 Assessment

This audit applied the `/code-modernization` assessment rubric inline. It did not create
its `legacy/` and `analysis/` folders in a public repository for a
2,400-line site, and ran no sub-agents. For the full guided flow:
`/code-modernization:modernize site --source site`.

| | |
|---|---|
| Size | 33 files, 2,410 lines of code (Astro 1,200; JS 472; TS 318; CSS 317). `scc` complexity 247. |
| Stack | Astro 7.3.2 static output, Node 24, Pagefind 1.5.2, no client framework. One Pages Function proxying to a private Worker (Turnstile, Email Routing, rate limit). |
| Tests | 17 Python, 11 CI-label, 14 Worker tests. No test of the rendered site. |
| Freshness | Astro 7.4.8 and Pagefind 1.6.0 are available. `npm audit --omit=dev` reports 8 advisories (6 high), all in build-time packages. The README's "zero known vulnerabilities" dates from 15 September. |
| Recommended pattern | **Refactor**, not replatform. The stack is current. The debt is in content architecture and page structure. |

Structural debt, in order of value:

1. **Auxiliary pages are hand-written Astro files** (`reszvetel`, `modszertan`,
   both landing pages) that duplicate root Markdown. This is the opposite of the
   "easily editable texts" the owner asked for.
2. **One layout, three behaviours.** `Base.astro` takes `showTocToggle`,
   `langUnits` and `altPath`; the header changes from page to page. The contents
   spine exists only in the full reader.
3. **Both languages are rendered for all 102 units on the full reader.** The
   page is 354 KB (72 KB compressed) and carries 824 links and 104 buttons for
   101 articles.
4. **Three language controls** with two different behaviours, as the notes describe.
5. **Cross-references are plain text.** The data to link them already exists
   (`references_articles`, and `prose_references()` in
   `scripts/constitution_tools.py`).
6. **Sources link to a whole foreign constitution**, three of them to
   superseded versions, never to the cited article.
7. **Internal links lack the trailing slash** the site enforces, so the footer,
   the landing buttons and the breadcrumb each cost a 308 redirect.
8. **Local builds are unreliable**: `dist/` gathers "index 2.html" duplicates,
   which is what iCloud Drive does to a synced `Documents` folder. Local Node is
   26.5; `engines` requires 24.
9. **English is partial**: no English companion or participation page.

Documentation gaps: `ARCHITECTURE.md` still describes the feedback form as
unprovisioned while `HANDOFF.md` records it live; `CLAUDE.md` says 214 pages in
one place and 213 in another.

### 6.2 Live deployment

Read-only checks with `curl` and the `cf` CLI. Nothing was changed at the time of the audit; HANDOFF's
standing rule is that DNS and security changes need the owner.

| Finding | Evidence | Fix |
|---|---|---|
| **`www` is broken** | `https://www.amialkotmanyunk.hu/` returns 525. DNS has a proxied record; the Pages project lists only the apex as a custom domain. | Attach `www` to the project and add a redirect rule to the apex. Do this before any press mention. |
| HSTS is off | `strict-transport-security: max-age=0; includeSubDomains; preload` | After `www` works, raise in steps to one year. |
| No Content-Security-Policy | Absent from `public/_headers` | The site has one inline script, inline styles and no third parties except Turnstile on `/javaslat/`. Start in report-only. Astro has built-in CSP support that hashes its inline scripts and styles; confirm the option for 7.x before relying on it. Add `frame-ancestors 'none'` beside the existing `X-Frame-Options`. |
| Redirect on internal links | `/alkotmany` → 308 → `/alkotmany/` | Fix the hrefs (§6.1 item 7). |
| Second public host | `a-mi-alkotmanyunk.pages.dev` serves the same site | Redirect to the custom domain; canonical tags already point there. |
| Preview environment has no variables | Production has `NODE_VERSION`; preview has none | Confirm previews pick up `site/.nvmrc`; set the variable if not. |
| Build advisories | 8 in `npm audit` | `npm audit fix`, move to Astro 7.4.x, rebuild in CI. |

Production deploys from GitHub on push to `main`; the live build is commit
`429b543` of 26 October.

**Pages or Workers.** Cloudflare now recommends Workers with static assets for
new sites and says to leave working Pages projects alone during unrelated
maintenance. Recommendation: keep Pages for this round. A later move would let one
Worker serve the files and the feedback endpoint, removing the Function and the
service binding. It is optional and should be its own change.

### 6.3 Design direction

The owner-approved identity stays: warm paper, deep green, Literata and Inter,
the "mi" wordmark, typography carrying the dignity. The design system's third
rule already says "the apparatus whispers". The main scroll currently breaks it.

**One shell on every page.**

```
┌──────────────────────────────────────────────────────────────┐
│ ☰  a mi alkotmányunk          Keresés        Magyar | English │  one row, same everywhere
├───────────┬──────────────────────────────────────────────────┤
│ Tartalom  │                                                  │
│ (drawer;  │   page content                                   │
│ pinned on │                                                  │
│ wide      │                                                  │
│ screens)  │                                                  │
├───────────┴──────────────────────────────────────────────────┤
│ footer: the same five destinations, one honesty line, licence │
└──────────────────────────────────────────────────────────────┘
```

- The drawer holds site navigation on top and the table of contents below, on
  every page including the landing page and the article pages. It is closed by
  default on narrow screens and can be collapsed on wide ones.
- **One language control**: a link to the same page in the other language. The
  "Mind angolul" button goes. This also satisfies the owner's July rule that the header
  language control never disappears.

**The full text becomes quiet.** Each article shows its number, title and text
in the page's language, and one link: "Részletek" ("Details"). Sources, status,
the per-article language switch, "Önálló oldal" and all suggestion buttons leave
the scroll. That removes about 700 links and every button, and the second
language from the DOM.

**The article page carries the apparatus**, laid out with room:

```
7. cikk — Az emberi méltóság                       Szöveg: HU | EN

(1) Az emberi méltóság sérthetetlen. …

Honnan jön?            ← the comparison, the reason for two languages
  Németország 1. cikk   "Human dignity shall be inviolable. …"   tovább →
  Finnország 1. §       "…"                                      tovább →
  Mit vettünk át, és mit nem: …

Kapcsolódó cikkek · Változatok · Javaslat ehhez a cikkhez
```

- "Szöveg: HU | EN" swaps only this article's body, in place. Two-letter
  codes are preferable to flags: a flag stands for a country, English has no
  obvious one, and the design system rules out tricolour decoration.
- "Honnan jön?" replaces "Források". It shows the quoted peer provision
  (CC BY-NC, attributed, already covered by the footer licence line) and links
  to that article on Constitute, not to the top of a 30,000-word page. Until an
  entry is verified it is labelled "Lásd még".

**Cross-references become links without touching the Markdown.** A build-time
remark plugin recognises "43. cikk", "a 24. cikk (3) bekezdése", "88–91. cikk"
and "Article 43" and wraps them in links, in the constitution and in the
companion alike. On pointer devices a preview of the target article opens on
hover or focus. The Markdown stays plain, which resolves the tension the notes
describe.

Things the current chrome does that read as template: the small label above
every heading ("Nyilvános vitára szánt tervezet", "Közérthető kiadás"), strings
of items joined by mid-dots, and arrows appended to link text. Remove
the first and replace the others with ordinary lists and sentences.

### 6.4 Implementation plan

| Phase | Work | Check |
|---|---|---|
| **0. Hygiene** (no design change) | `www` and HSTS (with the owner's approval); trailing slashes; `npm audit fix` and Astro 7.4; current Constitute ids; README and ARCHITECTURE corrections; build only in CI. | `curl` checks in §6.2 all pass. |
| **1. Content as Markdown** | `tartalom/` folder; one generic page route; delete the hand-written copies; redirects from old URLs; `.github/CONTRIBUTING.md` stub. Stable article slugs untouched. | Every auxiliary page is edited in one `.md` file. |
| **2. One shell** | Single header, drawer and footer component used by all pages; one language link. | Same header on the five page types; keyboard and no-JS reading still work. |
| **3. Quiet reader, full article page** | "Részletek" link; apparatus moved; second language removed from the scroll. | One link and no button per article in the reading column; per-article switch works on the article page. |
| **4. Cross-reference links and previews** | Remark plugin plus tests against `check-cross-refs.py`; previews as progressive enhancement. | Every reference in text and companion resolves; none dangling. |
| **5. "Honnan jön?"** | Depends on the provenance rebuild in §7. Build-time data file of verified peer quotations. | Each article shows at least two verified models. |
| **6. Headers** | CSP report-only, then enforced; `frame-ancestors`. | No violations reported for two weeks. |
| **7. Optional** | English companion and participation pages; Workers migration. | — |

Phases 0–4 do not depend on any drafting decision and can start at once.

### Modern Web Guidance

Constraints taken from `modern-web-guidance` for the implementation:

- **`hovercard`**: the preview should use `interestfor` with `popover="hint"`
  on an ordinary link, so that unsupported browsers simply navigate.
  `popover="hint"` shipped in Chromium 151 and Firefox 153 (July 2026) and not
  in Safari; interest invokers are likewise of limited availability. The guide
  warns that the hint "must be something the user can afford to miss".
- **`scrollspy`**: CSS `scroll-target-group` with `:target-current` can replace
  the script, but support is limited and the existing `IntersectionObserver`
  remains the fallback; `aria-current` must still be set by script.
- **`content-first-noise-reduction`**: "show secondary content only when
  asked", one compact sticky bar, secondary UI in popovers and drawers.
- **`navigation-drawer`**: build the drawer on `<dialog>` or the Popover API
  with `inert` content behind it; both are widely available.
- **`improve-next-page-load-performance`**: speculation rules with `moderate`
  eagerness for the "Részletek" links; do not speculate every link.
- **`security`**: deploy `Content-Security-Policy-Report-Only` first; pair
  `frame-ancestors 'none'` with `X-Frame-Options: DENY`; raise HSTS `max-age`
  in steps.

---
