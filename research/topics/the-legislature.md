# The legislature — comparative research

*Session 05 of the PLAN.md research schedule. Covers Phase 3 of the Hungarian-constitution drafting plan: Art. 8 (Parliament structure and powers) and Art. 9 (Legislation and cardinal laws).*

---

## 1. Scope and method

### 1a. Research question

How do the peer constitutions identified in PLAN.md §2c organise their legislatures, and which of their mechanisms are most useful inputs for drafting Articles 8–9 of a new Hungarian constitution?

Two sub-questions carry particular weight:

- **Art. 8 (structure and powers).** How is the legislature composed, elected, organised, and supervised? What oversight tools does it have over the executive, and how is the legislator protected from reprisal?
- **Art. 9 (legislation and cardinal laws).** How is the hierarchy between ordinary law and super-majority / organic / constitutional law organised? Which countries have explicit lists of what may be entrenched, and which rely solely on an ordinary-law / constitutional-law binary? This is the watchlist item in PLAN.md §7 ("cardinal laws used to entrench ordinary policy") — the point at which Hungarian constitutional practice has deviated sharply from mainstream European models since 2011.

### 1b. Peer set

All 26 EU constitutions (PLAN.md ranks 1–26) plus five high-scoring non-EU democracies (Switzerland, Iceland, Norway, Japan, South Korea) — thirty-one constitutions in total. This covers every EU member, the three comparator Nordic non-EU states (Iceland, Norway, Switzerland), and two East-Asian parliamentary democracies (Japan, South Korea) kept for cross-cultural convergence checks.

### 1c. Method

For each of the thirty-one constitutions, the Constitute Project API was queried on twenty-one legislature-related topic keys: `housenum`, `lhselect`, `lhseats`, `lhterm`, `lhlead`, `uhselect`, `uhseats`, `uhterm`, `uhlead`, `divhouse`, `legini`, `legapp`, `legsupr`, `orglaw`, `legdiss`, `override`, `invexe`, `immunity`, `budget`, `commit`, `quorum`, `session`. Results were cleaned, deduplicated, and parsed locally; the extracted text is kept (outside the repo) at `/tmp/legislature-research/extracted/`.

Weighting of inputs follows PLAN.md §2: **ranks 1–26 (EU) always consulted and anchoring the draft**; ranks 27+ consulted when an EU source is silent or when the topic is a known strength of the non-EU source (e.g. Switzerland on direct-democracy integration, Norway on fixed-term legislatures, Japan on lower-house primacy).

---

## 2. Comparative matrix

| Constitution | Structure | Seats (lower / upper) | Term | Electoral system | Super-majority / organic-law regime | Notable feature |
|---|---|---|---|---|---|---|
| Ireland 1937 | bicameral | 160 Dáil / 60 Seanad | ≤ 5 y / 5 y | STV in Dáil, mixed STV/appointed in Seanad | **None** — only ordinary vs constitutional (constitutional amendments require referendum) | Money Bills exclusively in Dáil; Seanad may only delay (Art. 23) |
| Malta 1964 | unicameral | ≥ 65 | 5 y | STV | 2/3 for language; other reforms ordinary | STV like Ireland |
| Austria 1920/2013 | bicameral | 183 Nationalrat / ~61 Bundesrat | 5 y / variable (Länder term) | PR / Länder delegation | *Verfassungsgesetze* by 2/3 in Nationalrat (with quorum) | Strong federal structure; Bundesrat largely consultative |
| Germany 1949/2014 | bicameral | ~736 Bundestag / 69 Bundesrat | 4 y / variable (Länder term) | MMP / Land-government delegation | Constitutional laws by 2/3 in **both** chambers (Art. 79); distinguishes *Zustimmung* (consent) vs *Einspruch* (objection) laws | Constructive vote of no-confidence (Art. 67); mediation committee (Art. 77) |
| Luxembourg 1868 | unicameral | 60 | 5 y | PR | None | Grand-Ducal assent ceremonial |
| Finland 1999/2011 | unicameral | 200 | 4 y | PR (open list) | §73 procedure: 2/3 + abeyance over election; or 5/6 urgent | Grand Committee handles EU affairs; presidential veto overridable by simple majority |
| Slovenia 1991/2016 | quasi-bicameral | 90 Državni zbor / 40 Državni svet | 4 y / 5 y | PR | 2/3 for electoral law, referendum law, defence, regions | National Council is consultative |
| Slovakia 1992/2017 | unicameral | 150 | 4 y | PR | 3/5 for constitutional acts | Parliament described as "sole constitutional and legislative body" |
| Sweden 1974/2012 | unicameral | 349 | 4 y | PR with 4% national / 12% local threshold | Fundamental laws — two identical votes with intervening election | Constitution Committee scrutinises ministers; 5/6 threshold for immunity lift |
| Denmark 1953 | unicameral | 179 | 4 y | PR | None formally; §42: 1/3 of members can force a referendum on an adopted Bill | Minority-forced referendum is a unique check |
| Greece 1975/2008 | unicameral | 200–300 | 4 y | PR | 2/3 required for specific items (e.g. extraterritorial voting) | Scattered 3/5 quorums |
| Spain 1978/2011 | bicameral | 350 Congreso / 265 Senado | 4 y / 4 y | PR (D'Hondt) / mixed | **Organic laws** — absolute majority of Congreso for fundamental-rights implementation, Statutes of Autonomy, general electoral system, and other matters specified in the Constitution (Art. 81) | Constructive no-confidence (Art. 113) |
| Portugal 1976/2005 | unicameral | 230 | 4 y | PR | **Organic laws** — absolute majority; presidential veto override on organic laws requires 2/3 of members present + more than absolute majority | Constitutional Tribunal ex ante review |
| Poland 1997/2009 | bicameral | 460 Sejm / 100 Senat | 4 y / 4 y | PR / majoritarian at constituency level | None formally; constructive no-confidence for Cabinet | Sejm dominates; Senate a delay chamber |
| Netherlands 1814/2008 | bicameral | 150 Tweede Kamer / 75 Eerste Kamer | 4 y / 4 y | PR / indirect (provincial councils elect) | **None**; constitutional amendments use two-reading procedure with intervening dissolution | Right of *enquête* for both chambers (Art. 70) |
| Lithuania 1992/2019 | unicameral | 141 | 4 y | Mixed (parallel) | **Constitutional laws** — 3/5 to amend, list of constitutional laws established by 3/5 | Explicit constitutional-law list — an institutional innovation worth study |
| Estonia 1992/2015 | unicameral | 101 | 4 y | PR | None explicit | Compact; strong procedural chapter |
| Czech Republic 1993/2013 | bicameral | 200 PSP / 81 Senát | 4 y / 6 y (1/3 rotated every 2 y) | PR / two-round majority | **Constitutional acts** — 3/5 of all deputies AND 3/5 of present senators | Rotating Senate |
| Latvia 1922/2016 | unicameral | 100 | 4 y | PR | None | Short document; relies heavily on standing orders |
| Cyprus 1960/2013 | unicameral (bi-communal blocs) | 56 + 24 Greek + 24 Turkish | 5 y | Communal separate voting | Separate simple-majority per community for electoral, municipal, tax | Bi-communal veto entrenchment — frozen since 1963 |
| Croatia 1991/2013 | unicameral | ~151 | 4 y | PR | **Organic laws** — absolute majority for most; 2/3 for minority-rights laws (Art. 83) | Explicit labelled organic-law regime |
| Romania 1991/2003 | bicameral | ~330 Camera / 136 Senat | 4 y / 4 y | PR / PR | **Organic laws** — absolute majority of members in **each** chamber (Art. 76) | Mediation committee for inter-chamber disputes (German influence) |
| France 1958/2008 | bicameral | 577 Assemblée / 348 Sénat | 5 y / 6 y (half every 3) | Two-round majoritarian / indirect | **Institutional acts (*lois organiques*)** — absolute majority of Assemblée on final reading; ex-ante Constitutional Council review mandatory | Strong executive, weak parliament tradition |
| Italy 1947/2020 | bicameral | 400 Camera / 200 Senato | 5 y / 5 y | PR (reformed) / PR | **Constitutional laws** — 2/3 of each chamber in a second vote; failing that, simple majority plus confirmatory referendum available | Perfect bicameralism — both chambers equal |
| Bulgaria 1991/2015 | unicameral | 240 | 4 y | PR | 2/3 for treaties transferring sovereignty | Strong Constitutional Court; narrow entrenchment list |
| Belgium 1831/2014 | bicameral | 150 Chambre / 60 Sénat | 5 y / federal | PR / indirect | **Special laws** — 2/3 overall plus majority in each language group | Language-group veto is the major entrenchment |
| Switzerland 1848/2014 | bicameral (equal) | 200 Nationalrat / 46 Ständerat | 4 y / cantonal | PR / cantonal | Optional (50 000 sig.) and mandatory referenda on federal acts | Popular initiative; direct-democracy integration |
| Norway 1814/2016 | unicameral (since 2009) | 169 | 4 y **fixed, no dissolution** | PR (party list) | None at statutory level; constitutional amendment requires two successive Stortings + 2/3 | Cannot be dissolved — unique among parliamentary democracies |
| Iceland 1944/2013 | unicameral | 63 | 4 y | PR | 2/3 for electoral-district boundaries | Mixed electoral rules |
| Japan 1946 | bicameral | 465 Shūgiin / 248 Sangiin | 4 y / 6 y (half every 3) | Parallel mixed / parallel | None explicit | Lower-house primacy on budget, treaties, PM nomination |
| South Korea 1987 | unicameral | 300 | 4 y | Parallel mixed | None explicit | Strong executive; legislative oversight via inquiry |

*Seat counts for Germany's Bundestag and similar reflect the effective size at the most recent general election; constitutional floors are lower.*

---

## 3. Common patterns

### 3a. Unicameralism is the dominant model in the small-EU peer set

Of the twenty-six EU peers, fifteen are unicameral (Sweden, Denmark, Finland, Luxembourg, Malta, Slovakia, Greece, Portugal, Lithuania, Estonia, Latvia, Cyprus, Croatia, Bulgaria, plus quasi-unicameral Slovenia — its *Državni svet* is consultative). Eleven are bicameral (Ireland, Austria, Germany, Spain, Poland, Netherlands, Czech Republic, Romania, France, Italy, Belgium). Unicameral prevalence correlates with small population and unitary structure; bicameralism clusters with federal structure (Germany, Austria, Belgium) or with deliberate revisionist checks (Ireland's Seanad, Italy's near-identical chambers).

**Drafting implication:** Hungary is a mid-sized unitary state, and unicameralism is therefore the default. The 1989 and 2011 Hungarian texts both settled on unicameralism. Adopting a second chamber would require an institutional justification (e.g. representation of local self-government, diaspora, or functional interests) that the comparable unicameral peers (Finland, Portugal, Croatia, Bulgaria, Slovakia) have not found necessary.

### 3b. Four-year terms are standard

Four years is the term in nineteen of the thirty-one constitutions (including Hungary's own 1989 and 2011 texts). Five-year terms (Austria, Luxembourg, Malta, Italy, France, Belgium, Cyprus) are the main exception. Norway is alone in imposing a **fixed** four-year term with no possibility of early dissolution (Art. 71). Ireland uses an upper bound ("≤ 5 years").

**Drafting implication:** Four years preserves continuity with Hungarian practice and is the majority European norm; a five-year term is defensible but not supported by additional benefit in the data. Fixed terms (Norway) eliminate strategic dissolution but forfeit a useful escape valve — defer until Phase 4 (executive).

### 3c. Proportional representation is near-universal

All but four peer constitutions use some form of proportional representation for the primary chamber. Ireland and Malta use STV; France uses two-round majoritarian; Lithuania, Japan, and South Korea use parallel mixed systems. Germany's MMP combines the two logics. Thresholds vary: Sweden's 4% national / 12% constituency floor is explicit in the constitution (Art. 7 of IG Ch. 3). Most countries leave the threshold to ordinary electoral law.

**Drafting implication:** Preserve PR as the baseline. The 2011 Hungarian electoral law's shift to a strongly majoritarian PR mix ("compensatory seat loss" and parallel winner-take-all components) departs from EU norms; the draft should constitutionalise a PR floor, not merely leave it to statute.

### 3d. Legislative initiative is shared between executive and legislators

In every surveyed constitution, both the government/cabinet and individual legislators can initiate bills. Many add a third path — committee initiative (Sweden Riksdag Act Ch. 3 Art. 7; Finland §70 limited to government bills and member motions; Italy and Germany admit popular-initiative bills under conditions). Germany adds the Bundesrat as a third initiator (Art. 76). No serious democracy restricts initiation to the executive.

### 3e. Executive-prepared, legislature-approved budgets

All surveyed constitutions follow the same pattern: the government submits a draft budget within a statutorily prescribed window (Sweden: 20 September, Finland: "well in advance of the next budgetary year", Germany: Art. 110, Netherlands: Art. 105, Ireland: Art. 28.4), the legislature considers and amends it in a finance/budget committee, and adopts a final annual budget. Several include fall-back rules if no budget is passed in time (Sweden IG Ch. 9 Art. 5; Germany Art. 111; Finland §83; Romania Art. 138 — previous-year budget rolls forward). Germany (Art. 113) requires government consent for parliamentary amendments that increase expenditure or reduce revenue — a strong fiscal-discipline lever. Germany's Art. 109/115 further constitutionalises the *Schuldenbremse* (0.35% GDP structural deficit ceiling).

**Drafting implication:** Keep the executive-prepared / legislature-approved model (this is the Hungarian baseline too). Consider whether to constitutionalise Germany-style fiscal rules; treat as Phase 4 material if adopted.

### 3f. Parliamentary oversight of the executive converges on the same toolkit

Across the peer set, parliaments have:

1. **A right to information** from ministers (Netherlands Art. 68, Finland §47, Sweden Ch. 13, Germany Art. 43, Portugal Art. 156).
2. **Interpellations and questions**, with a stipulated reply window (Finland: 15 days §43; Sweden: 2 weeks Riksdag Act Ch. 6).
3. **Committees of inquiry** with subpoena-like powers (Germany Art. 44, mandatory on motion of one quarter of members; Netherlands Art. 70 — *enquête*; Portugal Art. 156; most EU constitutions have an equivalent).
4. **Confidence mechanisms** — simple majority no-confidence in Denmark, Finland, Sweden (Ch. 13 Art. 4, majority of all members), and Norway; **constructive** no-confidence in Germany (Art. 67), Spain (Art. 113), Poland, Slovenia, Belgium.
5. **Specialised scrutiny organs** — Sweden's Committee on the Constitution (unique in Europe: it reviews ministers' performance and publishes findings, IG Ch. 13 Arts. 1–2) and Finland's Constitutional Law Committee (ex-ante constitutional review of legislation, §35).

**Drafting implication:** Art. 8 should include all five mechanisms. Sweden's constitution committee is a distinctive model worth adapting — it combines the Finnish ex-ante function with an active "examination of ministerial conduct" role that Hungarian constitutional practice lacks.

### 3g. Parliamentary immunity with chamber-consent exception

The baseline is: absolute immunity for votes and speech in the chamber; immunity from arrest and prosecution for other offences, subject to chamber authorisation. This appears almost verbatim in Netherlands Art. 71, Germany Art. 46, Ireland Art. 15, Portugal Art. 157, Romania Art. 72, Belgium and others. Three divergences are notable:

- **Sweden** (IG Ch. 4 Art. 12): the threshold to lift immunity is **5/6 of those voting** — the highest in the surveyed set. A strong safeguard against politicised prosecution.
- **Finland** (§30): likewise 5/6 of votes to waive speech-immunity.
- **Germany** (Art. 46): defamatory insults are explicitly excluded from speech immunity.

**Drafting implication:** Art. 8 should entrench speech immunity and arrest immunity subject to chamber consent. A 2/3 or 5/6 threshold for lifting is a direct abuse-resistance measure — the Hungarian 2011 text's simple-majority threshold is weaker than the norm.

### 3h. Quorum rules are minimal in text, specific in standing orders

Explicit constitutional quorums: Netherlands Art. 67 ("more than half of the members"), Germany's definition of "majority of members" (Art. 121), France (absolute majority of votes cast requirements for organic laws, Art. 46). Ireland and Sweden leave quorum entirely to standing orders. The norm is to require majority-present for valid deliberation and to set higher thresholds for specific categories of decision, not to over-constitutionalise procedure.

---

## 4. Notable divergences

### 4a. Germany — the Bundesrat double-track and the mediation committee

Germany's Basic Law distinguishes **consent laws** (*Zustimmungsgesetze*) — those affecting Land interests, which require Bundesrat approval — from **objection laws** (*Einspruchsgesetze*), on which the Bundesrat can only raise a suspensive objection overridable by the Bundestag (Art. 77). A mediation committee (*Vermittlungsausschuss*, Art. 77(2)) of members from both chambers negotiates disputed text. This is the most sophisticated inter-chamber mechanism in the peer set and has been imitated by Romania (Art. 76's mediation committee).

Only relevant for Hungary if a bicameral design is adopted; noted here for completeness.

### 4b. Finland — the §73 abeyance procedure

Finland's Constitution Act §73 is unique: a proposed constitutional amendment is **left in abeyance** after a two-reading majority vote until the next session following a parliamentary election; it is then confirmed in one reading with a 2/3 majority. Alternatively, the amendment can be declared urgent by 5/6 majority and passed in the current Parliament by 2/3. This combines a **cooling-off period** with a **supermajority**, providing both deliberative delay and majoritarian consent, without requiring a referendum.

This is a strong candidate for the Hungarian amendment clause (Phase 7) but also informs Art. 9: Finland does not use the abeyance mechanism for ordinary "cardinal laws" — it is reserved for the constitution itself.

### 4c. Sweden — the fundamental-laws procedure and the Constitution Committee

Sweden distinguishes **fundamental laws** (Instrument of Government, Act of Succession, Freedom of the Press Act, Fundamental Law on Freedom of Expression, Riksdag Act) from ordinary laws. Fundamental laws are amended by **two identical votes with an intervening general election** — a procedural rather than super-majoritarian hurdle. For oversight, the **Committee on the Constitution** (Konstitutionsutskottet, IG Ch. 13) has a standing mandate to examine ministers' performance of their official duties and to report annually. The bar for lifting member immunity (5/6) and the absence of an ordinary-law 2/3 category together produce a constitutional system whose entrenchment is **primarily procedural**, not super-majoritarian.

### 4d. Ireland — Money Bills and the Seanad delay

Ireland is the clearest example of **lower-house primacy**. Money Bills (Art. 22) can originate only in the Dáil, and the Seanad cannot amend them — it can only recommend changes and must return them within 21 days. The Chairman of the Dáil certifies whether a Bill is a Money Bill; that certificate is final and conclusive, subject only to a Committee of Privileges procedure. On non-money Bills, the Seanad has a 90-day delay power (Art. 23); after the delay lapses, the Dáil can pass the Bill by resolution. Japan's Constitution (Arts. 59, 60) adopts a similar lower-house primacy for budget and treaties.

### 4e. Netherlands — dual enquête and ceremonial royal assent

The Dutch *enquête* (Art. 70) is a joint or separate right of inquiry for both chambers, regulated by ordinary Act of Parliament. Executive members must testify unless the information conflicts with "the interests of the State" (Art. 68). The royal assent step in Art. 87 is ceremonial — the King "ratifies" but cannot withhold consent, mirroring the Swedish Regent's role.

### 4f. Denmark §42 — the minority-forced referendum

Denmark's §42 allows one-third of Folketing members to force a Bill adopted by the majority to be submitted to a referendum (excluding money, tax, budget, and a few other categories). No other EU constitution gives the minority this direct route. It is a strong counter-majoritarian tool — useful context for PLAN.md §7's concerns about simple-majority weaponisation.

### 4g. Switzerland — optional referendum on federal acts

Every federal law can be made subject to a referendum if 50 000 citizens or eight cantons demand it within 100 days of publication (Art. 141). Certain laws (urgent laws lasting over one year) must go to referendum. This is a structural check entirely outside the legislative chamber. Switzerland is non-EU and its direct-democracy integration does not have an obvious EU analogue; Liechtenstein and Italy's abrogative referendum are the closest parallels.

### 4h. Norway — the fixed-term Storting

Norway's Grunnloven (Art. 71) makes the Storting's four-year term inviolable: it cannot be dissolved before the term ends, even on loss of confidence. Instead, government must resign and the Storting chooses a new one. This is the cleanest institutional expression of legislative supremacy in the peer set and eliminates strategic dissolution entirely. Unique among parliamentary democracies since 2009 when bicameralism was abolished.

### 4i. Italy — perfect bicameralism + referendum route for constitutional laws

Italian constitutional laws (Art. 138) require 2/3 of each chamber on a second reading. If only absolute majority is achieved, a confirmatory referendum is available on petition of 500 000 voters, five regional councils, or 1/5 of either chamber's members — this is how the 2016 Renzi reform was rejected. Both chambers have identical powers, including vote of confidence — structurally fragile, which is why most reform proposals since 2001 have targeted the Senato's role.

---

## 5. The cardinal-law question (Art. 9 centerpiece)

This is the single most important comparative question for the Hungarian draft. PLAN.md §7 identifies it explicitly: "PM dominance; cardinal laws used to entrench ordinary policy."

### 5a. Three distinct regimes in the peer set

The peer constitutions fall into three clusters:

#### Cluster A — no organic/cardinal-law concept (ordinary vs constitutional binary only)

**Germany, Netherlands, Denmark, Sweden, Ireland, Luxembourg, Latvia, Estonia, Bulgaria (mostly), Poland, Belgium (at federal level apart from language laws), Norway, Iceland.**

These constitutions know only two categories:

1. **Ordinary law** (`einfaches Gesetz`, `loi ordinaire`, *közönséges törvény*), passed by simple majority.
2. **Constitutional law** (*Grundgesetz* amendment in Germany, *Grondwetsherziening* in the Netherlands, amendment of the *Grunnlov* in Norway), passed by a special procedure — usually 2/3 or a double-vote-with-intervening-election.

There is **no intermediate super-majority category** available to entrench policy choices. If the majority wants a policy to last, it must either amend the constitution or rely on ordinary legislation that future majorities can undo.

Germany is the cleanest example: Art. 79 requires 2/3 of the Bundestag AND 2/3 of the Bundesrat for any amendment of the Basic Law. Below that threshold, everything is ordinary law. The *Ewigkeitsklausel* of Art. 79(3) entrenches human dignity, the democratic and federal structure, the rule of law, and the basic-rights architecture against any amendment — even a 2/3 + 2/3 amendment cannot touch them.

This approach **respects the majority principle as the default**, while making the genuinely fundamental commitments irremovable and the constitutional architecture meaningfully stable. Ordinary policy is kept democratically contestable.

#### Cluster B — explicit organic-law regime (absolute majority of members / parallel structures)

**Spain, France, Portugal, Romania, Croatia.**

These constitutions create a third category:

- **Spain Art. 81**: organic laws are those "relating to the implementation of fundamental rights and public freedoms, those approving the Statutes of Autonomy and the general electoral system and other laws provided for in the Constitution". They require **absolute majority of the Congreso** (not of both chambers, not a super-majority). The Constitution itself lists the topics that must be organic.
- **France Art. 46**: *lois organiques* are those specifically designated as such by the Constitution; they require absolute majority of the Assemblée nationale on final reading and must be reviewed by the Constitutional Council before promulgation.
- **Portugal Art. 168**: organic laws require absolute majority of all members "in full exercise of their office"; presidential-veto override on an organic law requires **2/3 of members present AND more than an absolute majority of all members** (Art. 136). Portugal's approach is strong but narrow — the topics that require organic-law treatment are enumerated by the Constitution.
- **Romania Art. 76**: organic laws are approved by "majority vote of the members of each Chamber" (i.e. absolute majority of each of Camera Deputaților and Senat); ordinary laws by majority of members present. A mediation committee resolves inter-chamber disputes.
- **Croatia Art. 83**: *organski zakoni* elaborating constitutional rights, electoral system, and local-government organisation require absolute majority of all representatives; **2/3 of all representatives** for minority-rights laws.

The key feature of this cluster: the **topics that require organic-law treatment are exhaustively listed in the Constitution**. A government cannot unilaterally extend the organic-law category by simply passing an ordinary law and asserting it is organic.

#### Cluster C — explicit constitutional-laws list (Lithuania)

Lithuania alone (Art. 69) uses a three-tier structure: the Constitution, **constitutional laws** (*konstituciniai įstatymai*), and ordinary laws. The list of constitutional laws is itself set by a 3/5 majority of all members (Art. 69(3)). Amending a constitutional law requires a 3/5 majority of all members. This is the closest structural analogue to the Hungarian *sarkalatos törvény* ("cardinal law") concept.

The crucial difference: Lithuania's Constitution sets the **meta-rule** for which matters can become constitutional laws (and requires 3/5 even to add something to the list), whereas the Hungarian 2011 Fundamental Law allowed the original 2/3 majority to designate wide-ranging areas (family policy, church recognition, tax code, pensions, electoral districts, local government, media regulation, etc.) as cardinal, locking them against future democratic change. Lithuania has resisted comparable expansion; its constitutional-law list as of 2024 remains short.

#### Cluster D — topic-specific super-majorities without an "organic law" label

**Italy, Czech Republic, Slovakia, Slovenia, Greece, Austria, Malta, Bulgaria, Belgium (language laws), Iceland.**

These constitutions require super-majorities for specific topics listed in the Constitution, without using an "organic law" umbrella term:

- **Italy**: constitutional laws (Art. 138) — 2/3 of each chamber.
- **Czech Republic**: constitutional acts — 3/5 of all deputies AND 3/5 of present senators (Art. 39).
- **Slovakia**: 3/5 for constitutional acts (Art. 84).
- **Slovenia** (Art. 90): 2/3 of deputies present for electoral, referendum, defence, regional matters.
- **Greece**: 2/3 for extraterritorial voting, 3/5 for specific institutional questions.
- **Austria** (Art. 44): *Verfassungsgesetze* by 2/3 in the Nationalrat; certain federalism changes also need Bundesrat consent.
- **Malta**: 2/3 for language-of-legislation changes.
- **Bulgaria** (Art. 85): 2/3 for treaties transferring sovereignty.
- **Belgium**: special laws require 2/3 overall plus majority in each language group.

This is functionally similar to Cluster B, but without labelling the category. The effect is the same: the Constitution fixes which topics carry super-majority protection, and no ordinary majority can extend that list.

### 5b. What all three non-Hungarian regimes share

Whether the peer constitution calls them "organic laws", "constitutional laws", or just "laws adopted by 2/3 majority", the following principles hold almost universally:

1. **The list of topics requiring super-majority protection is fixed in the Constitution itself.** A simple majority, a super-majority, or a government cannot unilaterally extend the list. Adding a new area to the entrenched category requires a constitutional amendment.
2. **The scope is narrow.** The entrenched topics are typically: fundamental-rights implementation, electoral system / constitutional-court organisation, status of regions or language communities, and a small list of institutional-design questions. Policy areas (taxation, welfare, education curricula, family law, media regulation) are **not** entrenched.
3. **The super-majority threshold is absolute majority of members, or 3/5 at most — rarely 2/3.** 2/3 is reserved for constitutional amendment itself, not for intermediate "cardinal" laws. Portugal's 2/3 + absolute-majority rule for the veto override on organic laws is the highest routine threshold in the peer set.
4. **Organic/constitutional laws typically receive automatic or elective ex-ante constitutional review** (France: mandatory by the Constitutional Council; Portugal: available; Italy: available via referendum route).

### 5c. How the Hungarian 2011 cardinal-law regime diverges

The 2011 Fundamental Law's *sarkalatos törvény* ("cardinal law", 2/3 of members present) departs from every cluster above in three ways:

1. **The list of cardinal-law topics is wide and has grown.** It includes family policy, church recognition, national security, pensions, taxation components, media regulation, electoral districts, Constitutional Court procedure, judiciary organisation, public-media boards, central-bank governance, and more. This is orders of magnitude broader than any EU peer's organic-law list. Where Lithuania confines constitutional laws to a short, explicitly enumerated list, and Croatia limits organic laws to elaborations of enumerated rights, the 2011 Hungarian text allowed the original 2/3 majority to entrench a substantial share of ordinary-policy terrain.
2. **The threshold (2/3 present) is as high as any peer's *constitutional* threshold, but is applied to *ordinary* policy areas.** In Germany, a future parliament can change welfare, tax, or media policy by a simple majority. In Hungary, a future parliament cannot — it would need 2/3, which the parties entrenching the policy had but which their successors may not.
3. **There is no distinction between a cardinal law's "core" and its "implementation".** Spain confines organic-law treatment to the specific implementation of a fundamental right or the Statute of Autonomy itself, not to every downstream policy detail. Hungarian practice since 2011 has blurred the line, moving ordinary statutory matter into cardinal-law form at the discretion of the majority.

### 5d. Drafting implications for Art. 9

The draft should:

1. **Adopt the Cluster A (German) model as the default.** There should be exactly two categories: ordinary law (simple majority) and the Constitution itself (qualified amendment procedure — see Phase 7). Preserve EU-compatibility is not at issue here; Germany is the benchmark.
2. **If any third category is adopted**, it must:
   - Be labelled clearly (a term other than *sarkalatos törvény* may help separate it from the discredited 2011 usage).
   - Be confined to an **exhaustive list in the Constitution** (Lithuania / Spain / Croatia model), covering at most: electoral law, Constitutional Court organisation, judiciary organisation, status of autonomous bodies (ombudsman, public-media authority, central bank, state audit), and referendum law. This matches PLAN.md §7.
   - Use a threshold **no higher than absolute majority of all members** — not 2/3. This distinguishes the category from constitutional amendment itself while still providing a cross-majority check.
   - Explicitly provide that adding an area to the list requires a full constitutional amendment, not the super-majority itself.
3. **Prohibit entrenchment of policy matter** that does not go to the architecture of the democratic process. The draft can borrow Portugal Art. 168's listing technique (organic laws are enumerated) together with a negative clause: "No ordinary-policy area that is not listed in this Article may be placed under a reinforced-majority rule by Act of Parliament."
4. **Require ex-ante review of organic/cardinal laws by the Constitutional Court** (France / Portugal model) where such a third category is adopted.

---

## 6. Abuse-resistance observations

The following watchlist items from PLAN.md §7 are informed by the comparative record:

| Watchlist item | Comparative mechanism | Source |
|---|---|---|
| Cardinal laws entrenching ordinary policy | German ordinary-vs-constitutional binary; Lithuania's exhaustive constitutional-law list at 3/5 threshold | §5 above; Germany Art. 79; Lithuania Art. 69 |
| Dissolution as a coercive tool | Norway's no-dissolution rule; Finland §26 requires PM's reasoned proposal to the President; Sweden's one-extraordinary-election-per-three-months limit | Norway Art. 71; Finland §26; Sweden IG Ch. 3 Art. 11 |
| Politicised prosecution of legislators | Sweden's 5/6 immunity-waiver threshold; Finland's 5/6 for speech immunity | Sweden IG Ch. 4 Art. 12; Finland §30 |
| Override of Constitutional Court on legislation | Finland's §77 presidential-veto return + simple-majority override is narrow; contrast with any clause that allows parliament to override a constitutional-court judgment directly (none in peer set) | Finland §77 |
| Budget entrenchment against future majorities | Spain Art. 75 carves out organic, basic, and budget acts from committee settlement; Sweden IG Ch. 9 Art. 5 provides automatic rollover of previous budget | Spain Art. 75; Sweden IG Ch. 9 Art. 5; Germany Art. 111 |
| Media/CC oversight placed under cardinal law | This is the Hungarian 2011 problem exactly. The solution: remove these from "cardinal law" treatment and treat their institutional design as a constitutional-amendment matter | Art. 9 draft |
| Permanent two-thirds lock-in by a single incumbent majority | Italy's confirmatory-referendum escape route (Art. 138) is the strongest counter-mechanism; Ireland's mandatory referendum on constitutional amendment is the simplest | Italy Art. 138; Ireland Art. 46 |

---

## 7. Gaps and things the peer set does not tell us

- **Diaspora representation in the legislature** is handled unevenly. France sends Sénat members representing citizens abroad; Italy has 12 reserved Chamber seats and 6 Senate seats for citizens abroad (Art. 48); Portugal has two reserved Assembly seats for emigrants. Ireland, Germany, the Netherlands, and the Nordic states make no such provision. The 2010 Hungarian citizenship extension interacts with this topic but is out of scope for Phase 3 — it belongs with Phase 6 (elections and suffrage) per PLAN.md §8.
- **Public-media oversight** is handled in ordinary law in most peer constitutions (Finland, Germany are the exceptions). This should be parked until Phase 6 Art. 15 (independent institutions).
- **The Anglo-Irish STV system** sits as a structural alternative to list PR but has not spread beyond Ireland and Malta within the EU; adopting it in Hungary would be a significant change.
- **Constructive no-confidence** appears here only in passing. It is the pivotal executive-accountability design choice and belongs in Phase 4 Art. 11.
- **Referendum triggers from within the legislature** (Denmark §42, Italy Art. 138, Switzerland Art. 141) cross-cut Phase 3 and Phase 6. Revisit when drafting the referendum regime.
- **Whether the Constitutional Court should be named in Art. 8 as a legislative actor** (France: yes, via *saisine*; Portugal: yes, via ex-ante review) is cross-cutting with Phase 5 Art. 12.

---

## 8. Summary: what Art. 8 and Art. 9 should say

**Article 8 (Parliament: structure and powers).** Anchor on the Nordic/Baltic unicameral tradition (Finland, Sweden, Denmark, Estonia, Latvia, Lithuania, Croatia, Portugal, Bulgaria) with Hungarian continuity. Key provisions:

- Unicameral parliament, four-year term, PR with constitutional floor on threshold (Sweden IG Ch. 3 Art. 7 model).
- Initiation right for government, any member, and parliamentary committees (Sweden / Finland model).
- Speaker elected by and from members; quorum majority of members; immunity with chamber-consent exception at a qualified threshold (2/3 or above — borrowing Sweden's 5/6 at the highest end).
- Committee of inquiry / *enquête* right on motion of one quarter of members (German Art. 44 model; match the Netherlands Art. 70 right of *enquête*).
- A Constitution Committee on the Swedish model, examining ministerial conduct and performing ex-ante constitutional review of legislation (add Finland's Constitutional Law Committee function).
- Budget: executive-prepared, legislature-approved, with rollover of previous budget if not adopted in time (Sweden / Germany / Romania convergence).
- Oversight: interpellations, questions, required attendance of ministers, committee subpoena powers, annual governmental reports (universal in peer set).
- Dissolution: available on PM's reasoned proposal (Finland §26 model), with limits on repeated dissolution within a short window (Sweden model).

**Article 9 (Legislation and cardinal laws).** Anchor on the German ordinary-vs-constitutional binary with a narrowly defined intermediate category modelled on Lithuania / Spain / Croatia. Key provisions:

- Ordinary laws adopted by majority of members present.
- Constitutional amendments adopted by a qualified procedure (Phase 7).
- **If** a third category is adopted: an explicit, exhaustive list of topics (electoral law, Constitutional Court, judicial organisation, ombudsman, public media governance board, central-bank governance, state audit, referendum law); threshold of **absolute majority of all members** (not 2/3 of members present); explicit prohibition on extending the list by ordinary legislation; ex-ante constitutional review by the Constitutional Court.
- Legislative initiative available to the government, any member, and parliamentary committees.
- Bills become law on adoption and presidential signature; if the President withholds, a simple-majority re-adoption makes the law (Finland §77 model) — no absolute presidential veto.
- Budget and finance-affecting legislation handled under the Art. 8 budget provisions; Portugal's Art. 75 carve-out model adapted.

---

## 9. Source index

Thirty-one constitutions were queried via the Constitute Project API on 21 topic keys. All extracted texts and raw JSON are kept outside the repo at `/tmp/legislature-research/`. Each `inspired_by` block in articles/08-orszaggyules.md and articles/09-torvenyhozas.md should cite these sources with one-sentence provision-durability bucket annotations (PLAN.md §3b).

**Priority EU sources consulted in detail:**

- **Ireland 1937** — Arts. 15, 16, 18, 20, 22, 23, 25, 26, 28
- **Germany 1949** — Arts. 38, 39, 42, 43, 44, 45, 46, 50, 51, 67, 68, 76, 77, 79, 109, 110, 113, 115
- **Netherlands 1814 (last rev. 2008)** — Arts. 51, 52, 53, 54, 55, 61, 64, 67, 68, 70, 71, 82, 85, 87, 105
- **Sweden 1974 (last rev. 2012)** — Instrument of Government Ch. 1 Art. 4, Ch. 3 Arts. 1–11, Ch. 4 Arts. 2–12, Ch. 6 Arts. 5, 7, Ch. 9 Arts. 1–5, Ch. 13 Arts. 1–5; Riksdag Act Chs. 3, 4, 5, 10
- **Finland 1999 (last rev. 2011)** — §§ 24–26, 30, 33–47, 50, 70–78, 83–86, 95–97
- **Denmark 1953** — §§ 28, 32, 41, 42
- **Portugal 1976** — Arts. 105, 106, 136, 156, 157, 161, 162, 168, 172, 174, 175, 177
- **Spain 1978** — Arts. 69, 75, 81, 113, 134, 135
- **France 1958** — Arts. 24, 25, 39, 42, 45, 46, 61
- **Italy 1947** — Arts. 59, 60, 64, 67, 68, 70, 72, 73, 74, 75, 81, 138
- **Croatia 1990** — Arts. 81, 82, 83, 99, 100
- **Romania 1991** — Arts. 64, 65, 66, 72, 76, 77, 89, 109, 112, 137, 138
- **Lithuania 1992** — Arts. 55, 65, 69
- **Czech Republic 1993** — Arts. 15, 16, 17, 25, 39, 41, 42
- **Slovakia 1992** — Arts. 72, 73, 77, 84, 87
- **Slovenia 1991** — Arts. 80, 82, 90
- **Poland 1997** — Arts. 95, 96, 104, 105, 118, 120, 121, 122
- **Austria 1920** — Arts. 24, 27, 34, 42, 44, 45, 56, 57
- **Greece 1975** — Arts. 51, 54, 62, 72, 73, 74, 78, 79
- **Bulgaria 1991** — Arts. 63, 66, 67, 69, 70, 84, 85, 86, 87
- **Estonia 1992** — §§ 59, 60, 65, 70, 73, 74, 76, 86, 103
- **Latvia 1922** — Arts. 5, 6, 10, 11, 13, 15, 24, 28
- **Malta 1964** — §§ 51, 65, 66, 74, 75
- **Luxembourg 1868** — Arts. 46–75
- **Cyprus 1960** — Arts. 62, 65, 73
- **Belgium 1831** — Arts. 43, 44, 58, 59, 63, 67, 74, 75, 77, 78

**Consulted non-EU sources (ranks 27+):**

- **Switzerland 1999** — Arts. 140–142, 149–151, 163
- **Iceland 1944** — Arts. 31, 34, 41, 44
- **Norway 1814 (last rev. 2016)** — Arts. 49, 54, 71, 75, 82
- **Japan 1946** — Arts. 43, 44, 45, 46, 51, 56, 59, 60, 61, 63
- **South Korea 1987** — Arts. 40–65

Source data: Constitute Project API (CC BY-NC 3.0), queried April 2026.

---

*End of Session 05 research. This file feeds into `articles/08-orszaggyules.md` and `articles/09-torvenyhozas.md` at drafting time; the `inspired_by` blocks in those articles should cite specific provisions from this research with the PLAN.md §3b provision-durability buckets.*
