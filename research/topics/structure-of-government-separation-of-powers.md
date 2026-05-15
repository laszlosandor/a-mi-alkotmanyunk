# Structure of government / separation of powers

*Comparative research note. Session 04 of the topic-by-topic schedule in `research/PLAN.md` §8. Spans Phase 3 (legislature), Phase 4 (executive), Phase 5 (judiciary) and parts of Phase 6 (oversight). The present note is cross-cutting: it describes the overall architecture into which later, more focused notes will plug.*

---

## 1. Scope and sources

This note covers the cross-cutting architectural question: how do peer constitutions distribute sovereign power between legislature, executive and judiciary, and what mechanisms keep any one branch from swallowing the others? Specific appointment rules, competences and removal procedures will be developed in the per-branch notes of Phases 3–5; here the goal is the top-down map.

Peer constitutions consulted (score rank from `research/country-weights.md` in brackets; EU member unless marked):

| Rank | Country | Key role in this topic |
|---:|---|---|
| 1 | Ireland | Parliamentary with directly elected, largely ceremonial presidency; unique Art. 26 pre-signing reference to Supreme Court |
| 3 | Austria | Kelsen-origin Constitutional Court; federal parliamentary state |
| 4 | **Germany** | The reference model: Art. 20 principles, *konstruktives Misstrauensvotum* (Art. 67), strong Bundesverfassungsgericht |
| 6 | Finland | Unicameral with residual reserve powers for directly elected President |
| 7 | Slovenia | Constructive no-confidence (Art. 116); dominant National Assembly |
| 9 | Sweden | Unicameral; ombudsman origin; de-facto abolition of monarchical powers |
| 10 | Denmark | Classical parliamentary monarchy; one-third-minority referendum trigger |
| 12 | Spain | Constructive no-confidence (Art. 113) as deliberate post-Franco stability device |
| 13 | Portugal | Semi-presidential; Constitutional Court with broad abstract and concrete review |
| 14 | Poland | Explicit "separation and balance" clause (Art. 10); constructive no-confidence (Art. 158) |
| 15 | Netherlands | Parliamentary monarchy; explicit **prohibition** on judicial review of Acts of Parliament (Art. 120) |
| 18 | Czech Rep. | Parliamentary; President with limited autonomous powers |
| 23 | France | Semi-presidential; Conseil constitutionnel (not a full constitutional court until 2008 QPC reform) |
| 24 | Italy | Parliamentary with very strong collective cabinet responsibility |
| 27 | Switzerland (non-EU) | Unique collegial seven-member Federal Council; no parliamentary dismissal of the executive |

The country-weights fall-off after rank 26 is deliberate (§2 PLAN.md). For this topic France is consulted because semi-presidentialism is a distinct model worth charting even at a lower score, and Switzerland because its collegial executive is an extreme data point that helps triangulate the parliamentary mainstream. Non-EU Norway, Iceland and the common-law parliamentary states (UK, Canada, New Zealand, Australia) are well-described in the literature and would repeat the Nordic/Westminster patterns captured here; they were not fetched separately for this note.

Extraction method: Constitute Project HTML pages for each constitution, cross-referenced against the topic keys `execnum`, `housenum`, `levjud`, `execindp`, `judind`, `hospow`, `hogpow`, `cabinet`, `conpow`, `interp`, `uncon`, `invexe`, `legdiss`, `hogdiss`, `hogdlim`, `consel`, `judcrts2`. Direct quotes are from the English translations on Constitute (CC BY-NC 3.0).

---

## 2. Overall models in the peer set

Four families appear; the EU top-26 is overwhelmingly family (a).

**(a) Parliamentary, ceremonial or low-power head of state.** Germany, Austria, Ireland, Italy, Slovenia, Czech Republic, Latvia, Estonia, Malta, Greece and in substance also Finland after the 2000/2012 reforms. The executive is a PM-led cabinet responsible to parliament; the head of state acts on cabinet advice with a narrow, codified reserve.

**(b) Parliamentary constitutional monarchy.** Sweden, Denmark, Netherlands, Spain, Belgium, Luxembourg. Substantively the same as (a) — the monarch is formally head of state but politically sterilised ("the Ministers, and not the King, shall be responsible for acts of government", Netherlands Art. 42.2).

**(c) Semi-presidential.** France, Portugal, Poland (in practice closer to parliamentary since 1997), Lithuania, Romania, Croatia. A directly elected president holds real executive powers — dissolution, emergency authority, sometimes foreign-policy and defence primacy — alongside a PM who is accountable to parliament. France's Art. 5 formulation is the template: the President "shall ensure, by his arbitration, the proper functioning of the public authorities and the continuity of the State."

**(d) Collegial executive.** Switzerland alone in the democratic world. Seven Federal Councillors elected by the Federal Assembly for fixed four-year terms (Art. 175), **no parliamentary dismissal mechanism**, annual rotating presidency, decisions taken collegially. This is not a realistic model for Hungary (no indigenous legal tradition for it, no plausible EU-member parallel, a switch-cost on democratic learning that outweighs its stability virtues) but it is a useful boundary condition for the no-confidence discussion in §6.

**Implication.** Hungary's current Fundamental Law is, structurally, family (a): parliamentary with a ceremonial president. Nothing in this research challenges that choice. The drafting question is not *which family* but *which of the mechanisms within family (a)* to import and how to harden them against majoritarian capture.

---

## 3. Explicit separation-of-powers clauses

Five of the top-ranked constitutions name the three branches directly in the opening articles. The formulations are remarkably convergent:

- **Germany**, Basic Law Art. 20(2)–(3): "All state authority is derived from the people… through specific legislative, executive and judicial bodies. The legislature shall be bound by the constitutional order, the executive and the judiciary by law and justice."
- **Finland**, § 3: "The legislative powers are exercised by the Parliament… The governmental powers are exercised by the President of the Republic and the Government… The judicial powers are exercised by independent courts of law."
- **Poland**, Art. 10: "The system of government of the Republic of Poland shall be based on the separation of and balance between the legislative, executive and judicial powers."
- **Portugal**, Art. 111 (§1): "Bodies that exercise sovereign power shall be separate and interdependent as laid down by this Constitution."
- **Slovenia**, Art. 3: "Citizens exercise this power directly and through elections, consistent with the principle of the separation of legislative, executive and judicial powers."
- **Ireland**, Art. 6.1: "All powers of government, legislative, executive and judicial, derive, under God, from the people"; §2 "exercisable only by or on the authority of the organs of State established by this Constitution."

In all five the clause is more than declarative: it is used by constitutional courts to block encroachment even when an ordinary law would allow it (e.g. Polish Constitutional Tribunal jurisprudence before 2015, German *Gewaltenteilung* doctrine). Austria (Art. 1: democratic republic; detailed structural provisions later), Netherlands, Sweden, Denmark and Italy do **not** include a comparable headline clause but rely on the structural division of chapters to produce the same doctrine.

**Drafting take.** A Portuguese/Polish-style stand-alone clause (one sentence, both "separation" and "balance" / "interdependence") is cheap and high-value: a Constitutional Court can cite it directly against attempts to concentrate power. It is the shortest single-sentence reform that adds real constraining power. Hungary's 2011 text lacks such an explicit clause — the reform direction is to insert one.

---

## 4. Executive branch

### 4a. Head of state — selection

Three selection methods in the peer set:

| Method | Countries | Strength | Risk |
|---|---|---|---|
| Direct universal suffrage | Ireland (STV), Finland, France, Portugal, Poland, Slovenia, Austria, Czech Rep. (since 2013) | Popular legitimacy | Rival mandate to PM; in semi-pres systems creates friction |
| Election by parliament / enlarged assembly | Germany (Bundesversammlung = Bundestag + equal Länder delegates), Italy (both houses + regional delegates, 2/3 then absolute majority), Greece, Hungary (current) | Low personalisation; suits ceremonial role | Majority party can capture the office |
| Hereditary | Sweden, Denmark, Netherlands, Spain, Belgium, Luxembourg | Embedded legitimacy | Not relevant in Hungarian context |

Italy's mechanism is the most sophisticated of the indirect methods: **two-thirds majority for the first three ballots, absolute majority thereafter** (Art. 83), with a broader electoral college than parliament alone (also regional delegates). The supermajority threshold forces cross-party agreement; absent it, the President is a creature of the narrow winning coalition. Hungary's current text requires only a simple majority of MPs on second ballot — structurally this is a point of capture.

**Ireland's STV direct election** (Art. 12) is interesting because the single-transferable-vote preserves broad consent without the "national mandate" pathology of French-style runoffs, and because candidates need 20 Oireachtas members *or* 4 county councils to run (Art. 12.4) — a filter that keeps the office serious.

### 4b. Head of state — powers

Across parliamentary systems the codified list is almost identical: promulgate laws, formally appoint and dismiss PM on parliament's signal, dissolve parliament (conditional), commander-in-chief (nominal), represent the state internationally, pardon, accredit diplomats, appoint senior judges on nomination from councils. The real variance lies in *four* specific reserve powers:

1. **Referring bills to constitutional review before signing.** Ireland Art. 26 (to the Supreme Court, within seven days); Portugal (preventive review); France (the old saisine, now supplemented by the QPC posteriori). Germany does **not** have this — Bundestag/Bundesrat minority or Land governments refer instead. The Irish and Portuguese models offer a non-partisan guardrail: the President's referral is a defence against rushed legislation *without* giving the President substantive veto.
2. **Refusing to dissolve parliament when the PM has lost majority.** Ireland Art. 13.2.2 gives the President a discretion to refuse dissolution on the advice of a Taoiseach "who has ceased to retain the support of a majority in Dáil Éireann." This is a small but meaningful lock against snap-election manipulation.
3. **Emergency powers.** France Art. 16 is an outlier: personal, wide-scope emergency authority in the President's hands. Germany (Art. 80a, 115a ff.) diffuses emergency powers across Bundestag, Bundesrat and Joint Committee. Hungary 2011 has concentrated emergency powers extensively; drafting direction is towards the German dispersed model, not the French concentrated one.
4. **Veto.** Poland's President may veto with a 3/5 override (Art. 122) — a real check. Portugal has a similar political veto. Germany's *Bundespräsident* has only a narrow constitutional veto (refusal to sign manifestly unconstitutional laws), historically used ≈ eight times.

### 4c. Head of government — formation

Two canonical mechanisms:

- **Parliament-chooses model.** Finland § 61: "The Parliament elects the Prime Minister, who is thereafter appointed to the office by the President." Germany Art. 63: "The Federal Chancellor shall be elected by the Bundestag without debate on the proposal of the Federal President." Spain Art. 99: King proposes a candidate after consulting parliamentary groups; Congress confirms by absolute majority (simple majority on second vote). Poland Art. 154: analogous multi-stage.
- **President-appoints-then-confirms model.** Ireland Art. 13.1.1: "The President shall… appoint the Taoiseach, that is, the head of the Government or Prime Minister, on the nomination of Dáil Éireann" — almost identical in function to the Finnish/German model, because the Dáil nomination is binding. Czech Art. 68: President appoints, then 30-day confidence vote — if the government fails *twice*, the Chairperson of the Chamber proposes the third candidate, a deliberate fallback against presidential abuse.

The common thread: **parliament is the real nominator**; the head of state's role is certification plus tie-breaking at the margins. The Czech fallback is the most abuse-resistant: a president unwilling to appoint the parliamentary majority's candidate can only delay, not veto.

### 4d. Head of government — removal and the constructive vote of no confidence

This is the single most important structural mechanism in the peer set, and the one where Hungary already has a good provision but where the comparative evidence supports tightening the supporting rules.

**Simple no-confidence** — parliament removes the government with no requirement to agree on a successor:
- Ireland Art. 28.10 ("The Taoiseach shall resign… upon his ceasing to retain the support of a majority in Dáil Éireann")
- Denmark ("A Minister shall not remain in office after the Folketing has passed a vote of no confidence")
- Sweden (majority of members)
- Finland § 64 ("If the Government or a Minister no longer enjoys the confidence…")
- Netherlands (no constitutional text; constitutional convention with the same effect)
- Italy Art. 94 (no-confidence requires 10% of members' signatures, three-day waiting period)
- France Art. 49 (1/10 of members to table; 48-hour cooling-off; **only votes in favour counted** — effectively requires absolute majority)

**Constructive no-confidence** — parliament must simultaneously elect a successor:
- **Germany** Art. 67 (the 1949 original): "The Bundestag may express its lack of confidence in the Federal Chancellor only by electing a successor by the vote of a majority of its Members." Art. 68 adds the chancellor's symmetric confidence-vote route to dissolution.
- **Spain** Art. 113 (the 1978 copy, post-Franco): motion needs 1/10 of members, names a candidate, 5-day cooling-off, absolute majority, signatories cannot re-submit the same session.
- **Poland** Art. 158 (1997): at least 46 deputies (1/10), names a candidate, statutory majority.
- **Slovenia** Art. 116 (1991): 10 deputies to propose, absolute majority.
- **Hungary** (current Fundamental Law Art. 21): already has constructive no-confidence.
- **Belgium** (since 1993 revision), **Lesotho**, **Albania**, **Israel** (since 2014) also adopted it.

The pattern is striking: every post-authoritarian European democracy that adopted a new constitution between 1949 and 1997 imported the constructive vote. The mechanism is now the standard for stable-executive parliamentary design. Empirically it has the effect one would expect: German chancellors have been replaced by constructive vote only twice (Schmidt 1982) — or effectively once, because the Brandt 1972 attempt failed. The Spanish mechanism was used for the first time successfully in 2018 (Rajoy → Sánchez), after forty years of deterrent effect.

**Abuse-resistance note.** Constructive no-confidence is a double-edged feature: it stabilises *any* government including an illiberal one. Germany's answer (Art. 68's symmetric confidence-vote-to-dissolution) provides the escape valve for the PM when parliament cannot agree. Hungary should retain constructive no-confidence **and** keep the confidence-vote-to-dissolution route, mirroring Germany. This is already the 2011 design; the drafting gain is in the unamendable-core question (can a future government strip constructive no-confidence? see §9).

### 4e. Cabinet structure and collective responsibility

Two recurring elements:

- **Collective responsibility clauses.** Italy Art. 95: PM "directs overall policy; ministers collectively responsible for Council acts; individually responsible for their ministries." Ireland Art. 28.4: "The Government shall be collectively responsible for the Departments of State." Netherlands constitutional convention. Germany Art. 65 (*Richtlinienkompetenz*): the Chancellor "determines and is responsible for the general guidelines of policy", but each minister runs their department independently within those guidelines. The Ireland/Italy model is more cabinet-collegial; the German model is more chancellor-dominant. Hungary's 2011 text is closer to the German variant — worth preserving.
- **Size caps.** Ireland Art. 28.1: "not less than seven and not more than fifteen members." Finland implicitly via chapter 5. The Irish hard cap is a cheap way to prevent portfolio-creation as patronage.
- **Incompatibilities.** France Art. 23 (members of the Government may not simultaneously hold parliamentary office, professional-representation positions, public employment or professional activities) — strict separation. Most others require resignation from other public office but permit MPs to serve as ministers. The French rule is abuse-resistant in a Hungarian context (prevents the PM's party from using cabinet posts as double-income parking places) but creates talent-pipeline issues; most EU states take the permissive route.

---

## 5. Legislative branch

### 5a. Unicameral vs bicameral

| Structure | Countries in set |
|---|---|
| Unicameral | Finland, Sweden, Denmark (since 1953), Portugal, Greece, Slovakia, Estonia, Lithuania, Latvia, Malta, Luxembourg, Hungary (current) |
| Bicameral with strong upper house (territorial) | Germany (Bundesrat = Land governments), Austria (Bundesrat = Land diet delegates), Switzerland (Council of States) |
| Bicameral with weak/revising upper house | Ireland (Seanad), Spain (Senate), Netherlands (Eerste Kamer), Poland (Senate), Czech Republic (Senate), Slovenia (National Council = corporatist advisory) |
| Bicameral with co-equal chambers ("perfect bicameralism") | Italy (until 2020 reforms; still substantive) |

Observations:
- **Bicameralism in unitary states has been retreating.** Denmark abolished the upper house in 1953; Sweden in 1970; New Zealand in 1951. Italy tried in 2016 and failed at referendum. The survival cases in the peer set are either federal (Germany, Austria, Switzerland) or monarchies with long continuity (Netherlands, Spain, Ireland).
- **Where a weak upper house survives in a unitary state, it is a consultative revising chamber**, not a veto chamber. Ireland's Seanad (mostly nominated/panel-elected) can delay but the Dáil can override after 90 days. Slovenia's National Council is corporatist-advisory only (40 members for "social, economic, professional and local interests") with a suspensive-veto requirement: it can force the National Assembly to re-decide, but an absolute majority of deputies then carries the law (Art. 91).
- **Hungary is a unitary state** that has been unicameral since 1949 and has no territorial logic for a second chamber. There is no comparative case in our peer set for introducing bicameralism. The Slovenian National Council is the only peer design that would plausibly retrofit to Hungary — as an **advisory-revising corporatist chamber** alongside an unchanged Országgyűlés — and even that is a heavy addition. Recommendation for Phase 3: remain unicameral; address minority/interest representation via independent institutions (Phase 6, Art. 15) rather than a second chamber.

### 5b. Lower house composition

All peer constitutions converge on:
- Universal, equal, direct, secret suffrage
- Proportional representation (often with thresholds)
- Four- or five-year terms (Ireland's seven-year constitutional maximum in Art. 16.5 is outlier and has never been used in practice)
- Parliamentary immunity for speech/debate (Germany Art. 46; Ireland Art. 15.13; Finland § 30)

Notable differences mostly go to electoral-system design (STV, open-list PR, MMP) and will be picked up in the elections note for Phase 6.

### 5c. Legislative process and relations with the executive

Convergent mechanisms across the peer set:
- Cabinet or individual legislators may initiate legislation. France (Art. 39), Ireland, Germany, Austria all give government a privileged track for budget/finance bills.
- Presidential promulgation with a short signing window (France 15 days; Ireland 5–7 days; Germany without a deadline in Basic Law but *sine mora*).
- **Presidential return / suspensive veto.** Poland (3/5 override, Art. 122), Portugal (political veto), Italy (President may request reconsideration, Art. 74; re-adopted bill must be promulgated). Ireland's Art. 26 reference to the Supreme Court is a functional substitute — less political, more legal.
- **Legislative oversight of the executive.** Interpellations (Slovenia Art. 118; Spain Art. 110; France Art. 50-1), questions to ministers (Sweden ch. 13 § 5), committee investigations and summoning powers (Germany Art. 43; Sweden's Committee on the Constitution ch. 13).
- **Dissolution of parliament**: see §6 below, which treats dissolution as the keystone check.

---

## 6. Dissolution — the keystone check

Dissolution is the single most concentrated point at which the balance of power can tip. Peer constitutions differ substantially.

| Country | Who may dissolve | Conditions / limits |
|---|---|---|
| Germany | President, on chancellor's request after failed confidence vote (Art. 68) or after failed election of chancellor (Art. 63.4) | **No free dissolution.** The chancellor cannot trigger an election at political convenience. |
| Spain | PM proposes, King proclaims (Art. 115) | Not within one year of previous dissolution; not during a no-confidence motion; not during state of emergency. |
| France | President (Art. 12), after consulting PM and chamber presidents | **Free dissolution**, but not within one year of previous one; not during Art. 16 emergency. |
| Ireland | President on Taoiseach's advice (Art. 13.2) | President *may refuse* if Taoiseach has lost Dáil majority. |
| Italy | President (Art. 88) | Cannot dissolve in last six months of presidential term unless coincides with last six months of parliament. |
| Poland | President (Art. 98) | Only in specified cases: budget deadlock, failure of government formation under Art. 154. |
| Czech Rep. | President (Art. 35) | Only on specified triggers: failed confidence votes, 3-month gridlock on a confidence-tied bill, or 3/5 Assembly resolution requesting dissolution. |
| Slovenia | President (Art. 117) | Triggered only when no new PM is elected within 30 days of failed confidence. |
| Denmark | King (= PM), Art. 32 | Broad free dissolution, but PM must first appear before new Folketing after ministry changes. |
| Sweden | Government ch. 3 § 11 | Free dissolution, but extraordinary election does not shorten the four-year fixed cycle — the new Riksdag serves only the remainder. |
| Netherlands | Royal decree (= cabinet), Art. 64 | New elections within three months. |
| Finland | President on PM's reasoned proposal, § 26 | Not freely at presidential initiative since 2000 reform. |
| Switzerland | **Not possible.** Federal Council has fixed 4-year term. | The closest extreme at the opposite end. |

Two families emerge:
- **Free or near-free dissolution** (Denmark, Sweden, Netherlands, France, UK until 2011/repealed 2022): the PM or cabinet can trigger an election at politically favourable moments.
- **Conditional dissolution** (Germany, Spain, Poland, Czech Rep., Slovenia, Finland post-2000, Italy partly): dissolution is only possible on specified triggers, usually governmental crisis.

The conditional family is the post-authoritarian family. Germany 1949 was the first to bolt down dissolution, Spain 1978 followed, Poland 1997 and Slovenia 1991 copied the pattern. The logic is straightforward: free dissolution is an incumbent advantage that compounds with media access, patronage and the constructive vote. Hungary 2011 allows dissolution under limited conditions (failed confidence vote, failed budget), which is in the conditional family; the drafting direction is to keep this and if anything tighten it.

---

## 7. Judicial branch

### 7a. Constitutional review: centralized vs diffuse, with one outlier

**Centralized Kelsenian constitutional courts** — the dominant European model, originating with Austria's 1920 Verfassungsgerichtshof (Hans Kelsen's design) and then spreading to Germany (1949), Italy (1948), Portugal (1976), Spain (1978), and all post-communist states adopting new constitutions after 1990 including Poland, Czech Republic, Slovakia, Slovenia, Croatia, Lithuania, Estonia (Riigikohus, partially), Hungary. Hallmarks:
- A specialised court, separate from the ordinary judiciary
- Exclusive or near-exclusive jurisdiction over constitutional questions
- Mixed-origin appointments (nominations from multiple branches, often requiring qualified majorities)
- Fixed, non-renewable, staggered terms
- Power to annul legislation *erga omnes*

**Diffuse review** — every court may set aside an unconstitutional statute; the apex court's ruling has de facto precedential weight but no separate constitutional jurisdiction: Ireland (High Court upwards, Art. 34.3.2), Denmark, Norway (ordinary Supreme Court review since 1866), Estonia partly (Supreme Court sits as the Constitutional Review Chamber).

**Explicit prohibition on review of Acts of Parliament — Netherlands, Art. 120**: "The constitutionality of Acts of Parliament and treaties shall not be reviewed by the courts." This is a deliberate doctrine of parliamentary supremacy. The Dutch compensate with strong preventive scrutiny via the Raad van State and with ECHR-based review (which is not a review of statutes against the Constitution but against the ECHR). This is a notable outlier in the EU and **the drafting rule is simple: do not follow the Netherlands on this.** Hungary's tradition, the German model, and the post-authoritarian consensus all support a strong constitutional court.

### 7b. Appointment of constitutional-court judges — where abuse-resistance lives

This is the single highest-stakes question for a Hungarian redraft, because judicial packing via simple majority was the 2011–2013 mechanism that neutralised the Constitutional Court.

| Country | Number of judges | Appointment | Term | Supermajority? |
|---|---:|---|---|---|
| Germany (BVerfG) | 16 (two senates) | 8 by Bundestag + 8 by Bundesrat | 12 years, non-renewable | **2/3 in both chambers** |
| Austria (VfGH) | 14 + 6 substitutes | Federal President on nomination: 6+3 by Federal Government; 3+2 by Nationalrat; 3+1 by Bundesrat | Until 70 | No explicit supermajority; but multi-source |
| Italy | 15 | 5 by President, 5 by Parliament in joint session, 5 by supreme courts | 9 years, non-renewable | **2/3 for parliament's 5, reduced to 3/5 after third ballot** |
| Spain | 12 | 4 by Congress, 4 by Senate, 2 by Government, 2 by General Council of the Judiciary | 9 years, staggered 1/3 every 3 years | **3/5 in each chamber** |
| Portugal | 13 | 10 by Assembly, 3 co-opted by the 10 | 9 years, non-renewable | **2/3 of Assembly** |
| France (Conseil constitutionnel) | 9 + former Presidents | 3 by President, 3 by National Assembly President, 3 by Senate President | 9 years, non-renewable, staggered 1/3 every 3 years | No — but multi-source |
| Poland (TK) | 15 | All by Sejm | 9 years, non-renewable | Simple majority — **the hole the 2015 crisis exploited** |
| Czech Rep. | 15 | President with Senate consent | 10 years | Senate confirmation = de facto cross-party |
| Slovenia | 9 | National Assembly on presidential nomination | 9 years, non-renewable | Absolute majority |
| Hungary (current) | 15 | Parliament on proposal of a nominating committee | 12 years, non-renewable | 2/3 — but committee composition was the 2010 hole |

Lessons for Hungarian redraft:
1. **Qualified majority is necessary but not sufficient.** Hungary's 2/3 rule in 2010 was defeated because one party held 2/3. Germany survived because Bundestag 2/3 *and* Bundesrat 2/3 are both required, and the Bundesrat is populated by Land governments — so identity-of-majority across both is near-impossible.
2. **Split-body appointments.** Germany (Bundestag + Bundesrat), Italy (three distinct sources), Spain (Congress + Senate + Government + CGPJ), Austria (Government + Nationalrat + Bundesrat) all use multi-source appointments. With no territorial second chamber in Hungary, the substitute must be constructed *inside* the parliamentary process — options include mandatory cross-party nominating committees with minority seats, judicial-council cross-participation, and presidential filtering.
3. **Staggered terms.** Spain, France, the US all stagger — it prevents a one-term majority from appointing a whole court. Hungary's 12-year single-batch cycle is vulnerable; stagger 1/3 every 4 years.
4. **Non-renewable long term** is the uniform choice (9–12 years). Germany's 12-year non-renewable is the strongest independence guarantee.
5. **Fallback mechanisms when appointments deadlock.** Germany and Italy have no explicit fallback — deadlocks have happened (Italy 2013–14) but have been resolved politically. The Irish Art. 26 / Czech Senate-consent routes show softer alternatives.

### 7c. Judicial councils for ordinary courts

**Judicial council** (Conseil Supérieur de la Magistrature, Consejo General del Poder Judicial, Consiglio Superiore della Magistratura etc.) is the dominant EU model for ordinary-court appointments, promotion and discipline. Present in: France, Italy, Spain, Portugal, Poland, Slovenia, Romania, Bulgaria, Croatia, Malta, Belgium. Absent or marginal in: Germany (ordinary courts are Länder competence; federal top courts appointed via Richterwahlausschuss mixing federal and Land ministries), Austria, Netherlands, Denmark, Sweden (ordinary appointments by the Government on independent-commission advice), Finland, Ireland (Judicial Appointments Commission added 2022–2024), Estonia.

**Composition and appointment of the judicial council is the abuse-resistance point.** Italy Art. 104: Chief Judge and Chief Prosecutor ex officio; 2/3 elected by judges from within the judiciary; 1/3 elected by Parliament from law professors and 20-year lawyers. Spain Art. 122: 12 judges elected by judiciary, 4+4 by Congress and Senate — and **this is precisely the provision that has been a subject of domestic crisis and ECJ scrutiny**, because in 1985 Spain gave Parliament the power to elect the 12 judicial seats too, compromising the model.

Drafting take: Italy's "majority elected by judges" (CSM) rule is the most abuse-resistant judicial-council design in the peer set. Hungary currently has the Országos Bírói Tanács (OBT) but its powers have been progressively hollowed out since 2011; a redraft should constitutionalize the council's composition (2/3 elected by judges), its core competences (appointments, promotions, discipline), and its independence from the Minister of Justice.

### 7d. Judicial independence guarantees

Convergent across the peer set, with slight wording variation:
- Irremovability except by court-process decision and for stated cause (France Art. 64: "Judges shall be irremovable from office"; Italy Art. 107; Denmark part VI; Ireland Art. 35.4: "may not be removed except for stated misbehaviour or incapacity… upon resolutions passed by [both houses]")
- Salary protection (Ireland Art. 35.5; Germany via *Richterbesoldungsgesetz*; Sweden)
- Incompatibility with political office (Sweden, Ireland Art. 35.3)
- Mandatory retirement age **set in constitution, not statute**: this is a lesson from the Hungarian 2012 judicial early-retirement controversy (EU C-286/12) where the retirement age was in ordinary law and could be lowered from 70 to 62. Peer constitutions that constitutionalize the age: Denmark (65), Italy (mandatory retirement set by statute but judicial independence including immovability in Art. 107 blocks weaponization), Ireland (age limits set in ordinary law, but Ireland has never had an attempted weaponisation because judges' removal requires both-houses resolution). Germany does *not* set the retirement age in the Basic Law — but the *Richterwahlausschuss* and federalism neutralise that gap. For Hungary, putting the retirement age in the Constitution is a cheap structural firewall.

---

## 8. Specific cross-cutting mechanisms worth extracting

### 8a. Unamendable core (*Ewigkeitsklausel*)

Germany Art. 79(3): "Amendments to this Basic Law affecting the division of the Federation into Länder, their participation on principle in the legislative process, or the principles laid down in Articles 1 and 20 shall be inadmissible." This includes the separation-of-powers principle (via Art. 20).

Italy Art. 139: "The form of Republic shall not be a matter for constitutional amendment." Limited but points at the same idea.

Portugal Art. 288: lists 14 specific unamendable items including separation of powers, plural expression, fundamental rights, independence of courts, lay character of the state.

Czech Rep. Art. 9(2): "Any changes in the essential requirements for a democratic state governed by the rule of law are impermissible."

This is the core abuse-resistance device for a country that has experienced its constitution being re-written by a two-thirds majority government. It is covered in more detail in the Phase 7 note (Art. 16 — amendment procedure), but **the structure-of-government note needs to flag that the constitutional architecture — parliamentary system with constructive no-confidence, qualified majority for CC judges with split sources, independent judiciary — should be entrenched in the unamendable core.** Listing "separation of powers" as unamendable (Portuguese model) is the cleanest way to prevent a future majority from abolishing the mechanisms this note has been analysing.

### 8b. Ombudsman / parliamentary commissioner for fundamental rights

Sweden invented the Justitieombudsman in 1809 (ch. 13 § 6 of the Instrument of Government — four ombudsmen elected by the Riksdag). Finland has the Parliamentary Ombudsman plus a government-side Chancellor of Justice. Denmark adopted the Nordic model in 1955. It is now near-universal in the EU (Spain's Defensor del Pueblo, Portugal's Provedor de Justiça, Poland's Rzecznik Praw Obywatelskich). Hungary has an Alapvető Jogok Biztosa. This is Phase 6 material (Art. 15); noted here only because parliamentary supervision is a *fourth* power alongside the three classical branches in the Nordic model, sometimes theorised as such in the literature (Swedish "kontrollmakten").

### 8c. Counter-signature requirement

The head-of-state countersignature rule is a silent but powerful separation-of-powers device:
- Germany Art. 58: "Orders and decrees of the Federal President shall require for their validity the countersignature of the Federal Chancellor or of the competent Federal Minister."
- Netherlands Art. 47 (and constitutional convention): no royal decree without ministerial signature.
- Spain Art. 64: all royal acts require PM/ministerial countersignature; **the person countersigning bears the responsibility**.
- Italy, Austria, Denmark: similar.

The countersignature rule does two things: (i) prevents unilateral action by an unelected or ceremonially-legitimated head of state; (ii) parks political responsibility on the elected government. Hungary's Alaptörvény has a countersignature rule for the president (Art. 9(4)); it should be preserved and its list of exceptions kept short.

### 8d. Emergency powers

Dispersion is the pattern in parliamentary systems. Germany Art. 80a, 115a–l distributes emergency authority across Bundestag, Bundesrat, Joint Committee (Gemeinsamer Ausschuss) with strict parliamentary re-confirmation every 6 months. France Art. 16 concentrates emergency power in the President — an outlier widely criticised. Austria, Italy, Spain, Portugal, Poland, Slovenia all require parliamentary declaration or immediate parliamentary control over emergency measures.

Hungary's 2011 text has been amended repeatedly on emergency powers, with a trajectory towards concentration (Ninth Amendment 2020). The drafting direction is the German dispersed model, not the French concentrated one. This is a Phase 6/7 topic but flagged here because emergency powers are the pressure valve that tests separation of powers under stress.

---

## 9. Patterns, divergences, gaps

### 9a. Patterns that converge across almost all of the EU top-26

1. Parliamentary system; head of state is low-power, head of government is leader of the legislative majority.
2. Explicit or implicit separation of powers with constitutional-court protection.
3. Constitutional court with mixed-origin appointments, qualified majorities in the strongest cases (Germany, Italy, Portugal, Spain).
4. Judicial independence guarantees: irremovability, salary protection, incompatibility with political office.
5. Parliamentary accountability of the cabinet through questions, interpellations, committee investigations.
6. Countersignature requirement for head-of-state acts.
7. Ombudsman/parliamentary commissioner for fundamental rights.
8. At least weak preventive review of legislation (by constitutional court, council of state, or presidential referral).

### 9b. Notable divergences within the EU

- **Bicameralism**: strong (Germany/Austria federal, Switzerland), weak-revising (Ireland, Netherlands, Spain, Czech Rep., Poland), or absent (Sweden, Finland, Denmark, Portugal, Hungary).
- **Constructive vs. simple no-confidence**: the post-authoritarian split runs along this line.
- **Free vs. conditional dissolution**: again the post-authoritarian split.
- **Who reviews legislation**: centralized constitutional court vs diffuse Supreme Court review vs Netherlands-style prohibition.
- **Semi-presidential vs. pure parliamentary**: France, Portugal, Lithuania, Romania, Croatia vs. the majority parliamentary.

### 9c. Gaps — what peer constitutions are silent on

- **Cardinal/organic-law entrenchment**. Most peer constitutions do **not** have a wide category of cardinal/organic laws. The French *lois organiques* and Spanish *leyes orgánicas* exist but are narrow and enumerated. The Hungarian "sarkalatos törvény" is much broader than either. This is the Phase 3 (Art. 9) issue; flagged here because it is the main abuse point of the 2011 Hungarian architecture.
- **Political-party funding**. Implicit in most peer constitutions; Germany has it in Art. 21, almost all others leave it to statute. Not constitutional-structure material.
- **Independent regulatory bodies**. Most constitutions leave these to statute except for the central bank (Germany Art. 88) and state audit (Germany, Italy, Spain, Poland). The Hungarian pattern of constitutionalising the Media Authority, the Budget Council, and other independent bodies in the Alaptörvény is unusual — and has been used as a veto point by the 2010–2022 government. The drafting rule is to leave most independent bodies to ordinary law, constitutionalise only their independence as a principle.

### 9d. Abuse-resistance summary for the Hungarian context

Cross-referencing this note with `PLAN.md §7`:

| Risk vector | Mechanism to import | Source |
|---|---|---|
| Constitutional court packed by simple majority | Mandatory qualified majority + split-source nomination + staggered terms | Germany (2/3 both chambers), Italy (three sources), Spain (3/5 in Congress and Senate, plus appointments by Government and CGPJ) |
| Judicial independence eroded by retirement-age statute | Retirement age in constitution | Denmark Art. 64 (65 years) |
| Parliament dissolved for electoral advantage | Conditional dissolution only | Germany Art. 68, Spain Art. 115 ("not within one year") |
| Ministers avoid accountability | Countersignature + cabinet collective responsibility + interpellation rights in constitution | Netherlands Art. 42, Italy Art. 95, Slovenia Art. 118 |
| Cardinal-law entrenchment of policy | Explicit closed list of what may be entrenched | France (closed list of *lois organiques*) |
| Abolition of separation-of-powers architecture by future majority | Unamendable core including Art. 20-style clause | Germany Art. 79(3), Portugal Art. 288, Czech Rep. Art. 9(2) |

### 9e. Provision durability buckets (per `PLAN.md §3b`)

| Provision | Bucket | Evidence |
|---|---|---|
| Explicit separation-of-powers clause | Durable under revision | Portuguese, Polish, Slovenian, Czech, Finnish, Irish clauses have never been weakened across revisions |
| Constructive vote of no confidence | Durable under revision | Unaltered in Germany since 1949; unaltered in Spain since 1978; unaltered in Poland since 1997; unaltered in Slovenia since 1991 |
| Constitutional court with multi-source appointment + qualified majority | Durable + widely spreading | Unaltered in Germany since 1949; copied into every post-communist constitution |
| Dedicated ombudsman | Durable + widely spreading | Unchanged in Sweden since 1809; adopted by every EU state |
| *Ewigkeitsklausel* entrenchment | Durable, widely spreading recent | Germany 1949; Czech Rep. 1992; Portugal 1976; spreading |
| Perfect bicameralism with co-equal chambers | Adopted and partly repealed | Italy has attempted reform (failed 2006, failed 2016, partial 2020); most unitary states have abandoned it |
| Wide presidential emergency powers à la France Art. 16 | Adopted and partly repealed / increasingly criticized | France 2008 constrained Art. 16; post-1990 constitutions have not copied it |
| Broad category of cardinal/organic laws (Hungarian model) | Adopted and partly repealed | French *lois organiques* are much narrower than the Hungarian equivalent; Spanish *leyes orgánicas* are enumerated; Hungary's expansive category is an outlier |

---

## 10. Implications for the drafting project

### 10a. What to keep from the current Fundamental Law (2011)

- Parliamentary system with unicameral Országgyűlés
- Indirectly elected President (Art. 10 of this draft project, Phase 4)
- Constructive vote of no confidence
- Conditional dissolution
- Constitutional Court with 2/3 parliamentary supermajority
- Countersignature for presidential acts

### 10b. What to import from peer constitutions

- **Explicit separation-of-powers clause** (Art. 1 / Art. 8 territory). Polish Art. 10 or Portuguese Art. 111 as the model.
- **Multi-source / cross-party nominating mechanism for Constitutional Court judges**, since there is no second chamber to split the appointment. Candidates: (i) nominating committee with mandatory opposition seats, (ii) judicial council cross-participation, (iii) presidential filtering with Senate-style absolute-majority bar on re-nomination.
- **Staggered 1/3-every-4-years CC appointments**.
- **Retirement age for CC and senior ordinary judges constitutionalized**, not left to ordinary law.
- **Constitutionalized judicial council with 2/3 elected by judges** (Italian CSM model).
- **Ombudsman's and parliamentary commissioners' core independence** constitutionalized (already partially present; tighten).
- **Closed list of matters that may be cardinal law** (Phase 3 — Art. 9 focus, but flagged here because it is the single largest abuse lever in the 2011 architecture).
- **Unamendable core** listing the democratic republic, human dignity, EU membership, the independence of the judiciary, and separation of powers itself.
- **Dispersed emergency powers** mirroring Germany Art. 80a / 115a ff., not France Art. 16.

### 10c. What NOT to import

- Semi-presidentialism (France, Portugal): no indigenous tradition; creates rival-mandate friction.
- Swiss collegial executive: no tradition, no plausible transition.
- Netherlands prohibition on review of Acts of Parliament (Art. 120): diametrically opposed to the Hungarian need for a strong constitutional court.
- Italian perfect bicameralism or any new second chamber: no territorial or federal logic in Hungary.
- Wide cardinal-law categories: the French *lois organiques* are enumerated and narrow; Hungarian practice since 2011 is expansive and the drafting direction is to tighten, not broaden.
- Free dissolution (Sweden, Denmark, Netherlands): the majoritarian trap.

### 10d. Hungary-specific adaptations (per `PLAN.md §4b`)

- **No second chamber.** Ruling out Germany/Austria/Switzerland territorial split-appointment designs for the Constitutional Court; substitutes must live inside a unicameral process.
- **No federalism.** Inter-branch balance must be carried entirely by the three branches plus independent institutions; it cannot be carried by the Länder/Bundesrat vertical check.
- **Existing civil-law and civil-procedure infrastructure.** The judicial council, the public prosecutor and the administrative courts already exist; the redraft is about independence guarantees, not structural invention.
- **2011 text's pathologies** — captured Constitutional Court, expanded cardinal-law scope, retirement-age manipulation, emergency-power accretion — are the specific pressure points. Each mechanism in §10b above is pointed at one of these.

---

## 11. Follow-up questions for the per-branch phases

- **Phase 3, Art. 8–9 (legislature):** closed list of cardinal-law matters; how to design cross-party minority rights (committees, inquiry); interpellation and question-time constitutional entrenchment.
- **Phase 4, Art. 10–11 (executive):** Ireland-Art.-26-style pre-signing review by the Constitutional Court; retention of the 2011 Hungarian indirect presidential election with a supermajority + fallback; countersignature exception list.
- **Phase 5, Art. 12–13 (judiciary):** the full appointment mechanism for the Constitutional Court (absent a second chamber, which is our hardest design problem); the judicial council composition; retirement age; the Court's jurisdiction over constitutional amendments (German *Ewigkeitsklausel* question).
- **Phase 6, Art. 14–15 (elections/independent institutions):** electoral-delimitation commission; media and audit bodies; ombudsman variants.
- **Phase 7, Art. 16 (amendment):** unamendable core; whether to require referendum for structural amendments (Irish model); multi-session requirement (Estonian model).

---

## 12. Attribution

Primary source of constitutional text: **Constitute Project** (CC BY-NC 3.0). Specific constitutions consulted: Ireland 1937 (revision 2019), Germany Basic Law 1949 (revision 2014), Austria 1920 (revision 2013), Finland 1999 (revision 2011), Sweden 1974 (revision 2012), Denmark 1953, Netherlands 1814 (revision 2008), Spain 1978 (revision 2011), Portugal 1976 (revision 2005), Poland 1997 (revision 2009), Italy 1947 (revision 2020), Slovenia 1991 (revision 2016), Czech Republic 1992 (revision 2013), France 1958 (revision 2008), Switzerland 1999 (revision 2014).

Secondary literature on provision durability: Comparative Constitutions Project v5/v6 (not re-queried in this session; cited as scaffold in `PLAN.md §3b`).

Session marker: `constitution-research-04-structure-of-government-separation-of-powers`.
