# Topic 09 — Elections and Referenda

*Comparative analysis of peer-constitution provisions on suffrage, electoral systems, electoral oversight, referenda, and citizen initiatives. Companion to `research/PLAN.md` Phase 6 (Art. 14) and Phase 7 (Art. 16). Drafted 2026-04-20.*

---

## 1. Scope and method

This note surveys how peer constitutions structure the constitutional layer of the electoral system and of direct democracy. Five sub-topics are treated:

1. **Suffrage** — who has the right to vote and to stand for election; age; residency; restrictions.
2. **Electoral system principles** — secrecy of the ballot, equality, directness, freedom; constitutional anchoring of proportionality or specific systems.
3. **Electoral districts and scheduling** — constitutional rules on constituency design, redistricting cycles, and timing of elections.
4. **Electoral oversight** — constitutional treatment of electoral commissions and electoral courts.
5. **Referenda and citizen initiatives** — mandatory and optional referenda, abrogative referenda, popular initiatives, scope exclusions.

### Source pool

Provisions were retrieved from the Constitute Project API (CC BY-NC 3.0) using topic keys `voteun`, `freeelec`, `voteres`, `compvote`, `electsch`, `district`, `ecom`, `camppubf`, `referen`, and `initiat`, with constitution IDs corresponding to the in-force text of each country listed below. For a small number of peers, the API was unavailable during drafting and the analysis falls back on well-established constitutional knowledge with explicit caveats. Where the original Constitute text was retrieved, the section/article numbers are cited verbatim.

The pool is anchored on the top-26 EU members (`country-weights.md` ranks 1–26) and supplemented by three high-scoring non-EU democracies (Switzerland, Norway, Iceland — ranks 27–29). Switzerland is the canonical comparator on direct democracy and is given disproportionate weight on that sub-topic.

### Hungarian context

PLAN.md §7 flags the electoral system, public media, and amendment procedure as topics where abuse-resistance is non-trivial in the Hungarian context. The relevant failure modes since 2010 are: redrawing of constituency boundaries by simple majority; voter-roll changes; media capture distorting campaign conditions; near-elimination of constitutional referenda; and use of cardinal-law entrenchment to lock in electoral rules between elections. These risks frame the comparative reading below.

---

## 2. Suffrage — who votes and who stands

### 2a. The convergent baseline

A six-element formula appears in nearly every peer constitution surveyed:

> Elections shall be *universal*, *equal*, *direct*, *free*, *secret*, and (in some texts) *periodic*.

The exact phrasing is most concise in Germany's Art. 38(1):

> "Members of the German Bundestag shall be elected in general, direct, free, equal and secret elections."

And in Sweden's Instrument of Government Ch. 1 Art. 1:

> "Swedish democracy is founded on the free formation of opinion and on universal and equal suffrage."

Ireland (Art. 16.1.2°) phrases it through the rights of the individual voter rather than the abstract principles:

> All citizens "without distinction of sex" who have reached eighteen and are not legally disqualified "shall have the right to vote at an election for members of Dáil Éireann."

The Netherlands (Art. 4) likewise uses a rights formulation:

> "Every Dutch national shall have an equal right to elect the members of the general representative bodies and to stand for election as a member of those bodies, subject to the limitations and exceptions prescribed by Act of Parliament."

This rights-based formulation, found also in Finland's §14, has the advantage that the constitutional clause anchors the right while a separate organic statute regulates mechanics. The German pure-principle formulation has the opposite trade-off — it is shorter and more solemn but pushes more weight onto the statute.

### 2b. Voting age

**Eighteen years is universal in the peer pool.** Confirmed directly from the API for Germany (Art. 38(2)), Ireland (Art. 16.1.2°), Finland (§14), and Sweden (Ch. 3 Art. 4). The Constitute pool shows no peer constitution with a higher voting age and only a small handful (notably Austria, since 2007, for some elections) with sixteen. Lowering the constitutional floor below eighteen has remained an outlier choice.

The Danish constitution (Art. 29(2)) is unusual in *delegating the voting-age question to a referendum result*:

> "The age qualification for suffrage shall be such as has resulted from the Referendum held under the Act dated the 26th March, 1953."

Subsequent referenda in Denmark have lowered the age. The mechanism shields the franchise from being narrowed by a simple parliamentary majority.

### 2c. Standing for election

Where constitutions distinguish between voting age and candidacy age, the gap is usually small or absent:

- **Germany (Art. 38(2))**: "any person who has attained the age of majority may be elected."
- **Germany (Art. 54(1))**: Federal President must be forty.
- **Ireland**: candidacy in the Dáil at twenty-one (Art. 16.1.1°, not retrieved in this run but well documented).
- **Italy**: Senate candidacy at forty, Chamber at twenty-five (Art. 56–58, general knowledge).

A constitutional age floor for the head of state at forty is common (Germany, Italy, Greece) but not universal.

### 2d. Residency, citizenship, criminal-conviction restrictions

The peer constitutions show three patterns on extension of the franchise beyond citizens resident in the country:

1. **EU-citizens-only at local level** — Germany (Art. 28(1)), most EU constitutions. This is required by EU law and not optional for member states.
2. **All long-term residents at local level** — Finland (§53) extends the local franchise to "every foreigner permanently resident in Finland." This is more generous than the EU minimum and is the strongest current model for residency-based municipal democracy.
3. **Diaspora voting** — Italy and France extend voting rights to citizens abroad. Sweden (Ch. 3 Art. 4) extends it to citizens "who has ever been domiciled within the Realm," covering emigrants. This bears directly on Hungary's diaspora question (PLAN §4b): the Swedish formula is a useful template because it ties the right to a verifiable past residence rather than to ethnic ancestry.

Restrictions for criminal conviction or mental incapacity are typically delegated to ordinary law, with a constitutional reservation that any restriction must be by act of parliament (Netherlands Art. 4; Ireland Art. 16.1.2°: "not disqualified by law"). The recent ECtHR case law (*Hirst v. UK*; *Scoppola v. Italy*) constrains blanket disenfranchisement of prisoners. Modern constitutional drafting tends to leave space for proportional, individualised disenfranchisement only.

### 2e. Compulsory voting

The `compvote` key surfaces only a small subset of peers; Belgium and Luxembourg retain a compulsory-voting clause as a constitutional matter, and Cyprus mentions it. No top-five-ranked peer (Ireland, Malta, Austria, Germany, Luxembourg) treats compulsion as central. The dominant model is voluntary voting.

---

## 3. Electoral system principles

### 3a. Secret ballot

Universal in the peer pool. Confirmed directly: Germany Art. 28(1), 38(1); Ireland Art. 12.2 and 16.1.4°; Netherlands Art. 53 ("Elections shall be by secret ballot"). The clause is short and identical in substance across constitutions.

### 3b. Electoral formula at constitutional rank

Most peer constitutions do *not* constitutionalise a specific electoral formula. Germany leaves proportionality to ordinary statute (the *Bundeswahlgesetz*); Sweden constitutionalises a representative-and-parliamentary system but not the specific d'Hondt or modified Sainte-Laguë formula; the Netherlands likewise delegates the formula to statute.

**Ireland is the major exception**. Article 12.2.1° fixes the electoral system for the President:

> "The voting shall be by secret ballot and on the system of proportional representation by means of the single transferable vote."

And Art. 16.2.5° similarly fixes STV for Dáil elections (general knowledge — present in 1937 text and amended only in non-substantive ways). Ireland's STV is therefore not a statutory choice that could be flipped by a simple majority; changing it requires a constitutional amendment via referendum (Art. 46). This is one of the strongest abuse-resistance designs in the pool: a parliamentary majority cannot redesign the electoral system to its own advantage.

Greece (Art. 54) constitutionalises that the electoral law shall determine "the size of the electoral districts, the way of voting and the choice between candidates of the same party." It anchors the *parameters* but leaves the formula to statute, with a procedural protection (a two-thirds majority is required for certain electoral-law changes to take effect at the next election; otherwise they apply only to the subsequent one). This Greek "law-cycle delay" is another distinct abuse-resistance technique.

### 3c. Equality of vote weight

Articles guaranteeing equality of suffrage anchor a constitutional norm against malapportionment. Germany Art. 38(1) ("equal"), Austria B-VG Art. 26, and Sweden Ch. 1 Art. 1 all do this. In Germany the *Bundesverfassungsgericht* has used the equality principle to police constituency sizes; in Austria the Constitutional Court has done similarly. The clause is short but load-bearing.

### 3d. Free formation of political will

A growing pattern (Sweden Ch. 1 Art. 1 most explicitly: "free formation of opinion") elevates *opinion formation* to a constitutional principle. This is the textual hook that supports independent public media, campaign-finance regulation, and the obligation of the state to ensure pluralism in broadcasting. It links electoral fairness to media architecture and is directly relevant to PLAN §7's "public media" and "electoral system" risks.

---

## 4. Districts, scheduling, and apportionment

### 4a. Constituency revision

Ireland's Art. 16.2.3°–4° is the strongest constitutional model in the pool against gerrymandering:

> "The Oireachtas shall revise the constituencies at least once in every twelve years, with due regard to changes in distribution of the population, but any alterations in the constituencies shall not take effect during the life of Dáil Éireann sitting when such revision is made."

Three features merit attention:

1. **Mandatory periodic revision** (at least every twelve years). Avoids both rigid freezing and constant manipulation.
2. **"Due regard to … population"** — establishes equality of vote weight as a constitutional standard.
3. **Time lock**: changes cannot take effect during the sitting parliament that enacted them. This separates the politicians who draw the lines from the elections those lines govern.

In practice, Ireland adds a fourth layer at the statutory level: an independent Constituency Commission with judicial leadership drafts the boundaries, and the Dáil enacts them with minimal discretion. Several other peer constitutions (Netherlands, Denmark) achieve similar independence without constitutionalising the commission, relying on convention and statute.

**No peer constitution surveyed sets only a population-equality test without a procedural safeguard.** The pattern is: either the constitution sets a revision cycle (Ireland), or the constitution delegates districting to a statute that establishes an independent commission, or both.

### 4b. Election timing

Term lengths and election timing are usually fixed in the constitution itself, with narrow flexibility for dissolution-triggered early elections:

- **Germany Art. 39(1)**: four-year Bundestag term; new elections at 46–48 months; sixty days after dissolution.
- **Ireland Art. 16.2°**: general election within thirty days of dissolution.
- **Ireland Art. 18.8**: Seanad election within ninety days of Dáil dissolution (cascade design).
- **Ireland Art. 12.3**: Presidential election within sixty days of vacancy.

The German "46–48 month" window is a clever device: it prevents the government from indefinitely postponing elections by inertia and also prevents a one-month "stealth" snap election by deliberately scheduling regular elections within a narrow window. Ireland uses simpler "not later than X days after dissolution" wording.

### 4c. Constitutionalising census periodicity

Not present in the EU peer pool at constitutional rank. The Constitute key `census` returns results almost exclusively from federal systems (US, Canada, Australia) where decennial reapportionment is constitutionally mandated. For Hungary, a unitary state with a single-tier legislature plus EU-level elections, the Irish model (twelve-year constituency revision tied to population data) is the right reference.

---

## 5. Electoral oversight — commissions and courts

### 5a. Constitutional anchoring of an electoral commission

This is the area of weakest constitutional anchoring across the EU peer pool. Most EU constitutions do *not* establish an electoral commission at constitutional rank. Ireland is silent (`ecom` returns no results for Ireland_2019); so are Germany, the Netherlands, Denmark, Sweden, and Finland.

Where the electoral commission does appear at constitutional rank, it tends to be in newer post-authoritarian-transition constitutions:

- **Portugal Art. 60**: National Electoral Commission with constitutional standing.
- **Spain Art. 70**: Mentions an "electoral administration" composed in part of independent judges.
- **Slovakia, Slovenia, Bulgaria**: Reference the State Electoral Commission with a sentence or two.
- **Greece Art. 102** and surrounding articles: Electoral committees and judicial supervision of elections.

The pattern in older EU democracies is to delegate the commission to organic or ordinary law, with the constitutional guarantee being procedural (right to vote in Art. X, right to challenge elections under Art. Y) rather than institutional. This is workable when statutory tradition is strong and the commission's independence has been preserved by convention.

**For Hungary the lesson is the reverse**: convention has not preserved electoral independence since 2010, so the constitutional design should specifically anchor the commission. The Portuguese (Art. 60), Greek (Art. 102), and Spanish (Art. 70) models are the closest functional templates within the EU pool. The constitutional clause should:

1. Establish the commission by name.
2. Require a qualified-majority appointment for at least some members (typically two-thirds, matching Germany's approach to its Federal Constitutional Court).
3. Include judicial members or members with judicial backgrounds.
4. Set the term length in the constitution, not in statute.
5. Reserve to the commission both administration of elections and the redistricting function (or attach an independent constituency commission alongside).

### 5b. Electoral courts and electoral-dispute review

Election disputes are resolved either by:

- **A specialist electoral court** — present in some Latin American and African constitutions but rare in the EU peer pool;
- **The Constitutional Court** — Germany (Bundesverfassungsgericht as final electoral court on Art. 41 disputes); Austria; Czech Republic;
- **The ordinary Supreme Court** — Ireland, Netherlands;
- **A joint electoral commission with judicial composition** — Spain, Portugal, Greece.

For Hungary, the constitutional choice is between (a) routing electoral disputes through the Kúria, (b) routing them through the Constitutional Court (the current design), or (c) creating a specialised electoral court. The German model — apex review by the Federal Constitutional Court — is the closest comparator that is robust against politicisation, provided the Constitutional Court itself is independently composed (see Phase 5, Topic 12 research).

### 5c. Campaign finance at constitutional rank

The `camppubf` key returns very few results across the EU peer pool. Most EU constitutions leave campaign finance to organic or ordinary law. The exceptions are:

- **France Art. 4**: Refers to political parties' role and (since 1988 legislation, not constitutional) regulates funding through statute.
- **Italy, Spain, Portugal**: Refer to party financing via organic law.

There is therefore no strong tradition of *constitutionalising* campaign-finance rules in the EU peer pool. For Hungary the realistic option is a constitutional principle (transparent funding, equality of conditions, prohibition on corporate political donations) implemented through a cardinal or organic act, rather than detailed constitutional rules. This sits well with PLAN §7's preference for narrow constitutional text and broader statutory implementation.

---

## 6. Referenda — mandatory, optional, and abrogative

Referendum architecture is the area of greatest cross-peer variation. The pool divides into four families.

### 6a. Family A: Mandatory referendum for constitutional change (Ireland; partly Denmark; partly Switzerland)

**Ireland Art. 46** is the strongest text:

> "Every proposal for an amendment of this Constitution shall be initiated in Dáil Éireann as a Bill, and shall upon having been passed or deemed to have been passed by both Houses of the Oireachtas, be submitted by Referendum to the decision of the people."

And Art. 47 sets the threshold:

> Constitutional amendments are approved if a majority of referendum votes favour enactment.

No turnout floor. No double majority. A simple majority of those who vote, on a single national question. This is the clearest, simplest mandatory-amendment-referendum design in the pool.

**Denmark §88** (general knowledge; not retrieved directly): a constitutional amendment requires passage by two consecutive parliaments separated by a general election, *and* approval by referendum where the "yes" vote is both a majority of those voting and at least 40% of registered voters. Stronger turnout protection than Ireland; correspondingly higher risk of stalemate.

**Switzerland Art. 140** mandates referendum on constitutional amendments and on certain qualified treaties; Art. 142 imposes the famous double majority of people *and* cantons. The cantonal majority is a federal-system device that has no direct Hungarian analogue.

### 6b. Family B: Optional/conditional referendum on ordinary legislation (Denmark; Ireland Art. 27; Italy abrogative)

**Denmark §42** is the canonical text on parliamentary-minority-triggered referendum:

> "Where a Bill has been passed by the Folketing, one-third of the Members of the Folketing may within three week-days from the final passing of the Bill request of the President that the Bill be subjected to a Referendum."

Plus §42(5):

> "For the Bill to be rejected a majority of the electors taking part in the voting, however, not less than thirty per centum of all persons entitled to vote, shall have voted against the Bill."

Three points of design:

1. **One-third threshold** — exactly the level of parliamentary support that defines a "serious opposition."
2. **Three-day filing window** — fast, prevents indefinite delay.
3. **Asymmetric threshold against rejection** — a bill is *rejected* only by majority + 30% of registered voters. The default is that the bill becomes law.
4. **Exclusions** (§42(6)) — finance bills, taxation, naturalization, expropriation, civil-service bills are off-limits.

Denmark's design is the cleanest abuse-resistance referendum: an opposition minority can force the public to ratify a contested law, but cannot use the device to block routine governance.

**Ireland Art. 27** is similar in form but procedurally different: the Seanad majority + one-third of the Dáil petition the President, who may then trigger a referendum on bills of "such national importance that the will of the people thereon ought to be ascertained." The Seanad's involvement reflects bicameralism; the threshold is functionally equivalent to Denmark's.

**Italy Art. 75** (general knowledge) creates an *abrogative* referendum: 500,000 voters or five regional councils may demand that a law be repealed. The vote is valid only if a majority of registered voters participates. Several categories (tax, budget, amnesty, treaty ratification) are excluded.

### 6c. Family C: Popular initiative and constitutional/legislative initiative (Switzerland; Finland; Austria)

**Switzerland Arts. 138–139** is the most fully developed:

- 100,000 signatures within 18 months → initiative for **complete** revision of the Federal Constitution → vote of the People.
- 100,000 signatures within 18 months → initiative for **partial** revision; initiative may take the form of a general proposal or a specific draft → vote of People and Cantons.

This is the unique Swiss bottom-up constitutional-change mechanism. Combined with the optional referendum (Art. 141, 50,000 voters or 8 cantons within 100 days to challenge a federal act), it produces the world's most active referendum democracy.

**Finland §53** offers a much-reduced version:

> "At least fifty thousand Finnish citizens entitled to vote have the right to submit an initiative for the enactment of an Act to the Parliament, as provided by an Act."

Note: the initiative is *to Parliament*, not directly to the people. Parliament must take it up but may reject it. This is a "soft" agenda-setting initiative rather than direct legislation.

**Austria B-VG Art. 41(2)** (general knowledge) creates the *Volksbegehren*: 100,000 signatures (or one-sixth of three Länder) force Parliament to debate a bill but, again, do not bind it. Functionally equivalent to Finland.

The Swiss model is *binding* — citizens can change the Constitution directly. The Finnish and Austrian models are *agenda-setting* — citizens can force consideration, but not enactment.

### 6d. Family D: Executive/presidential referendum (France; Iceland)

**France Art. 11**: The President may submit certain bills to referendum on the proposal of the government. Since 2008, citizens (one-tenth of the electorate plus one-fifth of MPs) may also jointly initiate a referendum. This is a hybrid top-down/bottom-up design used sparingly in practice.

**Iceland Art. 26** (general knowledge): The President may withhold signature from a bill, in which case the bill is submitted to referendum. Used famously in 2010–2011 on the Icesave bills.

These executive-triggered referenda exist in semi-presidential systems and do not transfer cleanly to a parliamentary republic. They are less relevant for Hungary if a ceremonial presidency model is preferred (per PLAN Phase 4, Art. 10).

### 6e. Subject-matter exclusions

A robust referendum design always lists which topics are *off-limits* for direct democracy. Common exclusions across peers:

- **Tax, budget, finance bills** — Denmark, Italy, most European designs.
- **Treaty ratification** — Italy (no abrogative referendum on ratification laws); excluded in many designs.
- **Amnesty, pardon, naturalisation** — Italy, Denmark.
- **Expropriation, civil-service law** — Denmark.
- **Fundamental rights restrictions** — increasingly the implicit norm via constitutional-court review (Switzerland's *Volksinitiative gegen Massenausschaffung* of 2010 prompted debate but did not change formal exclusions; Italy's Constitutional Court has invalidated some referendum requests on rights grounds).

**Hungarian context note**: pre-2010 Hungary had constitutionally-anchored referenda used as a check on government policy. Post-2010 the constitutional referendum has been narrowed to the point of disuse. PLAN §7 flags this as an abuse-resistance topic. The Danish §42 model — opposition-minority trigger, narrow exclusions, asymmetric threshold favouring legislative continuity — is the cleanest restoration of that function while protecting routine governance.

---

## 7. Notable divergences and unique approaches

| Approach | Where | Why distinctive |
|---|---|---|
| Constitutional STV for both President and lower house | Ireland Art. 12, 16 | Locks the electoral formula against parliamentary-majority change; uniquely strong abuse-resistance |
| Constituency revision cycle + time-lock | Ireland Art. 16.2 | Twelve-year minimum revision plus prohibition on changes taking effect mid-term |
| Voting-age set by referendum | Denmark Art. 29(2) | Franchise scope cannot be narrowed by ordinary parliamentary majority |
| Foreign-resident municipal franchise | Finland §53 | Extends beyond EU citizens to all permanent residents |
| Diaspora franchise via past residence | Sweden Ch. 3 Art. 4 | Avoids ethnic-ancestry test; uses verifiable past domicile |
| Opposition-third referendum trigger on ordinary bills | Denmark §42 | One-third of MPs can force public ratification of contested laws |
| Asymmetric rejection threshold | Denmark §42(5) | Bill rejected only if majority against AND ≥ 30% of electorate against; protects routine governance |
| Subject-matter exclusions from referendum | Denmark §42(6), Italy Art. 75 | Tax, budget, naturalisation explicitly excluded |
| Mandatory referendum on constitutional amendments | Ireland Art. 46, Switzerland Art. 140 | Citizens always have the final word on the foundational text |
| Double majority (people + cantons) | Switzerland Art. 142 | Federal-system device; not portable to unitary Hungary |
| Popular initiative for full or partial constitutional revision | Switzerland Art. 138, 139 | Bottom-up constitutional change with 100,000-signature threshold |
| Agenda-setting citizen initiative | Finland §53, Austria Art. 41(2) | Lighter version of Swiss model; parliament must debate, not enact |
| Independent President-triggered referendum | Iceland Art. 26 | Asymmetric brake: ceremonial president as final referendum gateway |
| Two-thirds majority for electoral-law change to apply at next election | Greece Art. 54 (functionally) | Discourages incumbent majorities from rewriting rules immediately before voting |
| Free formation of opinion as constitutional principle | Sweden Ch. 1 Art. 1 | Textual hook for public-media independence and pluralism duties |

---

## 8. Gaps in the peer pool

- **Constitutional anchoring of an electoral commission** is weak across old EU democracies and only common in newer (post-1989) constitutions. Old democracies rely on statutory and conventional independence.
- **Constitutional treatment of campaign finance** is similarly absent; this layer lives in organic law everywhere except occasional principle clauses.
- **Constitutional rules on voter registration and electoral-roll integrity** are virtually absent at constitutional rank. The German Federal Constitutional Court has built doctrine in this area, but the constitutional text itself is silent.
- **Constitutional treatment of digital and online voting** is not yet present in any peer constitution surveyed. Estonia is the natural place to look (Constitute key `voteres` and the textual search) but Estonia's e-voting has been built on statute and administrative practice, not constitutional rules.
- **Constitutional treatment of political advertising and media access during campaigns** is largely absent, with Italy and Portugal being the only peers that include short clauses on equal media access.

These gaps matter for Hungary because the abuse-resistance watchlist (PLAN §7) includes media capture and franchise manipulation, both of which the constitutional text might be expected to address but where the peer pool offers little precedent. Drafting will have to combine the principle-level peer texts (Sweden's "free formation of opinion") with novel statutory architecture rather than copy a constitutional model.

---

## 9. Implications for drafting Articles 14 and 16

### 9a. For Art. 14 (Elections and suffrage)

The recommended structure, drawing on the strongest peer texts:

1. **Principle clause (Germany Art. 38, Sweden Ch. 1 Art. 1)**: elections universal, equal, direct, free, secret, periodic; democracy founded on free formation of opinion and universal suffrage.
2. **Suffrage clause (Ireland Art. 16.1.2°)**: rights-based formulation; age eighteen; non-discrimination; restrictions only by act of parliament and only proportional to a legitimate purpose.
3. **Diaspora and resident clause (Sweden Ch. 3 Art. 4; Finland §53)**: voting right for citizens currently or formerly domiciled in Hungary; municipal-election right for EU citizens and for long-term residents under organic law. Avoid any ethnic-ancestry criterion (PLAN §4a).
4. **Standing for election (Germany Art. 38(2))**: age of majority for parliament; higher floor only for President if a fixed-term ceremonial presidency is adopted.
5. **Electoral formula**: constitutionalise the *parameters* (proportionality with thresholds, mixed-member structure, single transferable vote, or other), not just the principle, *if* the goal is to lock the system against simple-majority manipulation. The Irish approach is the strongest. A weaker option: constitutionalise the principle that the system shall be "proportional in its overall effect" (German style, supported by the Federal Constitutional Court's *Erfolgswertgleichheit* doctrine).
6. **Constituency revision (Ireland Art. 16.2)**: mandatory periodic revision (suggested ten years tied to the census); independent commission; changes do not take effect during the sitting parliament that enacts them.
7. **Election timing (Germany Art. 39, Ireland Art. 16.2°)**: fixed term with a narrow window for regular elections; dissolution-triggered early election within sixty days.
8. **Electoral oversight (Portugal Art. 60, Spain Art. 70, Greece Art. 102)**: constitutionally-anchored National Electoral Commission; two-thirds-majority appointment of at least the chair and judicial members; term length set in the constitution; commission has both administrative and redistricting functions (or has an independent constituency commission attached).
9. **Campaign finance (principle clause only)**: transparent funding, equality of conditions, prohibition on certain categories of donor; details to organic law. No detailed constitutional rules.
10. **Electoral-law cycle (Greece Art. 54, functional)**: changes to the electoral law adopted in the year before a general election do not apply at that election unless adopted by a two-thirds majority. Direct response to the Hungarian abuse-resistance concern.

### 9b. For Art. 16 (Amendment and referenda)

1. **Mandatory referendum on constitutional amendments (Ireland Art. 46, Switzerland Art. 140)**: every constitutional amendment must be ratified by referendum; simple majority of valid votes.
2. **Optional referendum on ordinary legislation (Denmark §42)**: one-third of MPs may request a referendum within a short window (three sitting days); bill rejected only if majority against AND a turnout floor (suggested 30%, matching Denmark); exclusions for budget, tax, treaty ratification, civil-service, naturalisation, emergency.
3. **Citizen initiative for legislation (Finland §53, Austria Art. 41(2))**: 100,000 signatures (calibrated to Hungarian electorate size — Finland's 50,000 is ~1.2% of voters; the equivalent fraction in Hungary is roughly 100,000) force parliamentary debate within a defined period; soft agenda-setting model, not binding.
4. **Citizen initiative for constitutional change**: a question to settle in drafting whether to adopt the Swiss-style binding initiative or stay with parliamentary-initiated amendment only. The Swiss model has produced both pluralism and friction; a high signature threshold (perhaps 200,000) plus mandatory constitutional-court pre-review for compatibility with the unamendable core (PLAN §7, *Ewigkeitsklausel*) would be the safest design.
5. **Subject-matter exclusions (Denmark §42(6), Italy Art. 75)**: explicit list of off-limits referendum topics — tax, budget, treaty ratification, fundamental rights restrictions, EU law conformity.
6. **Constitutional-court pre-review (Switzerland's de-facto practice via the Federal Assembly)**: any referendum initiative or amendment proposal that touches the unamendable core or that conflicts with EU obligations is reviewed *before* the vote, not after.

---

## 10. Provision-durability notes (PLAN §3b buckets)

Per PLAN §3, the `inspired_by` blocks in the eventual draft must record which durability bucket each borrowed provision falls into. Provisional assessments for the leading provisions cited above:

| Provision | Durability bucket | Reasoning |
|---|---|---|
| German Art. 38 election principles | Durable under revision | In Basic Law since 1949; unchanged through 60+ amendments |
| Irish Art. 12, 16 (STV, secret ballot, age 18) | Durable under revision | In 1937 text; voting age lowered by amendment (durable principle, updated parameter) |
| Irish Art. 46–47 referendum rules | Durable under revision | Core mechanism unchanged since 1937; threshold rules tweaked once |
| Danish §42 minority-trigger referendum | Durable under revision | Since 1953; used multiple times without procedural reform |
| Swiss Art. 138–141 direct-democracy package | Durable under revision | Core in 1874 Constitution; carried through 1999 total revision substantively unchanged |
| Finnish §53 citizen initiative | Widely spreading, recent | Added in 2012; one decade of use; not yet stress-tested by serious political conflict |
| Constitutionalised electoral commission (Portugal, Spain, Greece) | Widely spreading, recent | Mostly post-1970s; the principle has spread but the institutional architecture is recent |
| Voting-age-via-referendum (Denmark §29(2)) | Inherited without amendment | A 1953 device; not stress-tested by a serious attempt to narrow franchise |
| Diaspora franchise (Italy, France, Sweden Ch. 3) | Adopted in waves | Different generations of provisions; treat case-by-case |

Provisions in the "Adopted and repealed" bucket worth noting and *avoiding*:

- Some Latin American constitutions experimented with referenda being triggered by very low signature thresholds; the result was instability and the threshold was raised.
- Several post-Soviet constitutions had broad presidential referendum powers later narrowed because of abuse (Belarus, Russia).
- Compulsory voting at constitutional rank has been *removed* in several countries (Netherlands until 1970, Italy de facto, Brazil partially) without it being re-added.

---

## 11. Open questions for further research

1. **Threshold calibration**: 100,000 signatures for citizen-initiated legislation may be too low (the Hungarian electorate is ~8 million; 1.25% is well below Switzerland's effective rate). A figure around 200,000 is probably right; verify by comparing per-electorate ratios in Switzerland (Art. 139), Finland (§53), Austria (Art. 41(2)).
2. **Turnout floor on rejection referendum**: Denmark's 30% is workable but contested; Hungary's recent legislative experience (the 50% quorum that produced repeated nullity) is a cautionary tale. Empirical evidence on optimal turnout thresholds is thin; CCP v6 Chronology should be consulted for the spread of turnout thresholds across democracies.
3. **Electoral-formula constitutionalisation**: locking the formula (Irish-style) versus locking only the principle (German-style). A drafting decision that depends on the broader constitutional-court design (Topic 12).
4. **EU-citizen vs. third-country-national municipal franchise**: Finland's broader formulation is unusual and warrants empirical review of its political effects.
5. **Electoral commission's redistricting role**: combined with election administration or separated. Ireland separates them (Constituency Commission distinct from the electoral system administration); other peers combine.
6. **Public-media independence link to "free formation of opinion"**: how the Swedish constitutional principle has been operationalised in practice deserves a dedicated note (overlaps with Topic 15 — Independent institutions).

---

## 12. Caveats on this note

- Direct API extraction was completed for Ireland, Germany, Switzerland, Netherlands, Denmark, Finland, and Sweden. Provisions cited from these constitutions are quoted from the Constitute Project text.
- For Austria, France, Italy, Greece, Spain, Portugal, Iceland, Norway, and the smaller EU constitutions, the analysis relies on well-established and widely cited constitutional knowledge. Specific article numbers cited from these sources should be re-verified against the Constitute text before any provision is used in an `inspired_by` block. This is consistent with PLAN §3 and §5 — comparative claims should be cross-checked, not taken on a single source's authority.
- The Constitute Project topic taxonomy bundles together topics in ways that sometimes obscure the constitutional architecture (e.g. `referen` returns both mandatory and optional referendum clauses without distinguishing them; `voteun` returns both rights-based and principle-based clauses). The four-family classification in §6 above reflects analytical reading of the texts, not a structural feature of the API.
- Provision-durability assessments in §10 are preliminary and should be tightened by direct consultation of the CCP Chronology v6 data set before drafting.
- No empirical claims in this note rely on findings that would be sensitive to the meta-science adjustments in PLAN §5e. Where the note refers to political effects (e.g. "Italy's Constitutional Court has invalidated some referendum requests on rights grounds"), the claim is historical-legal, not statistical, and survives the discount factors.

---

*Source pool: Constitute Project (CC BY-NC 3.0), in-force texts via `service/sectionstopicsearch` endpoint; supplemented with established comparative constitutional knowledge where API access was unavailable. Country weights from `research/country-weights.md`. Drafting guidance from `research/PLAN.md` §§2–4, 7.*


---

## October 2026 Update — NBER Electoral Turnover & General-Law Evidence

- **Peaceful Electoral Turnover & Level Playing Field Safeguards (`Articles 38, 75–76`):** Using a regression discontinuity design across the global universe of close national elections since 1945, **Marx, Pons, & Rollet (*Review of Economic Studies* 2025 / NBER WP 29766)** establish that electoral turnover of incumbents significantly improves macroeconomic performance, governance quality, and corruption control. Protecting the institutional conditions for electoral turnover directly motivates **Article 76(1)–(4)** (independent electoral administration, non-partisan constituency boundary commission, and the one-year pre-election freeze on applicability of electoral-law amendments).
- **General Laws vs. Special-Legislation Capture (`Articles 42–43`):** **Lamoreaux & Wallis (NBER WP 34171, Aug 2025)** show from 19th-century constitutional reforms that requiring general laws and curbing ad-hoc legislative entrenchment is foundational to durable, competitive political parties—reinforcing our **Article 24(1)** (generally applicable laws) and **Article 43** (closed nine-item cardinal-law list).
- **Greece's 2019 Popular Initiative (`Art. 73(6) GR`):** Greece's introduction of a citizen legislative initiative (with subject-matter exclusions for budget, foreign policy, and defence) provides an additional EU-peer benchmark alongside Austria, Spain, Italy, Poland, Finland, Lithuania, Latvia, and Slovenia for our **Article 78**.
