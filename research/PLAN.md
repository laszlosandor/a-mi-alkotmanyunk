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

All 193 in-force constitutions on the Constitute Project are scored. No constitution is excluded — lower-scoring ones receive less weight, not zero weight.

### 2a. Country-level composite score

| Factor | Weight | Direction | Source | Notes |
|---|---|---|---|---|
| Democracy Index 2024 | 30% | Higher = better | EIU | Main quality gate |
| Document recency | 8% | **Newer = slightly better** | Constitute API `year_enacted` | Weak signal only; see §2b |
| Social Connectedness Index with Hungary | 22% | Higher = better (log-scaled) | Facebook SCI, country-pair | |
| Cultural distance from Hungary | 22% | **Lower std = better** (closer = higher weight) | PSW 2024 cultural distance, std. score | |
| GDP per capita PPP 2026 | 18% | Higher = better (log-scaled) | IMF 2026 | Proxy for prosperity |

Missing SCI or cultural distance values are imputed with the global median for those variables.

**EU membership multiplier** (applied after computing the raw composite):

| Status | Multiplier | Rationale |
|---|---|---|
| EU member | × 1.00 | Alignment required on rights charter, EU law supremacy, etc. |
| Non-EU democratic | × 0.65 | Valid models where EU law is silent |
| EU accession candidate | × 0.55 | Useful for post-communist comparisons; constitutions in flux |

### 2b. Document recency vs. provision longevity

These are two distinct signals that must not be conflated:

**Document recency** (in the composite score, 8% weight, newer = slightly better): A constitution drafted recently, by a stable democracy, is more likely to reflect contemporary values and address modern governance challenges. Switzerland's 1999 Federal Constitution is not worse than Germany's 1949 Grundgesetz for being younger — it was a deliberate, systematic rewrite. The recency factor is kept at low weight (8%) because:
- Old documents (Netherlands 1814, Belgium 1831, Luxembourg 1868) have been continuously amended and their actual content is modern, even though the date is old. Do not discount these on longevity grounds.
- Young documents in unstable states are already filtered by the Democracy Index.

**Provision longevity** (applied during article drafting, not in the country score): The key question at the article level is not "how old is this constitution?" but "how many democracies have kept this specific provision, and for how long?" Provisions that spread widely and are never repealed are strong bets. Provisions that appear and disappear are warning signs.

*Operational note:* When drafting each article, use the CCP Constitutional Chronology v6 to check whether a provision type has been gaining or losing ground over time. A separation-of-powers clause present in nearly every democracy since 1945 is a different kind of evidence from a directive principle adopted by ten countries in the 1990s and quietly dropped by most. Elective monarchy is another example: still present in some constitutions, but the trend is clearly away from it.

### 2c. Full ranking (top 50 of 174 scored)

All 26 EU member states score above 0.67 and occupy the top 24 positions, as intended. The × 0.65 non-EU multiplier brings even strong non-EU democracies (Norway 9.81 democracy score) below the EU cluster.

*Cult. dist. = PSW 2024 standardised score, more negative = closer. `*` = imputed with median.*

| Rank | Country | Score | Dem. | Year | SCI w/HU | Cult.dist. | GDP PPP | Status |
|---|---|---|---|---|---|---|---|---|
| 1 | Malta | 0.815 | 7.93 | 1964 | 46,519 | −0.92 | 82,421 | EU |
| 2 | Austria | 0.815 | 8.28 | 1920 | 209,675 | −0.47 | 78,334 | EU |
| 3 | Germany | 0.812 | 8.73 | 1949 | 40,910 | −0.67 | 76,747 | EU |
| 4 | Slovakia | 0.805 | 7.21 | 1992 | 105,823 | −0.92 | 49,466 | EU |
| 5 | Ireland | 0.801 | 9.19 | 1937 | 24,854 | −0.20 | 159,129 | EU |
| 6 | Slovenia | 0.800 | 7.82 | 1991 | 17,198 | −1.12 | 60,664 | EU |
| 7 | Estonia | 0.798 | 8.13 | 1992 | 7,046 | −1.34 | 51,653 | EU |
| 8 | Finland | 0.796 | 9.30 | 1999 | 9,603 | −0.52 | 68,861 | EU |
| 9 | Greece | 0.790 | 8.07 | 1975 | 5,751 | −1.45 | 47,175 | EU |
| 10 | Sweden | 0.777 | 9.39 | 1974 | 12,497 | −0.20 | 77,094 | EU |
| 11 | Poland | 0.769 | 7.40 | 1997 | 4,384 | −1.33 | 59,792 | EU |
| 12 | Luxembourg | 0.767 | 8.88 | 1868 | 34,219 | −0.09 | 156,719 | EU |
| 13 | Lithuania | 0.765 | 7.59 | 1992 | 3,660 | −1.27 | 61,052 | EU |
| 14 | Portugal | 0.760 | 8.08 | 1976 | 3,915 | −1.11 | 52,841 | EU |
| 15 | Spain | 0.760 | 8.13 | 1978 | 6,645 | −0.84 | 59,187 | EU |
| 16 | Cyprus | 0.755 | 7.38 | 1960 | 16,569 | −0.81 | 67,796 | EU |
| 17 | Denmark | 0.752 | 9.28 | 1953 | 15,346 | +0.15 | 89,667 | EU |
| 18 | Romania | 0.751 | 5.99 | 1991 | 85,021 | −0.77 | 50,783 | EU |
| 19 | Latvia | 0.745 | 7.66 | 1922 | 4,805 | −1.34 | 45,840 | EU |
| 20 | Bulgaria | 0.743 | 6.34 | 1991 | 5,862 | −1.49 | 45,642 | EU |
| 21 | Croatia | 0.735 | 6.50 | 1991 | 14,934 | −0.90 | 54,359 | EU |
| 22 | France | 0.707 | 7.99 | 1958 | 3,525 | −0.42 | 68,567 | EU |
| 23 | Italy | 0.697 | 7.58 | 1947 | 5,728 | −0.35 | 65,761 | EU |
| 24 | Belgium | 0.675 | 7.64 | 1831 | 10,087 | −0.30 | 78,334 | EU |
| 25 | Netherlands | 0.670 | 9.00 | 1814 | 22,960 | −0.15 | 87,773 | EU |
| 26 | Czech Rep. | 0.668 | 8.08 | 1993 | 15,128 | −0.86 | 63,550 | EU |
| 27 | Switzerland | 0.543 | 9.03 | 1999 | 66,514 | −0.29 | 105,680 | non-EU |
| 28 | Iceland | 0.527 | 9.45 | 1944 | 24,976 | −0.50 | 82,730 | non-EU |
| 29 | Norway | 0.494 | 9.81 | 1814 | 10,289 | −0.41 | 115,548 | non-EU |
| 30 | Japan | 0.475 | 8.10 | 1946 | 1,846 | −1.04 | 59,207 | non-EU |
| 31 | South Korea | 0.474 | 8.09 | 1948 | 2,132 | −0.90 | 68,624 | non-EU |
| 32 | Australia | 0.450 | 8.89 | 1901 | 3,555 | −0.05 | 74,755 | non-EU |
| 33 | Canada | 0.446 | 8.84 | 1867 | 4,417 | −0.10 | 70,006 | non-EU |
| 34 | New Zealand | 0.443 | 9.61 | 1852 | 3,478 | +0.06 | 58,308 | non-EU |
| 35 | Israel | 0.436 | 7.52 | 1958 | 6,583 | +0.04 | 59,095 | non-EU |
| 36 | Mauritius | 0.426 | 8.14 | 1968 | 1,851 | −0.28* | 25,000 | non-EU |
| 37 | Serbia | 0.410 | 6.57 | 2006 | 64,986 | −0.64 | 34,863 | cand. |
| 38 | Uruguay | 0.412 | 8.17 | 1966 | 745 | −0.22 | 30,000 | non-EU |
| 39 | Costa Rica | 0.412 | 8.07 | 1949 | 955 | −0.28* | 28,000 | non-EU |
| 40 | Chile | 0.411 | 8.13 | 1980 | 609 | −0.22 | 30,000 | non-EU |
| 41 | UK | 0.408 | 8.28 | 1689 | 17,964 | −0.28 | 67,585 | non-EU |
| 42 | Ukraine | 0.382 | 5.69 | 1996 | 28,857 | −0.87 | 22,443 | cand. |
| 43 | Montenegro | 0.382 | 6.04 | 2007 | 11,726 | −0.73 | 36,333 | cand. |
| 44 | USA | 0.380 | 7.85 | 1789 | 1,898 | +0.35 | 94,430 | non-EU |
| 45 | Argentina | 0.398 | 7.82 | 1853 | 614 | −0.77 | 25,000 | non-EU |
| 46 | South Africa | 0.370 | 7.14 | 1996 | 785 | −0.28* | 18,000 | non-EU |
| 47 | N. Macedonia | 0.382 | 5.97 | 1991 | 7,909 | −0.62 | 31,746 | cand. |
| 48 | Taiwan | 0.367 | 8.92 | 1947 | 785 | −0.28* | 55,000 | non-EU |
| 49 | India | 0.293 | 7.18 | 1949 | 785 | −0.28* | 10,000 | non-EU |
| 50 | Brazil | 0.283 | 6.86 | 1988 | 785 | −0.28* | 20,000 | non-EU |

**Notable observations:**
- Netherlands (0.670) and Czech Republic (0.668) moved out of the top 5 because the old document dates (1814, 1993) are mildly penalised by the recency factor. Their provisions should still be consulted as Tier 1–2 quality; the score reflects the document date, not the content.
- Switzerland (0.543) is the highest-scoring non-EU country despite the × 0.65 multiplier, because its 1999 constitution is recent, its Democracy Index is high (9.03), and its SCI with Hungary is strong (66,514).
- South Africa (1996) scores modestly but warrants selective consultation on rights catalogue design — it is widely regarded as a benchmark for post-authoritarian rights drafting.

**Practical guidance for drafting:**
- **Ranks 1–26 (all EU)**: Always consult. These are the primary pool. Weight their provisions in proportion to their score.
- **Ranks 27–44 (non-EU democracies)**: Consult where EU sources offer no clear model, or where the topic is a known strength of that country (Switzerland on direct democracy, Norway on ombudsman, Japan on pacifism clause, South Africa on rights).
- **Below rank 44**: Background only. Use the API to check if a specific provision appears in a lower-ranked constitution that also appears in high-ranked ones — convergence across diverse systems is the signal.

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
# Top-ranked EU constitutions (ranks 1–26), ordered by composite score
EU_PRIMARY = [
    "Malta_1964", "Austria_1945", "Germany_1949", "Slovakia_1992",
    "Ireland_1937", "Slovenia_1991", "Estonia_1992", "Finland_1999",
    "Greece_1975", "Sweden_1974", "Poland_1997", "Luxembourg_1868",
    "Lithuania_1992", "Portugal_1976", "Spain_1978", "Cyprus_1960",
    "Denmark_1953", "Romania_1991", "Latvia_1922", "Bulgaria_1991",
    "Croatia_1991", "France_1958", "Italy_1947", "Belgium_2014",
    "Netherlands_2008", "Czech_Republic_1993",
]
# High-scoring non-EU democracies (consult where EU sources are silent)
NON_EU_SELECT = [
    "Switzerland_1999", "Iceland_1944", "Norway_1814",
    "Japan_1946", "South_Korea_1987", "Australia_1901",
    "Canada_1982", "New_Zealand_1986",
]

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
