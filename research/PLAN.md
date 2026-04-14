# Research Plan: Új Magyar Alkotmány

*Last updated: 2026-04-14*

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

Each potential source constitution receives a **composite relevance score** combining four factors. The score governs how much weight its provisions receive during drafting.

### Factors and weights

| Factor | Weight | Source | Notes |
|---|---|---|---|
| Democracy Index 2024 | 30% | EIU | Proxy for constitutional health |
| Constitutional longevity | 24% | Constitute API / CCP Chronology | Log-scaled years the constitution has been continuously in force |
| Social Connectedness Index with Hungary | 23% | Facebook SCI (country-pair) | Proxy for how Hungarians will recognise/accept norms |
| Cultural distance from Hungary | 23% | PSW 2024 cultural distance | Standardised score, inverted (closer = higher) |

**PPP per-capita growth** (50-year horizon) is a fifth criterion from CLAUDE.md. It is not included in the composite scores below due to data availability at the time of writing, but should be applied as a tiebreaker between similarly-scored countries. Generally: Ireland, Netherlands, Luxembourg, and the Nordic states have the strongest 50-year records within this set.

### Scores for EU member states

Scores are normalised to [0, 1]. All are EU members (baseline filter already applied).

| Tier | Country | Score | Dem. Index | Const. since | SCI w/ HU | Cult. dist. |
|---|---|---|---|---|---|---|
| **1** | Netherlands | 0.799 | 9.00 | 1814 | 22,960 | −0.15 |
| **1** | Luxembourg | 0.784 | 8.88 | 1868 | 34,219 | −0.09 |
| **1** | Austria | 0.735 | 8.28 | 1920 | 209,675 | −0.47 |
| **1** | Denmark | 0.719 | 9.28 | 1953 | 15,346 | +0.15 |
| **1** | Ireland | 0.712 | 9.19 | 1937 | 24,854 | −0.20 |
| **2** | Sweden | 0.628 | 9.39 | 1974 | 12,497 | −0.20 |
| **2** | Germany | 0.616 | 8.73 | 1949 | 40,910 | −0.67 |
| **2** | Belgium | 0.601 | 7.64 | 1831 | 10,087 | −0.30 |
| **3** | Malta | 0.493 | 7.93 | 1964 | 46,519 | −0.92 |
| **3** | Finland | 0.484 | 9.30 | 1999 | 9,603 | −0.52 |
| **3** | Italy | 0.452 | 7.58 | 1947 | 5,728 | −0.35 |
| **3** | France | 0.434 | 7.99 | 1958 | 3,525 | −0.42 |
| **3** | Cyprus | 0.410 | 7.38 | 1960 | 16,569 | −0.81 |
| **3** | Slovakia | 0.405 | 7.21 | 1992 | 105,823 | −0.92 |
| **3** | Spain | 0.382 | 8.13 | 1978 | 6,645 | −0.84 |
| **3** | Czech Rep. | 0.378 | 8.08 | 1993 | 15,128 | −0.86 |
| **4** | Slovenia | 0.332 | 7.82 | 1991 | 17,198 | −1.12 |
| **4** | Portugal | 0.315 | 8.08 | 1976 | 3,915 | −1.11 |
| **4** | Romania | 0.310 | 5.99 | 1991 | 85,021 | −0.77 |
| **4** | Greece | 0.290 | 8.07 | 1975 | 5,751 | −1.45 |
| **4** | Estonia | 0.275 | 8.13 | 1992 | 7,046 | −1.34 |
| **4** | Croatia | 0.239 | 6.50 | 1991 | 14,934 | −0.90 |
| **4** | Latvia | 0.216 | 7.66 | 1991 | 4,805 | −1.34 |
| **4** | Lithuania | 0.200 | 7.59 | 1992 | 3,660 | −1.27 |
| **4** | Poland | 0.167 | 7.40 | 1997 | 4,384 | −1.33 |
| **4** | Bulgaria | 0.090 | 6.34 | 1991 | 5,862 | −1.49 |

**Practical guidance:**
- **Tier 1** (score ≥ 0.70): Primary drafting references. Always consult first; their wording should be the starting point.
- **Tier 2** (0.55–0.70): Important secondary references. Consult where Tier 1 offers no clear model or where a topic is particularly well-developed in Germany (Grundgesetz) or Sweden.
- **Tier 3** (0.35–0.55): Selective. Consult when: (a) a topic is a known strength of that country, or (b) a Tier 1–2 solution seems culturally ill-fitting for Hungary.
- **Tier 4** (< 0.35): Background only. Notable exception: **Slovakia and Romania** are worth consulting on post-communist transition provisions despite low composite scores, given their structural similarity to Hungary's starting point.

### Non-EU references

Consult selectively and with lower weight:

- **Switzerland** — direct democracy mechanisms (referenda, citizens' initiatives)
- **Norway / Iceland** — strong rights traditions, high Democracy Index
- **Canada** — notwithstanding clause and rights framework
- **South Africa (1996)** — best-in-class rights catalogue; post-authoritarian drafting context mirrors Hungary's situation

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
TIER1 = ["Netherlands_2008", "Luxembourg_1868", "Austria_1945",
         "Denmark_1953", "Ireland_1937"]
TIER2 = ["Sweden_1974", "Germany_1949", "Belgium_2014"]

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

*Sources: Constitute Project (CC BY-NC 3.0); EIU Democracy Index 2024; Facebook Social Connectedness Index; PSW Cultural Distance Dataset 2024.*
