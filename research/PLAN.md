# Research Plan: Új Magyar Alkotmány

*Last updated: 2026-04-14 (weighting scheme revised)*

---

## 1. Data Access

### Constitute Project API

Base URL: `https://www.constituteproject.org/service/`  
No authentication required. All responses are JSON.

Key endpoints for this project:

| Endpoint | Use |
|---|---|
| `constitutions?lang=en` | List all constitutions with metadata (year, word count, in-force status) |
| `topics?lang=en` | Full topic taxonomy (use once to orient research) |
| `constopicsearch?key=KEY` | Which constitutions cover a given topic |
| `sectionstopicsearch?key=KEY&cons_id=ID` | Extract the exact text of a topic from a specific constitution |
| `textsearch?q=TERM&cons_id=ID` | Free-text search within a constitution |
| `html?cons_id=ID` | Full text of a constitution in HTML |

**Typical workflow for one article:**
```
1. GET /constopicsearch?key=TOPIC_KEY  →  list of constitutions covering the topic
2. Filter to Tier 1–2 countries (see §3)
3. GET /sectionstopicsearch?key=TOPIC_KEY&cons_id=ID  →  extract the relevant text
4. Compare, distil best-practice language, note in inspired_by block
```

Constitution IDs follow the pattern `Germany_1949`, `Ireland_1937`, `Finland_1999`, etc.

### Comparative Constitutions Project (CCP)

Download from [comparativeconstitutionsproject.org/download-data](https://comparativeconstitutionsproject.org/download-data/):

- **Constitutional Characteristics v5.0** — coded variables for 200+ constitutions (rights, institutions, amendment rules). Use for systematic comparison across topics.
- **Constitutional Chronology v6.0** — timeline of changes since 1789. Use to verify provision longevity: a provision that survived multiple revisions scores higher than one recently added.

Both are ZIP archives. No API; download once and query locally.

---

## 2. Weighting Scheme

Each potential source constitution receives a **composite relevance score** governing how much weight its provisions receive during drafting.

### Factors and weights

| Factor | Weight | Direction | Source |
|---|---|---|---|
| Democracy Index 2024 | 25% | Higher = better | EIU |
| Constitutional longevity | 20% | More years = better (log-scaled) | Constitute API / CCP Chronology |
| Social Connectedness Index with Hungary | 20% | Higher = better (log-scaled) | Facebook SCI, country-pair |
| Cultural distance from Hungary | 20% | **Lower = better** (closer = higher weight) | PSW 2024 cultural distance, std. score |
| GDP per capita PPP 2026 | 15% | Higher = better (log-scaled) | IMF 2026 |

**EU membership multiplier** (applied after computing the raw composite):

| Status | Multiplier | Rationale |
|---|---|---|
| EU member | × 1.00 | Full weight; alignment required on several topics |
| Non-EU democratic | × 0.65 | Valid models but no EU compatibility obligation |
| EU accession candidate | × 0.55 | Transitional constitutions; useful for post-communist comparisons |

The multiplier ensures EU constitutions remain primary references on topics where member-state alignment matters (fundamental rights charter, EU law supremacy, state aid, etc.), while keeping high-quality non-EU democracies in the picture for topics where EU law is silent.

### Scores: EU members and selected non-EU countries

*Cult. dist. = PSW 2024 standardised cultural distance from Hungary. More negative = closer.*

| Tier | Country | Score | Dem. | Since | SCI w/HU | Cult.dist. | GDP PPP | Status |
|---|---|---|---|---|---|---|---|---|
| **1** | Austria | 0.661 | 8.28 | 1920 | 209,675 | −0.47 | 78,334 | EU |
| **1** | Luxembourg | 0.660 | 8.88 | 1868 | 34,219 | −0.09 | 156,719 | EU |
| **1** | Ireland | 0.638 | 9.19 | 1937 | 24,854 | −0.20 | 159,129 | EU |
| **1** | Netherlands | 0.633 | 9.00 | 1814 | 22,960 | −0.15 | 87,773 | EU |
| **1** | Germany | 0.617 | 8.73 | 1949 | 40,910 | −0.67 | 76,747 | EU |
| **2** | Malta | 0.592 | 7.93 | 1964 | 46,519 | −0.92 | 82,421 | EU |
| **2** | Sweden | 0.529 | 9.39 | 1974 | 12,497 | −0.20 | 77,094 | EU |
| **2** | Denmark | 0.527 | 9.28 | 1953 | 15,346 | +0.15 | 89,667 | EU |
| **2** | Belgium | 0.518 | 7.64 | 1831 | 10,087 | −0.30 | 78,334 | EU |
| **2** | Greece | 0.513 | 8.07 | 1975 | 5,751 | −1.45 | 47,175 | EU |
| **2** | Slovakia | 0.502 | 7.21 | 1992 | 105,823 | −0.92 | 49,466 | EU |
| **2** | Slovenia | 0.502 | 7.82 | 1991 | 17,198 | −1.12 | 60,664 | EU |
| **2** | Finland | 0.493 | 9.30 | 1999 | 9,603 | −0.52 | 68,861 | EU |
| **2** | Estonia | 0.492 | 8.13 | 1992 | 7,046 | −1.34 | 51,653 | EU |
| **2** | Cyprus | 0.491 | 7.38 | 1960 | 16,569 | −0.81 | 67,796 | EU |
| **2** | Czech Rep. | 0.483 | 8.08 | 1993 | 15,128 | −0.86 | 63,550 | EU |
| **2** | Spain | 0.469 | 8.13 | 1978 | 6,645 | −0.84 | 59,187 | EU |
| **2** | Portugal | 0.468 | 8.08 | 1976 | 3,915 | −1.11 | 52,841 | EU |
| **3** | Norway | 0.453 | 9.81 | 1814 | 10,289 | −0.41 | 115,548 | non-EU |
| **3** | Latvia | 0.440 | 7.66 | 1991 | 4,805 | −1.34 | 45,840 | EU |
| **3** | Lithuania | 0.437 | 7.59 | 1992 | 3,660 | −1.27 | 61,052 | EU |
| **3** | Poland | 0.427 | 7.40 | 1997 | 4,384 | −1.33 | 59,792 | EU |
| **3** | France | 0.423 | 7.99 | 1958 | 3,525 | −0.42 | 68,567 | EU |
| **3** | Italy | 0.419 | 7.58 | 1947 | 5,728 | −0.35 | 65,761 | EU |
| **3** | Iceland | 0.410 | 9.45 | 1944 | 24,976 | −0.50 | 82,730 | non-EU |
| **3** | Romania | 0.407 | 5.99 | 1991 | 85,021 | −0.77 | 50,783 | EU |
| **3** | UK | 0.394 | 8.28 | 1689 | 17,964 | −0.28 | 67,585 | non-EU |
| **3** | Bulgaria | 0.384 | 6.34 | 1991 | 5,862 | −1.49 | 45,642 | EU |
| **3** | Croatia | 0.383 | 6.50 | 1991 | 14,934 | −0.90 | 54,359 | EU |
| **3** | Switzerland | 0.368 | 9.03 | 1999 | 66,514 | −0.29 | 105,680 | non-EU |
| **4** | New Zealand | 0.339 | 9.61 | 1852 | 3,478 | +0.06 | 58,308 | non-EU |
| **4** | Australia | 0.308 | 8.68 | 1901 | 3,555 | −0.05 | 74,755 | non-EU |
| **4** | Canada | 0.274 | 8.84 | 1982 | 4,417 | −0.10 | 70,006 | non-EU |
| **4** | USA | 0.271 | 7.85 | 1788 | 1,898 | +0.35 | 94,430 | non-EU |
| **4** | Serbia | 0.192 | 6.57 | 2006 | 64,986 | −0.64 | 34,863 | cand. |
| **4** | Ukraine | 0.154 | 5.69 | 1996 | 28,857 | −0.87 | 22,443 | cand. |
| **4** | Montenegro | 0.139 | 6.04 | 2007 | 11,726 | −0.73 | 36,333 | cand. |
| **4** | N. Macedonia | 0.138 | 5.97 | 1991 | 7,909 | −0.62 | 31,746 | cand. |

**Practical guidance:**
- **Tier 1** (score ≥ 0.60): Primary drafting references. Always consult first; their wording is the starting point for every article. Note that Austria ranks first, driven by the highest SCI with Hungary by a wide margin (209,675 — more than double Slovakia in second).
- **Tier 2** (0.45–0.60): Important secondary references. Consult on every topic; often supply the best model where Tier 1 offers no clear precedent. Germany belongs here by composite score but should be treated as Tier 1 in practice for its Grundgesetz quality and anti-abuse architecture.
- **Tier 3** (0.35–0.45): Selective. Consult when a topic is a known strength of that country — Norway on rights, Switzerland on direct democracy, Romania/Slovakia on post-communist transition — or when Tier 1–2 solutions seem culturally mismatched.
- **Tier 4** (< 0.35): Background only. The English-speaking common-law countries (Canada, Australia, New Zealand) offer useful rights catalogues despite low scores; use them for specific clauses rather than whole articles.

---

## 3. Constitution Prioritisation: What to Watch For

Certain topics are not neutral for Hungary given its constitutional history since 2010. These deserve extra scrutiny and abuse-resistance testing.

| Topic | Risk in Hungarian context | What to borrow |
|---|---|---|
| Constitutional court | Jurisdiction stripped; packed with loyalists | Germany: broad jurisdiction, staggered terms, qualified majority for appointment |
| Amendment procedure | 2/3 supermajority alone is insufficient | Ireland: mandatory referendum for certain changes; unamendable core (German *Ewigkeitsklausel*) |
| Electoral system | Gerrymandering; media capture | Independent delimitation commission (Ireland, Netherlands) |
| Executive power | PM dominance; cardinal laws used to entrench policy | Finland: shared presidential/PM model; limits on cardinal/organic laws |
| Judicial independence | Appointment politicised; mandatory retirement age weaponised | Denmark/Netherlands: judicial appointments via independent council |
| Checks on public media | State capture of public broadcaster | Finland, Germany: independent oversight boards for public media |
| EU law supremacy | Sovereignty-based challenges to EU law | Germany art. 23; Estonia art. 1: explicit EU integration clauses |
| Human dignity | Used selectively | Germany art. 1: inviolable, unamendable, foundational to all other rights |

---

## 4. Topic-by-Topic Research Schedule

Articles are grouped into phases. Complete one phase before moving to the next, as later articles build on earlier ones.

### Phase 1 — Foundations (Articles 1–3)

These set the frame for everything else. Do not draft later articles until Phase 1 is settled.

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 1 — State definition and basic principles** | `preamble`, `Basic_Principles`, `State_Definition_and_Symbols` | Germany (art. 20), Ireland (art. 5–6), Finland (§ 1–2) |
| **Art. 2 — Human dignity and the rights framework** | `rights_and_duties` (parent), `Physical_Integrity_Rights` | Germany (art. 1), Netherlands (art. 10), Ireland (art. 40) |
| **Art. 3 — EU membership and international law** | `Explicit_References_to_Int_Law`, `Treaties` | Germany (art. 23), Estonia (art. 1), Austria (§ 9) |

**API calls for Phase 1:**
```
GET /sectionstopicsearch?key=preamble&cons_id=Germany_1949
GET /sectionstopicsearch?key=Basic_Principles&cons_id=Ireland_1937
GET /sectionstopicsearch?key=Explicit_References_to_Int_Law&cons_id=Germany_1949
```

---

### Phase 2 — Rights Catalogue (Articles 4–7)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 4 — Civil and political rights** | `Civil_and_Political_Rights` | Netherlands, Ireland, Germany |
| **Art. 5 — Legal procedural rights** | `Legal_Procedural_Rights` | Germany, Austria, Denmark |
| **Art. 6 — Social and economic rights** | `Social_Rights`, `Economic_Rights` | Finland (§ 15–20), Portugal (consult despite Tier 4: strong social rights tradition) |
| **Art. 7 — Equality and minority rights** | `Minority_Rights` | Netherlands (art. 1), Germany (art. 3), Slovenia (arts. 64–65 on minorities — Tier 4 exception) |

---

### Phase 3 — Legislature (Articles 8–9)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 8 — Parliament: structure and powers** | `Structure_of_the_Legislature`, `First_Chamber`, `Legislative_Independence_and_Power` | Sweden (unicameral), Denmark, Finland |
| **Art. 9 — Legislation and cardinal laws** | `Legislation`, `Special_Legislation`, `Legislative_Rules_and_Restrictions` | Germany (organic law limits), Ireland, Netherlands |

**Key question for Art. 9:** Hungary has used cardinal (super-majority) laws to entrench ordinary policy. Research how Germany's *einfaches Gesetz* / *Verfassungsgesetz* distinction prevents this, and how Ireland limits the scope of constitutional amendments by referendum.

---

### Phase 4 — Executive (Articles 10–11)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 10 — Head of state** | `Head_of_State`, `Executive_Independence_and_Power` | Germany (ceremonial president), Ireland (semi-ceremonial), Finland (shared) |
| **Art. 11 — Government and Prime Minister** | `Head_of_Government`, `Cabinet`, `Structure_of_the_Executive` | Germany (constructive vote of no confidence), Sweden, Denmark |

**Key question for Art. 11:** The constructive vote of no confidence (Germany, Spain) prevents destabilising governments without a ready alternative. Strongly consider.

---

### Phase 5 — Judiciary (Articles 12–13)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 12 — Constitutional Court** | `Constitutional_Court`, `Judicial_Review` | Germany, Austria, Spain |
| **Art. 13 — Ordinary courts and judicial independence** | `Judicial_Autonomy_and_Power`, `Ordinary_Courts`, `Supreme_Court`, `Administrative_Courts` | Netherlands, Denmark, Ireland |

**Key question for Art. 12:** Appointment process is critical. Research: staggered terms, qualified majority requirements, age limits set in constitution (not statute), and scope of jurisdiction — specifically whether it can review constitutional amendments themselves (Germany: yes, via *Ewigkeitsklausel*).

---

### Phase 6 — Elections and Democratic Oversight (Articles 14–15)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 14 — Elections and suffrage** | `Electoral_Rules_and_Regulations`, `Suffrage_and_Turnout`, `Electoral_Oversight` | Ireland (STV, independent commission), Netherlands, Denmark |
| **Art. 15 — Independent institutions** | `Independent_Agencies_and_Commissions`, `Media_and_Communications` | Sweden (ombudsman origin), Germany (media oversight), Finland |

---

### Phase 7 — Amendment and Entrenchment (Article 16)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 16 — Amendment procedure and unamendable core** | `amend`, `unamend` | Ireland (mandatory referendum), Germany (*Ewigkeitsklausel*, art. 79.3), Denmark (double-election + referendum) |

**Key question:** What belongs in the unamendable core? At minimum: human dignity (Art. 2), EU membership (Art. 3), the democratic republic, the separation of powers, and the rights enforcement mechanism.

---

## 5. Suggested API Script

For each article, the following pattern produces the comparative text needed:

```python
import requests, json

BASE = "https://www.constituteproject.org/service"
TIER1 = ["Austria_1945", "Luxembourg_1868", "Ireland_1937",
         "Netherlands_2008", "Germany_1949"]
TIER2 = ["Malta_1964", "Sweden_1974", "Denmark_1953", "Belgium_2014",
         "Greece_1975", "Slovakia_1992", "Slovenia_1991", "Finland_1999",
         "Estonia_1992", "Cyprus_1960", "Czech_Republic_1993", "Spain_1978",
         "Portugal_1976"]

def get_topic_sections(topic_key, cons_ids):
    params = {"key": topic_key}
    for cid in cons_ids:
        params.setdefault("cons_id", []).append(cid)
    r = requests.get(f"{BASE}/sectionstopicsearch", params=params)
    return r.json()

# Example: get 'amend' sections from all Tier 1 constitutions
results = get_topic_sections("amend", TIER1 + TIER2)
```

Save outputs to `research/raw/TOPIC_KEY.json` before processing.

---

## 6. Files to Remove from Git Before Making Repo Public

The following data files are already in `.gitignore` and untracked:

```
research/weighing/country_SCI.csv          (Facebook SCI — not for redistribution)
research/weighing/cultural_distance_PSW2024.csv  (PSW 2024 — not for redistribution)
```

They are already committed in early history. Before going public, rewrite history to remove them:

```bash
git filter-repo --path research/weighing/country_SCI.csv --invert-paths
git filter-repo --path research/weighing/cultural_distance_PSW2024.csv --invert-paths
git push --force-with-lease
```

Requires `git filter-repo` (`brew install git-filter-repo`). Do this before any collaborators fork the repo.

---

*Sources: Constitute Project (CC BY-NC 3.0); EIU Democracy Index 2024; Facebook Social Connectedness Index; PSW Cultural Distance Dataset 2024; IMF World Economic Outlook 2026.*
