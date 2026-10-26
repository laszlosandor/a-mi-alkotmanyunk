# Research Update Plan — Peer Revisions, CCP/Concept Integration Tooling, Constitute Data Stories, and Empirical Social Science

**Created:** 2026-10-22  
**Status:** Completed 2026-10-26 (Phases 1–4 executed; outputs in `research/reviews/peer-revisions-2024-2026.md`, `research/reviews/corpus-alignment-2026.md`, `research/reviews/nber-empirical-synthesis-2026.md`, `scripts/constitute_client.py`, `scripts/compare_constitution_corpus.py`, `research/topics/*.md`, and paired refinements to Articles 14, 52, 66, 79, and 80)  
**Methodological anchor:** `research/PLAN.md` (§§1–5) and `research/reviews/evidence-errata-2026-09-14.md`

---

## 1. Guiding Principle: Conservative Anchor + Two-Gate Filter

Our drafting strategy relies first and foremost on **tried-and-tested provisions in weighted European peer constitutions** (`research/country-weights.md`) and **historical durability** (`data/chronology/`), rather than academic fads, transient policy debates, or activist/NGO wish-lists.

Every new input from recent constitutional amendments, comparative data stories, or empirical social science must pass a **Two-Gate Filter** before it can motivate any change to the constitutional text:

1. **Gate 1 — Peer Constitutional Anchor (`PLAN.md` §2–3):** Is the mechanism present (or newly adopted across multiple peers) in our top-weighted EU/EEA reference constitutions, or does it directly repair a documented structural vulnerability in Hungary's 1989/2011 constitutional baseline (`research/topics/hungarian-baseline.md`)?
2. **Gate 2 — Credibility-Revolution & Meta-Science Calibration (`PLAN.md` §5):** Where a social-science claim is invoked to justify an institutional choice, does it rest on credible causal identification (natural experiments, regression discontinuity, difference-in-differences, instrumental variables, random assignment) and survive the **April 2026 *Nature* meta-science calibration** (discounting single-study specification fragility in favour of cross-method consensus and transparent design-based estimates)?

Outputs of this plan feed into three places, in order of conservatism:
- **Level 1 (Default):** Topic research dossiers (`research/topics/*.md`) and methodology documentation (`/modszertan/`, `/en/methodology/`).
- **Level 2 (Public Debate):** Structured options in `VITAKERDESEK.md` for public and expert discussion.
- **Level 3 (Text Revision):** Paired edits to `articles/` and `translation/` only where both gates are met and editorial approval is given.

---

## 2. Track 1 — Peer Constitutional Revisions (2024–2026 CCP & National Updates)

### 2.1 Priority Peer Revisions to Audit

| Country | Weight Rank (`country-weights.md`) | Recent Revision(s) | Constitutional Articles / Topics Affected in Our Draft | Key Analytical Questions |
|---------|:---:|---|---|---|
| **France** | #23 (EU) | **March 8, 2024 revision** to Art. 34 (`liberté garantie` of women to have recourse to voluntary interruption of pregnancy) | Arts. 9, 11, 26 (`fundamental-rights.md`, `social-and-economic-rights.md`) | France placed the guarantee in **Art. 34** (the domain of *la loi* / statutory reservation) rather than the 1789 Declaration. How does this statutory-domain framing compare with EU peer practice and our `PLAN.md` §3b consensus/durability rules? |
| **Belgium** | #26 (EU) | **2024–2025 revisions** (including Art. 120 / parliamentary and ministerial immunity/accountability updates, judicial/constitutional provisions, and Title II rights updates) | Arts. 39, 51, 56, 60–65 (`parliament-and-legislation.md`, `government-pm-t2.md`, `the-judiciary-and-constitutional-court.md`) | Did Belgium's recent revisions tighten procedural rules on parliamentary/ministerial immunity or judicial governance in ways that reinforce or refine our Articles 39 and 56? |
| **Finland** | #6 (EU) | Recent constitutional practice and amendments (Section 10 confidential communications intelligence carve-out; Section 23 emergency exceptions and border-security constitutional acts) | Arts. 11, 24, 35, 88–91 (`fundamental-rights.md`, `emergency-powers-and-defence.md`) | What lessons do Finland's recent Section 10 (surveillance/correspondence) and Section 23 / border-emergency debates hold for our Article 11(2) and Part XIV emergency safeguards? |
| **Germany** | #4 (EU) | **December 2024 Basic Law (`GG`) amendment** entrenching Federal Constitutional Court structure, 12-year non-renewable term, holdover, and anti-deadlock rules in Arts. 93–94 `GG` | Arts. 66–70 (`the-judiciary-and-constitutional-court.md`) | Already cited in our Articles 66 and 68 frontmatter; verify complete alignment between the enacted Dec 2024 `GG` text and `research/topics/the-judiciary-and-constitutional-court.md`. |
| **Greece** | #11 (EU) | Implementation and post-2019/recent constitutional updates (investiture/dissolution mechanics, prosecutorial/judicial selection, popular legislative initiative, ministerial responsibility) | Arts. 42, 54, 63–64, 78 (`government-pm-t2.md`, `the-judiciary-and-constitutional-court.md`, `electoral-system-and-direct-democracy.md`) | Verify whether recent Greek constitutional practice on the three-attempt formation window (Art. 37 GR, primary source for our Art. 54) or popular initiative (Art. 73(6) GR) reveals any operational edge cases. |
| **Latvia** | #19 (EU) | Recent *Satversme* amendments and Satversmes tiesa jurisprudence (local self-government reform, judicial council, national defence, state language/education) | Arts. 5, 25, 63, 71–74, 87 (`local-government.md`, `the-judiciary-and-constitutional-court.md`, `emergency-powers-and-defence.md`) | Check Latvia's recent municipal and defence provisions against our Parts X and XIV. |
| **Lithuania** | #16 (EU) | Recent constitutional amendments (individual constitutional complaint implementation since 2019, judicial appointments, impeachment/mandate rules following ECtHR *Paksas* reform) | Arts. 38–39, 52, 62–63, 68–69 (`the-judiciary-and-constitutional-court.md`, `parliament-and-legislation.md`) | Lithuania's adoption and refinement of individual constitutional complaints (`Art. 106–107 LT`) provides a direct peer benchmark for our Article 69. |
| **Slovenia** | #7 (EU) | Recent constitutional revisions and proposals (Art. 70a drinking water / environmental protection; judicial appointment transfer from National Assembly to Judicial Council / President) | Arts. 32, 62–63 (`social-and-economic-rights.md`, `the-judiciary-and-constitutional-court.md`) | Slovenia is our #7 weighted peer; any enacted revision to judicial appointment (`Art. 130 SI`) directly informs our Articles 62–63. |

---

## 3. Track 2 — CCP / Constitute Digital Infrastructure, Linked Data Dumps, and Concept Integration Tooling

Although there is no standalone MCP server for the Constitute Project, the Comparative Constitutions Project (CCP) and the **Concept Integration Lab** provide linked XML data dumps, a structured REST API, and open-source comparative tools that we will integrate directly into our research scripts.

### 3.1 Local Linked Data Dumps (`data/constitute/`, gitignored under CC BY-NC 3.0)

Downloading the four official Constitute linked-data XML dumps locally eliminates redundant network round-trips, solves version-ID mismatches, and provides an authoritative event timeline alongside the CCP CSVs:

| Linked Data File | URL | Local Role in Our Pipeline |
|---|---|---|
| **`metadata.xml`** | `https://constituteproject.org/metadata.xml` | Master registry of all constitutions in the Constitute corpus, including canonical `cons_id` strings, enactment years, latest revision years, and in-force status. Prevents the stale-ID errors (`Germany_1949` vs. `German_Federal_Republic_2014`) that affected Pass 1. |
| **`countries.xml`** | `https://constituteproject.org/countries.xml` | Standardized country identifiers, regional groupings, and links to constitutional documents. |
| **`topics.xml`** | `https://constituteproject.org/topics.xml` | Full hierarchical SKOS/RDF topic taxonomy with exact machine keys (`key`), parent-child relationships, and labels. Prevents invalid topic-key queries (such as Pass 1's failed `Social_Rights` query). |
| **`chronology.xml`** | `https://constituteproject.org/chronology.xml` | Structured timeline of constitutional events (new constitutions, amendments, interim texts, suspensions, reinstatements). Serves as an immediate local cross-check for post-2023 amendment events alongside `data/chronology/ccpcce_v6.csv`. |

### 3.2 Correct & Efficient Use of the Constitute Services API

Past research passes under-utilized the **Constitute Services API** ([API Specification](https://docs.google.com/document/d/1wATS_IAcOpNZKzMrvO8SMmjCgOZfgH97gmPedVxpMfw/pub), base URL `https://www.constituteproject.org/service/`) because they hardcoded guessed `cons_id`s or invented topic keys, falling back to full HTML page scrapes when `sectionstopicsearch` returned `{}`. Future passes will follow a strict four-step protocol implemented in `scripts/constitute_client.py`:

1. **Dynamic `cons_id` Resolution:** Resolve current `cons_id`s from local `metadata.xml` or `GET /service/constitutions?lang=en` (never from hardcoded strings). Check whether a 2024–2026 revision has minted a new version-stamped `cons_id` (e.g., `France_2024`, `Belgium_2025`, `Germany_2024`).
2. **Validated Batch Topic Retrieval (`sectionstopicsearch`):** Resolve exact topic keys from `topics.xml` or `GET /service/topics?lang=en` first, then query `GET /service/sectionstopicsearch?key=<valid_key>&cons_id=<id1>&cons_id=<id2>...` batching all 26 EU peers + select non-EU peers in a single request per topic key.
3. **Hierarchical Section & Full-Text Caching (`html` / `sections`):** When inspecting full articles or newly amended provisions not yet topic-tagged, fetch `GET /service/html?cons_id=<cons_id>` once and cache the response in gitignored `data/constitute_cache/<cons_id>.json`.
4. **Targeted Free-Text Search (`textsearch`):** Use `GET /service/textsearch?q=<term>&cons_id=<cons_id>` for pinpoint lexical searches across peer constitutions when a concept cuts across topic tags.

### 3.3 Concept Integration Lab Tools (`conceptintegration.github.io`) & LLM-Era Modernization

We will incorporate the open-source methodology and tools developed by the **Concept Integration Lab** ([overview](https://conceptintegration.github.io/) and [constitutional analysis methodology](https://conceptintegration.github.io/constitutional_analysis.html)):

1. **Constitution Comparison Tool ([`conceptintegration/constitution_comparison`](https://github.com/conceptintegration/constitution_comparison)):**
   - **Core analytical framework:** Evaluates pairs or corpora of constitutions along two distinct dimensions by integrating under segment-similarity probability density functions (KDE over pairwise segment similarity matrices):
     - **Textual Alignment:** How closely a draft borrows specific phrasing from predecessors (Hungary 1989 / 2011) or specific peer models.
     - **Thematic Alignment:** How comprehensively a draft addresses the same distribution of constitutional topics as reference constitutions (the EU-26 peer pool and the broader CCP corpus), and whether our draft is an outlier on any dimension.
   - **LLM & Modern Embedding Upgrade:** While the original repository's classical NLP / older static embedding techniques have been superseded by frontier LLMs (culminating in Gemini 4 Argon) and modern multilingual dense retrievers, its **comparative design and KDE alignment metrics** remain highly valuable. We will adapt the `constitution_comparison` workflow to:
     - Run segment-to-segment alignment between our 102 English articles (`articles/*.md`) and the EU-26 + full CCP corpus using modern dense embeddings + LLM verification;
     - Quantify empirically: (a) our draft's thematic completeness relative to the EU-26 distribution, (b) distance from the 1989 Constitution vs. the 2011 Fundamental Law, and (c) whether any article in our draft is a thematic or structural outlier.
2. **Sartori Network ([`sartori.network`](https://www.sartori.network/)):**
   - The Sartori Network maps thousands of concepts across social-science and legal ontologies using 1,024-dimensional Multilingual E5 embeddings and cosine-similarity networks.
   - **Use in our workflow:** Cross-walk concepts between the **CCP/Constitute ontology** (`topics.xml` / `codebook_v5.pdf`), **our `SKELETON.md` & `GLOSSARY.md` terms**, and **empirical social-science vocabularies** (used in Track 4 below), ensuring that differences in disciplinary terminology between constitutional lawyers and political economists do not cause us to miss relevant comparative provisions or empirical evidence.

### 3.4 Constitute Project Data Stories ("Parents", "Courts", "Rights")

Alongside the API and comparison tools, we will audit the three Constitute Project Data Stories against our text:
1. ***Parents in Constitutions*:** Cross-check how peer constitutions balance parental rights and duties (`care`, `upbringing`, `education` in our **Article 29(2)**) with the autonomous rights of the child and the `best interests of the child` standard (**Article 30(1)–(2)** and **Article 25**).
2. ***Courts in Constitutions*:** Benchmark our **Part VIII (Articles 60–65)** and **Part IX (Articles 66–70)** against the Data Story's comparative typology of specialized constitutional courts, judicial councils (`National Council of the Judiciary`, Art. 63), appointment mechanisms, and non-renewable terms (Art. 67).
3. ***Rights in Constitutions*:** Validate our **Part II (Articles 7–24)** and **Part III (Articles 25–32)**—including our 2026-10-22 consolidation of limitation rules into the master clause in **Article 24**—against the Data Story's findings on universal vs. generationally expanding rights and general vs. right-specific limitation architecture.

---

## 4. Track 3 — Systematic Reverse-Chronological NBER & Empirical Social Science Pipeline

Empirical insights from political economy, law and economics, public economics, economic history, and the economics of crime do not map 1:1 onto single chapters of a constitution: a paper in `DAE` on historical municipal charters or judicial elections may inform Part VIII or Part X; a paper in `PE` or `POL` on fiscal rules or emergency procurement may inform Parts XII or XIV; a paper in `CRI` or `LE` on pretrial detention, prosecutorial discretion, or indigent defense may inform Part II or Part VIII.

Instead of siloing NBER workstreams into pre-assigned constitutional parts, we will execute a **unified four-step reverse-chronological pipeline** across all target NBER streams.

### 4.1 Step 1 — Reverse-Chronological Harvesting of NBER Meetings, Summer Institutes & Working Papers

Pull programmes and paper abstracts in **reverse chronological order (`2026 → 2020`)** across all six target NBER streams:
- **Development of the American Economy (`DAE`)** — Spring/Fall Program Meetings & Summer Institute sessions
- **Public Economics (`PE`)** — Spring/Fall Program Meetings & Summer Institute sessions
- **Law and Economics (`LE`)** — Spring/Fall Program Meetings & Summer Institute sessions
- **Economics of Crime (`CRI`)** —Working Group Meetings & Summer Institute sessions
- **Political Economy (`POL`)** — Spring/Fall Program Meetings & Summer Institute sessions
- **Economics of Culture and Institutions** — Annual/biannual conference series

**Connectors & Tools to Use:**
1. **Web Search (`search_web` with `domain: "nber.org"`):** Retrieve conference agendas (`nber.org/conferences`) and recent working-paper listings for `DAE`, `PE`, `LE`, `CRI`, `POL`, and *Economics of Culture and Institutions* in reverse chronological order.
2. **OpenAlex CLI (`literature-search-openalex` skill via `uv run scripts/openalex_cli.py`):**
   - Resolve the National Bureau of Economic Research source/institution ID and query works sorted by `publication_date:desc` (`--sort publication_date:desc`), retrieving titles, authors, publication dates, DOIs, and full abstracts (`--select id,doi,title,publication_date,abstract_inverted_index,primary_location,locations`), plus tracking subsequent peer-reviewed publication in top journals (*AER*, *QJE*, *JPE*, *Econometrica*, *REStud*, *AEJ: Economic Policy*, *AEJ: Applied*, *JLE*, *JLEO*, *JPubE*).
   - Use `download-pdf` (and the `literature-search-arxiv` skill where cross-posted) to inspect full texts of papers that pass initial abstract screening.

### 4.2 Step 2 — Credibility & Meta-Science Judgment (`PLAN.md` §5)

Before matching any paper to our constitutional topics, apply a strict methodological screen to the abstract and empirical design:
1. **Causal Identification Quality:** Does the paper isolate the effect of a formal legal, constitutional, or institutional rule using a credible identification strategy (natural experiment, constitutional/statutory reform DiD, regression discontinuity at electoral/population/quorum thresholds, random judge/case assignment, or historical IV with a defensible exclusion restriction)? Purely descriptive cross-country correlations and theorizing without empirical backing are filtered out.
2. **April 2026 *Nature* Meta-Science Calibration (`research/nature/`):** Apply the lessons of the four calibration preprints (Brodeur et al., Miske et al., Szászi et al., Tyner et al.): discount single-study marginal $t$-statistics near 1.96, high researcher degrees of freedom, and context-fragile specifications; prioritize design-based identification, pre-registered or multi-method robustness, and findings that replicate across institutional settings.

### 4.3 Step 3 — Open Relevance Matching Against All 16 Research Topic Dossiers

For every paper that passes Step 2, ask: **Does this empirical finding provide actionable evidence for any of the 16 general topics of our constitutional research?**
Map each surviving insight to one or more of the 16 topic dossiers in `research/topics/` (regardless of which NBER group produced the paper):
1. `preamble-and-state-identity.md`
2. `fundamental-rights.md`
3. `social-and-economic-rights.md`
4. `citizenship-and-minorities.md`
5. `electoral-system-and-direct-democracy.md`
6. `parliament-and-legislation.md`
7. `head-of-state.md`
8. `government-pm-t2.md` (`art11-government-pm.md`)
9. `the-judiciary-and-constitutional-court.md`
10. `ombudsman-and-oversight-bodies.md`
11. `public-finances-and-fiscal-rules.md`
12. `local-government.md`
13. `emergency-powers-and-defence.md`
14. `eu-and-international-law.md`
15. `amendment-and-entrenchment.md`
16. `transitional-provisions.md`

### 4.4 Step 4 — Channeling Relevant Insights into the Body of Our Research

1. **Research Dossier Integration (`research/topics/*.md` & `research/reviews/nber-empirical-synthesis-2026.md`):**
   - Channel every validated insight directly into the relevant `research/topics/*.md` file(s) under an explicit empirical-evidence subsection, recording: **(a) Paper & NBER Stream/Meeting**, **(b) Institutional Rule Studied**, **(c) Identification Design & Sample**, **(d) Empirical Finding & Calibration Confidence**, and **(e) Implication for Our Constitutional Draft** (whether it confirms our current design choice, sharpens a trade-off in `VITAKERDESEK.md`, or flags a vulnerability).
2. **Methodology Page & Public Debate Escalation:**
   - Update `/modszertan/` and `/en/methodology/` if the synthesis strengthens the empirical explanation of key institutional choices.
   - Escalate to `VITAKERDESEK.md` or a proposed article edit **only** if a high-confidence finding also satisfies Gate 1 (Peer Constitutional Anchor).

---

## 5. Note on Public Introduction Context (Qubit+ Constitutional Series)

- The recent Qubit+ article by Kiss Balázs (ELTE ÁJK), *"Az alkotmány nem kerülheti meg a nemzetiségek parlamenti képviseletének kérdését"* (Oct 13/14, 2026; saved for reference in `private/`), is **context for the public Qubit introduction** (`private/qubit-*.md`)—to link to or briefly respond to as an example of live Hungarian constitutional debate—and **does not alter the constitutional proposal or `VITAKERDESEK.md`**.
- If referenced in the Qubit introduction, our response is straightforward and grounded in the existing text: our draft takes a clean civic-egalitarian baseline (**Preamble**, **Article 5(2)** language protection, **Article 85(1)** Specialized Commissioner for nationality rights, and unqualified **equal and secret suffrage** in **Articles 38(1) and 75(1)**), which avoids the voter-roll segregation and ballot-secrecy violations condemned by the ECtHR in *Bakirdzi and E.C. v. Hungary* (2022) while leaving *Bakirdzi*-compatible statutory mechanisms (such as threshold exemptions or parliamentary consultative rights) to cardinal law.

---

## 6. Phased Execution Sequence

1. **Phase 1 — Constitute Linked Data Dumps & API Client (`Track 2.1–2.2`):**
   - Download `metadata.xml`, `countries.xml`, `topics.xml`, and `chronology.xml` into gitignored `data/constitute/` and build `scripts/constitute_client.py` implementing dynamic `cons_id` and `topics.xml` key resolution.
2. **Phase 2 — Peer Constitutional Revisions & Constitute Data Stories (`Track 1 & Track 2.4`):**
   - Audit the 2024–2026 revisions in France, Belgium, Finland, Germany, Greece, Latvia, Lithuania, and Slovenia, plus the three Constitute Data Stories (*Parents*, *Courts*, *Rights*), producing `research/reviews/peer-revisions-2024-2026.md`.
3. **Phase 3 — Concept Integration & Corpus Alignment (`Track 2.3`):**
   - Adapt [`conceptintegration/constitution_comparison`](https://github.com/conceptintegration/constitution_comparison) (upgraded with modern dense embeddings / LLM alignment) and [`sartori.network`](https://www.sartori.network/) concept cross-walking to benchmark our 102-unit draft against Hungary 1989/2011, the EU-26 peer pool, and the full CCP corpus.
4. **Phase 4 — Reverse-Chronological NBER Empirical Harvest (`Track 3`):**
   - Run the reverse-chronological conference/working-paper harvest across `DAE`, `PE`, `LE`, `CRI`, `POL`, and *Economics of Culture and Institutions* using `search_web` and `literature-search-openalex`, screen through the `PLAN.md` §5 + April 2026 *Nature* filter, and channel surviving insights into `research/topics/*.md` and `research/reviews/nber-empirical-synthesis-2026.md`.
