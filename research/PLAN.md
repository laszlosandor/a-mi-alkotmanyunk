# Research Plan: Új Magyar Alkotmány

*Research plan dated 2026-05-28; methodological errata applied 2026-09-15. The dated topic dossiers retain their original wording and numbering. See [evidence errata](reviews/evidence-errata-2026-09-14.md) for the corrected denominators, provenance and limits.*

---

## Table of contents

1. [Data access — local first, API only for exact text](#1-data-access)
2. [Weighting scheme](#2-weighting-scheme)
3. [Modern vs. older sources: which signal is which](#3-modern-vs-older-sources-which-signal-is-which)
4. [Adapting peer constitutions to the Hungarian context](#4-adapting-peer-constitutions-to-the-hungarian-context)
5. [Empirical claims and the Credibility Revolution](#5-empirical-claims-and-the-credibility-revolution)
6. [Hungarian translation: sources and conventions](#6-hungarian-translation-sources-and-conventions)
7. [Abuse-resistance watchlist](#7-abuse-resistance-watchlist)
8. [Topic-by-topic research schedule](#8-topic-by-topic-research-schedule)
9. [Landing site (Cloudflare Pages)](#9-landing-site-cloudflare-pages)
10. [Local-data query patterns](#10-local-data-query-patterns)
11. [Data hygiene before making the repo public](#11-data-hygiene-before-making-the-repo-public)
12. [Second-pass research methodology](#12-second-pass-research-methodology)

---

## 1. Data access

**Use the pinned local CCP files when available.** Characteristics v5 is present; the chronology CSV was not present at the September verification. Do not claim a new chronology reproduction without restoring the restricted file privately. Local-first is the default; the
Constitute Project API is used only for exact-text retrieval when the
verbatim wording of a specific clause is needed and is not already in a
first-pass topic file.

### 1a. Local CCP data (primary)

| File | Rows | Use |
|---|---:|---|
| `data/characteristics/ccpcnc_v5.csv` | 21,735 | Country-year observations through 2023, with 2,030 columns including coding and imputation flags. Use for explicitly dated and defined prevalence pools; it is not a census of 193 current constitutions. |
| `data/characteristics/codebook_v5.pdf` | 158 pp | Variable definitions, organised into Basic Principles, Judiciary, Rights, Federalism, Elections, Special Issue Domains, etc. Use the codebook TOC to find the variables for a given topic. |
| `data/chronology/ccpcce_v6.csv` | 20,639 | Constitutional events since 1789 (new, amendment, suspension, interim, reinstatement). Cols: `cowcode, country, year, systid, evntid, evnttype`. Use to date constitutional events, then compare characteristics and exact provision text for provision durability (PLAN §3b). Events alone do not identify which clause changed. |
| `data/chronology/codebook_v6.pdf` | 9 pp | Chronology variable definitions and version history. |

**Typical local workflow for one topic** (replaces the old API workflow):

1. Open the codebook TOC; locate the variables that cover the topic.
2. With pandas/duckdb, filter `ccpcnc_v5.csv` to the latest in-force row
   per polity (`c_inforce == 1`, latest `year` per `cowcode`) for historical reproduction. For a dated cross-section require the reference year explicitly. State membership, eligibility, coding coverage and value distributions before computing prevalence.
3. Cross-tabulate against the country-weights composite score from §2 —
   report weighted and unweighted rates together. Weights represent this project's editorial priorities, not superior empirical validity.
4. With `ccpcce_v6.csv`, identify constitutional systems where the
   relevant clause type was *changed* (use `var_article` from
   characteristics to localise; use chronology events to time them) —
   find the contentious flip-flops.
5. *Only now* hit the Constitute API for the verbatim text of provisions
   that survive the screen and merit verbatim quotation in `inspired_by`.

Example calls live in §10. The local data takes ~5 seconds to
filter and pivot; the API takes ~50 seconds per call and is rate-limited.

### 1b. Constitute Project API (secondary, exact-text only)

Base URL: `https://www.constituteproject.org/service/` — no auth, JSON,
CC BY-NC 3.0.

| Endpoint | Use |
|---|---|
| `html?cons_id=ID` | Full text of a specific constitution (when you need to read several adjacent articles) |
| `sectionstopicsearch?key=KEY&cons_id=ID` | Verbatim text of a single tagged section. *Use this for exact quotation in `inspired_by` blocks.* |
| `textsearch?q=TERM&cons_id=ID` | Free-text search inside one constitution (when the topic taxonomy doesn't tag what you want) |
| `topics?lang=en`, `constopicsearch?key=KEY` | Largely superseded by the local CCP characteristics CSV — use the local file for the same question and avoid the API call. |

Constitution IDs follow the pattern `Germany_1949`, `Ireland_1937`,
`Finland_1999`. Note from the first-pass research (§1 of
`research/topics/preamble-and-state-identity.md`): the API uses
*version-stamped* IDs that may differ from the index entry (e.g.
`Slovakia_2017` for topic queries even though the index returns
`Slovakia_2002`).

### 1c. Supplementary remote sources

- **V-Dem** and **Polity5** — robustness checks on regime quality.
- **Constitute Project topics taxonomy** — the codebook variables in
  ccpcnc_v5 are a superset of the API's `topics?lang=en` keys, but the
  taxonomies do not align 1:1. When a topic file references a Constitute
  API key (e.g. `preamble`, `auth`, `motive`) keep that key for
  reproducibility; when computing prevalence afresh, use the codebook.
- **Hungarian translation references** — see §6.

---

## 2. Weighting scheme

The source ranking records 174 scored entries, of which 50 are tabulated; the available machine-readable extract covers only the 26 EU peers other than Hungary. This is distinct from both the Constitute collection and the CCP polity universe. Do not imply that every constitution was scored, read in full, or cited.

**Interpretation:** the factors and multipliers are editorial choices about consultation order and perceived relevance to Hungary, not measured constitutional quality or causal success. Cultural or religious similarity cannot establish the suitability of a rights guarantee or institution. Evaluate the actual mechanism, EU compatibility, durability evidence and Hungary-specific adaptation. Citation counts need not be proportional to these scores; record a topic-specific reason where the chosen precedent departs from the consultation ranking.

### 2a. Country-level composite score

Six factors, each normalised across the scored sample, then combined:

| Factor | Weight | Direction | Source |
|---|---|---|---|
| Democracy Index 2024 | 28% | Higher = better | EIU |
| Document recency (`year_enacted`) | 7% | Newer = slightly better (see §3) | Constitute API |
| Social Connectedness Index with Hungary | 20% | Higher = better (log-scaled) | Facebook SCI, country-pair |
| Cultural distance from Hungary | 18% | **Lower = better** | PSW 2024 `cultdist_std` |
| Religious distance from Hungary | 12% | **Lower = better** | PSW 2024 `reldist_weighted`, 2020, standardised |
| GDP per capita PPP 2026 | 15% | Higher = better (log-scaled) | IMF 2026 |

Missing distance values use the sample median. The score is a weighted sum on the [0, 1] scale.

**EU membership multiplier** applied after summation:

| Status | Multiplier | Rationale |
|---|---|---|
| EU member | × 1.00 | Full weight; EU law supremacy, Charter alignment, free-movement compatibility are hard constraints |
| Non-EU democratic | × 0.65 | Valid models where EU law is silent (direct democracy, ombudsman, pacifism, post-authoritarian rights) |
| EU accession candidate | × 0.55 | Useful for post-communist transition comparisons; texts often still in flux |

The multiplier is intentional: on any topic where EU membership dictates the frame (fundamental rights, state aid, judicial cooperation), EU member texts should anchor the draft. On topics where EU law is silent or thin (direct democracy, public media, ombudsman design), a high-quality non-EU source can still carry the day — the multiplier reduces but does not silence it.

### 2b. Why religious distance matters separately from cultural distance

Cultural distance (PSW 2024) is built from World Values Survey questions and captures generalised value differences. Religious distance measures the composition of religious adherents — which matters independently for constitutional drafting because church–state clauses, oath formulas, holiday regimes, chaplaincy, religious education, and freedom-of-conscience provisions all hinge on the concrete religious landscape. A culturally similar but religiously distant country (e.g. a Nordic Lutheran state) will have different church–state architecture from a culturally similar and religiously close country (Catholic Poland, Malta). Both matter; weighting them separately prevents one from swamping the other.

### 2c. Full ranking (top 50 of 174 scored)

The 26 EU peers other than Hungary occupy the top 26 positions in the recorded table, as intended by the editorial weighting. Hungary is the separate baseline; “EU-26” does not mean the EU has only 26 members. Scores below are after the multiplier.

*Cul. and Rel. are standardised distances from Hungary; more negative = closer.*

| Rank | Country | Score | Dem. | Year | SCI w/HU | Cul. | Rel. | GDP PPP | Status |
|---:|---|---:|---:|---:|---:|---:|---:|---:|---|
| 1 | Ireland | 0.751 | 9.19 | 1937 | 24,854 | −0.20 | −1.02 | 159,129 | EU |
| 2 | Malta | 0.726 | 7.93 | 1964 | 46,519 | −0.92 | −1.21 | 82,421 | EU |
| 3 | Austria | 0.721 | 8.28 | 1920 | 209,675 | −0.47 | −0.34 | 78,334 | EU |
| 4 | Germany | 0.711 | 8.73 | 1949 | 40,910 | −0.67 | −0.11 | 76,747 | EU |
| 5 | Luxembourg | 0.701 | 8.88 | 1868 | 34,219 | −0.09 | −0.59 | 156,719 | EU |
| 6 | Finland | 0.697 | 9.30 | 1999 | 9,603 | −0.52 | −0.23 | 68,861 | EU |
| 7 | Slovenia | 0.678 | 7.82 | 1991 | 17,198 | −1.12 | −0.81 | 60,664 | EU |
| 8 | Slovakia | 0.671 | 7.21 | 1992 | 105,823 | −0.92 | −0.81 | 49,466 | EU |
| 9 | Sweden | 0.668 | 9.39 | 1974 | 12,497 | −0.20 | +0.26 | 77,094 | EU |
| 10 | Denmark | 0.661 | 9.28 | 1953 | 15,346 | +0.15 | −0.36 | 89,667 | EU |
| 11 | Greece | 0.651 | 8.07 | 1975 | 5,751 | −1.45 | −0.28 | 47,175 | EU |
| 12 | Spain | 0.643 | 8.13 | 1978 | 6,645 | −0.84 | −0.95 | 59,187 | EU |
| 13 | Portugal | 0.642 | 8.08 | 1976 | 3,915 | −1.11 | −1.07 | 52,841 | EU |
| 14 | Poland | 0.635 | 7.40 | 1997 | 4,384 | −1.33 | −1.23 | 59,792 | EU |
| 15 | Netherlands | 0.629 | 9.00 | 1814 | 22,960 | −0.15 | +0.28 | 87,773 | EU |
| 16 | Lithuania | 0.627 | 7.59 | 1992 | 3,660 | −1.27 | −0.93 | 61,052 | EU |
| 17 | Estonia | 0.618 | 8.13 | 1992 | 7,046 | −1.34 | +1.03 | 51,653 | EU |
| 18 | Czech Rep. | 0.616 | 8.08 | 1993 | 15,128 | −0.86 | +0.88 | 63,550 | EU |
| 19 | Latvia | 0.597 | 7.66 | 1922 | 4,805 | −1.34 | −0.36 | 45,840 | EU |
| 20 | Cyprus | 0.591 | 7.38 | 1960 | 16,569 | −0.81 | +0.04 | 67,796 | EU |
| 21 | Croatia | 0.569 | 6.50 | 1991 | 14,934 | −0.90 | −1.14 | 54,359 | EU |
| 22 | Romania | 0.559 | 5.99 | 1991 | 85,021 | −0.77 | −0.54 | 50,783 | EU |
| 23 | France | 0.555 | 7.99 | 1958 | 3,525 | −0.42 | −0.24 | 68,567 | EU |
| 24 | Italy | 0.547 | 7.58 | 1947 | 5,728 | −0.35 | −0.65 | 65,761 | EU |
| 25 | Bulgaria | 0.537 | 6.34 | 1991 | 5,862 | −1.49 | −0.20 | 45,642 | EU |
| 26 | Belgium | 0.536 | 7.64 | 1831 | 10,087 | −0.30 | −0.22 | 78,334 | EU |
| 27 | Switzerland | 0.490 | 9.03 | 1999 | 66,514 | −0.29 | −0.43 | 105,680 | non-EU |
| 28 | Iceland | 0.486 | 9.45 | 1944 | 24,976 | −0.50 | −0.64 | 82,730 | non-EU |
| 29 | Norway | 0.468 | 9.81 | 1814 | 10,289 | −0.41 | −0.50 | 115,548 | non-EU |
| 30 | New Zealand | 0.369 | 9.61 | 1852 | 3,478 | +0.06 | +0.49 | 58,308 | non-EU |
| 31 | Canada | 0.366 | 8.84 | 1867 | 4,417 | −0.10 | +0.07 | 70,006 | non-EU |
| 32 | Australia | 0.363 | 8.89 | 1901 | 3,555 | −0.05 | +0.29 | 74,755 | non-EU |
| 33 | UK | 0.357 | 8.28 | 1689 | 17,964 | −0.28 | +0.05 | 67,585 | non-EU |
| 34 | South Korea | 0.344 | 8.09 | 1948 | 2,132 | −0.90 | +1.43 | 68,624 | non-EU |
| 35 | Costa Rica | 0.330 | 8.07 | 1949 | 955 | −0.57 | −1.12 | 28,000 | non-EU |
| 36 | Taiwan | 0.324 | 8.92 | 1947 | 785 | −0.77 | +2.33 | 55,000 | non-EU |
| 37 | Japan | 0.322 | 8.10 | 1946 | 1,846 | −1.04 | +2.41 | 59,207 | non-EU |
| 38 | Serbia | 0.305 | 6.57 | 2006 | 64,986 | −0.64 | −0.33 | 34,863 | cand. |
| 39 | Chile | 0.302 | 8.13 | 1980 | 609 | −0.22 | −0.77 | 30,000 | non-EU |
| 40 | Mauritius | 0.300 | 8.14 | 1968 | 1,851 | −0.57 | +1.05 | 25,000 | non-EU |
| 41 | Israel | 0.300 | 7.52 | 1958 | 6,583 | +0.04 | +0.84 | 59,095 | non-EU |
| 42 | Argentina | 0.299 | 7.82 | 1853 | 614 | −0.77 | −0.97 | 25,000 | non-EU |
| 43 | Uruguay | 0.291 | 8.17 | 1966 | 745 | −0.22 | −0.07 | 30,000 | non-EU |
| 44 | USA | 0.282 | 7.85 | 1789 | 1,898 | +0.34 | −0.11 | 94,430 | non-EU |
| 45 | Montenegro | 0.255 | 6.04 | 2007 | 11,726 | −0.73 | −0.16 | 36,333 | cand. |
| 46 | Ukraine | 0.251 | 5.69 | 1996 | 28,857 | −0.87 | −0.21 | 22,443 | cand. |
| 47 | Brazil | 0.235 | 6.86 | 1988 | 785 | −0.10 | −0.90 | 20,000 | non-EU |
| 48 | N. Macedonia | 0.229 | 5.97 | 1991 | 7,909 | −0.62 | +0.10 | 31,746 | cand. |
| 49 | South Africa | 0.189 | 7.14 | 1996 | 785 | +0.59 | −0.12 | 18,000 | non-EU |
| 50 | India | 0.139 | 7.18 | 1949 | 785 | +0.14 | +2.18 | 10,000 | non-EU |

**Notable movements after adding religious distance:**
- **Poland** (14), **Portugal** (13), **Spain** (12) rise because Catholic heritage is close to Hungary's.
- **Japan** drops from ~30 to 37 — culturally close on some WVS dimensions but religiously very distant.
- **Ireland** takes first place: near-top democracy, very high GDP, Catholic heritage, moderate cultural distance.
- **Estonia** and **Czech Republic** are held back by religious distance (highly secular / non-Christian majority).

**Practical guidance for drafting:**
- **Ranks 1–26 (all EU)**: Always consult. Use the scores to order consultation, then justify each borrowed mechanism on its own merits.
- **Ranks 27–44 (strong non-EU democracies)**: Consult when an EU source is absent, weak, or when the topic is a known strength of that country (Switzerland on direct democracy, Norway on ombudsman, Japan on civilian control of the military, South Africa on rights catalogue structure, Taiwan on digital-age rights).
- **Below rank 44**: Background only. Useful chiefly for convergence checks — a clause that appears in *both* top-ranked and very low-ranked constitutions is a strong cross-cultural signal.

---

## 3. Modern vs. older sources: which signal is which

The plan previously sent mixed messages on whether newer or older is better. The resolution is that two *different* signals have been conflated. Keep them apart:

**(a) Document recency (country-level, weak signal, +7% in the composite).**
Recent constitutions address contemporary concerns with contemporary vocabulary: data protection, digital rights, environmental sustainability, judicial independence safeguards against populism, media pluralism. A 1999 Swiss Constitution is written *for* our century; an 1814 Norwegian Constitution is not. This is why the recency term is positive. But it is a *weak* signal:
- Old documents (Netherlands 1814, Belgium 1831, Luxembourg 1868, Norway 1814) have been continuously amended. Their *content* is modern even when the `year_enacted` is old. Do not mistake the date on the cover for the text inside.
- Very new documents in fragile democracies are already penalised by the Democracy Index and by the provision-level check below.

**(b) Provision durability (article-level, strong signal, used during drafting).**
At the article level, the question is not "how old is the constitution?" but "how has this *specific provision type* fared across revisions?" Use CCP Chronology v6 to classify each provision you consider into four buckets:

| Category | Interpretation | Drafting weight |
|---|---|---|
| **Durable under revision** — clause preserved across multiple amendments or constitutional rewrites in multiple democracies | Strong positive: it solved a real problem and nobody wanted to undo it | Prefer |
| **Widely spreading, recent** — added in multiple recent constitutions, not yet tested by time | Valuable for contemporary concerns but risk-adjusted; verify workability in comparative commentary | Use with explicit reasoning |
| **Adopted and repealed** — introduced in several constitutions, later dropped | Red flag; investigate why before borrowing | Avoid unless the repeal was for idiosyncratic reasons |
| **Inherited without amendment in frozen texts** — unchanged in a constitution that is hard to amend overall | Ambiguous — may mean "stood the test of time" or "was locked in by amendment rigidity" | Corroborate with occurrence in easy-to-amend constitutions |

The frozen-text category matters: the US Bill of Rights is not stronger evidence than the post-1945 Nordic rights catalogues just because it is older — the US constitution is nearly impossible to amend, so its provisions have not been *stress-tested* by revision, only by interpretation. Conversely, Germany's Basic Law has been amended more than sixty times since 1949, and the *Ewigkeitsklausel* in art. 79.3 has held firm throughout. That is strong evidence.

**Operational rule:** When a Phase 1–7 article draws on a provision, the `inspired_by` block should record not only the source constitution but also one sentence on which of the four buckets above the provision falls into.

---

## 4. Adapting peer constitutions to the Hungarian context

**No provision is ever copied verbatim.** Every borrowing must be localised in three dimensions: language (Hungarian legal register), legal environment (compatibility with existing ordinary law and EU law), and substance (factual accuracy for the Hungarian case).

### 4a. The preamble: origin, identity, belonging

Most constitutions in the top-26 pool say something in their preamble about who "the people" are. A carbon copy would be catastrophic here. Hungary carries two layers of risk that other drafters do not face:

1. **Ethnic / genealogical claims.** Popular narratives about Hungarian origin (Hunnic, Scythian, Sumerian, Turanic) are contradicted by the archaeological record, by historical linguistics, and most sharply by recent archaeogenetic work on the Conquest-era population. A preamble that makes such claims would be vulnerable to empirical rebuttal and, more importantly, would exclude a significant share of current residents whose ancestors arrived later or have different origins. Do not echo preambles (e.g. some post-2010 drafts) that reach for primordialist framings.
2. **The population that actually lives in Hungary today.** The honest referent of "the Hungarian people" is the community of people currently residing in Hungary — citizens, residents, those who have made their lives here — plus, in a separate and narrower clause, the Hungarian diaspora where relevant. Frame belonging by *civic* and *linguistic-cultural* participation in the present community, not by bloodline.

**Drafting rule for the preamble:** Any factual claim about the nation must be verifiable in at least one of (a) mainstream peer-reviewed historiography, (b) contemporary demographic data from KSH or Eurostat, (c) peer-reviewed archaeogenetic literature. Contested or folkloric claims belong in ordinary speech, not in a constitution. See also §5 on empirical claims generally.

**Leading archaeogenetic authors to track.** The Conquest-era and broader Carpathian-Basin paleogenomics literature is small and highly interconnected. For synthesis work, the most productive entry points are:

- **Hungary:** Anna Szécsényi-Nagy (Research Centre for the Humanities, Institute of Archaeogenomics, Budapest) and Attila Türk (Pázmány Péter Catholic University; Institute of Archaeology, HUN-REN RCH). Both anchor multiple teams working on Conquest-era, Avar-era, and Bronze Age samples from the Carpathian Basin.
- **International:** David Reich (Harvard Medical School) and Johannes Krause (Max Planck Institute for Evolutionary Anthropology, Leipzig / Jena). Their labs have produced most of the high-coverage ancient DNA datasets that Hungarian samples have been folded into.

Relevant work is published by multiple teams in their orbit — co-author lists vary, and the named principals are not always on every paper. When synthesising findings, follow the citation graph outward from these four names rather than relying on any single paper; look for convergence across independent labs before treating a claim as settled.

### 4b. Other topics where Hungarian adaptation is non-trivial

| Topic | Why carbon copy fails | Adaptation direction |
|---|---|---|
| Church–state relations | Hungary's 2011 church law created tiered recognition; any reform must respect existing religious communities while ensuring non-discrimination | Look at Austrian, Portuguese, Irish models; recent ECtHR jurisprudence on Hungary's own law |
| Citizenship & diaspora | Hungary extended citizenship to ethnic Hungarians abroad in 2010; any redraft must account for this without enshrining an ethnic criterion | Study Irish "people of Ireland" framing (art. 2), Italian model for extra-territorial citizens |
| Territorial administration | Hungary has counties (`megye`) and the capital — a very specific structure | Germany/Austria federalism is unusable; look at Poland (województwo), Italy (regioni) for unitary-but-decentralised models |
| Language | Hungarian is a non-Indo-European isolate in the EU; minority-language provisions must work for very small communities | Estonia, Finland, Slovenia on minority languages |
| Cardinal/organic laws | Hungarian constitutional practice has abused cardinal-law entrenchment | Germany's *einfaches Gesetz* / *Verfassungsgesetz* distinction; explicit list of what may and may not be cardinal |

### 4c. Drafting workflow for each article

1. Pull comparative text from the top-ranked sources (§2, §10).
2. Identify the *mechanism* each source uses — not just the wording.
3. Rewrite in English in plain modern constitutional prose, adjusting the mechanism for Hungarian legal, demographic, and cultural facts.
4. Record in the `inspired_by` block: (i) source, (ii) what was borrowed, (iii) what was adapted and why, (iv) provision-durability bucket from §3b.
   *(Implemented in the article files as the `primary_sources` frontmatter
   (i–ii, with `why` carrying iii in brief) plus a per-article `durability:`
   field (iv, added 2026-06-10); the full borrowed/adapted narrative lives in
   the per-article DECISIONS entries rather than in the article files.)*
5. Translate to Hungarian per §6.

---

## 5. Empirical claims and the Credibility Revolution

Constitutional preambles and directive-principle clauses are tempting places to assert big truths about society, the economy, the family, or human nature. Before committing such a claim to a constitutional text, verify that it is both *falsifiable* and *supported by credible modern empirics*.

### 5a. Quality hierarchy for empirical claims

Weight sources by methodological credibility, with a strong preference for post-Credibility-Revolution work (roughly post-1995, accelerating after ~2005 in macro):

1. **Top-5 economics journals** — American Economic Review, Quarterly Journal of Economics, Econometrica, Journal of Political Economy, Review of Economic Studies. Peer-reviewed, high scrutiny. The primary source.
2. **NBER and CEPR working papers.** Many of the Top-5 papers first circulate here; earlier versions can carry supplementary material that the journal version sheds. Drafting this plan assumes broad sub-field coverage, not just economic history.
3. **Top field journals** with strong credibility-revolution culture: *AEJ: Applied*, *AEJ: Economic Policy*, *AEJ: Macro*, *Review of Economics and Statistics*, *Journal of Human Resources*, *Journal of Labor Economics*, *Journal of Development Economics*, *Journal of Public Economics*, *Journal of Law, Economics & Organization*, *American Journal of Political Science*.
4. **Major cross-country datasets backed by peer-reviewed methodology**: V-Dem, Polity5, World Values Survey, Eurostat, KSH, IMF WEO.
5. **Peer-reviewed work in adjacent disciplines** (sociology, political science, demography) — still usable, applied with the same scepticism about identification.

**Discount heavily:**
- Single observational studies without plausible identification
- Work published only in advocacy reports or think-tank pamphlets
- Findings that have failed replication in large-scale exercises (Many Labs, Open Science Collaboration)
- Anything with obvious p-hacking warning signs (tiny samples, many subgroups tested, no pre-registration, forking paths)
- Studies whose external validity to twenty-first-century Hungary is a stretch — a clean RCT in rural Kenya or a natural experiment in 19th-century Prussia can be methodologically impeccable but still say little about constitutional design in a modern upper-middle-income EU member state

### 5b. Relevant NBER programs, working groups, and Summer Institute sessions

A constitution is a general-purpose document; many sub-fields are relevant beyond the economic history you might first think of. The NBER's own taxonomy is a helpful scaffold. **Note on acronyms**: DAE = *Development of the American Economy*, the economic history program; this is often the session named when people casually say "DAE at the NBER Summer Institute." But DAE is *not* the only relevant stream here, and several other NBER programs and working groups carry more weight for most constitutional articles.

| NBER stream | Type | Constitutional articles it speaks to |
|---|---|---|
| **Law and Economics** | Program | Judicial independence, property rights, contract enforcement, constitutional-court design, rule-of-law mechanisms |
| **Political Economy** | Program | Electoral systems, legislative design, separation of powers, accountability, media and political capture, voting rights |
| **Public Economics** | Program | Fiscal rules, budget institutions, taxation clauses, social rights, intergovernmental finance |
| **Development of the American Economy (DAE)** | Program | Economic history — the long-run evidence on which institutional designs have predicted growth, stability, or dysfunction |
| **Gender in the Economy** | Working group | Equality clauses, family law, labour-market non-discrimination |
| **Race and Stratification in the Economy** | Working group | Minority rights, anti-discrimination, equality of opportunity |
| **Economics of Crime** | Working group | Procedural rights, policing, due process, sentencing constraints, deterrence evidence for criminal-law clauses |

These are the focus streams for high-level constitutional setup. Other NBER programs (Labor Studies, Economics of Education, Children and Families, Health Economics, Environment and Energy Economics) are highly relevant for *policy* implementation under the constitution, but are lower priority for drafting the high-level text — defer until a later session if they become load-bearing for a specific article.

Most genuinely relevant papers circulate through **more than one** of the focus streams — an Acemoglu–Robinson paper on constitutional rules might appear in Political Economy, Development, *and* DAE. Do not fixate on a single program label.

### 5c. How to judge whether a paper should inform a constitutional clause

Even a Top-5 publication can be unfit for this purpose. Before citing a finding in an `inspired_by` block or a `research/` note, confirm:

1. **Falsifiable claim.** The paper states what would prove it wrong. Framework papers and pure theory do not qualify for empirical support of a constitutional clause.
2. **Credible research design.** RCT, natural experiment, regression discontinuity, difference-in-differences with clean parallel trends, instrumental variables with a defensible exclusion restriction. "Controls for X, Y, Z" in a pure cross-section is not enough.
3. **Low visible risk of p-hacking or publication bias.** Pre-registration, adequate sample size, one or two key specifications (not fifty), robustness checks that actually stress the identification. Multiple-hypothesis corrections where appropriate.
4. **External validity to twenty-first-century Hungary.** An EU member state, post-transition, upper-middle-income, Central European, rule-of-law member of NATO. Evidence from very different settings can still be informative, but the burden of justification rises.
5. **Authorial and institutional track record.** Well-cited authors at strong departments, ideally with replicated prior work and a history of openly sharing code and data. Promising younger authors count — this is not a credentialism filter, only a prior.

These are appraisal questions, not an additive score or independent probability tests. A serious identification or external-validity defect cannot be cancelled by prestige or a high count of other desirable features. State the uncertainty relevant to the particular claim.

### 5d. Finding Hungary-specific supplementary data

When a relevant paper exists, Hungary-level data bundled with it is **more often found on the authors' personal or project websites than on public statistical portals**. The publication pipeline for top empirical work typically produces:

- A paper PDF on the author's website, NBER, and the journal
- A replication package with the cleaned microdata the authors used, often including Hungary rows if it is a cross-country study
- Online appendices with country-by-country breakdowns
- Sometimes a dedicated project site with interactive tables or downloadable extracts

KSH and Eurostat remain the canonical sources for official Hungarian statistics, but they typically host *aggregate* series, not the paper-specific cleaned extracts that let you replicate or build on a published finding. When a paper's methodology matters for an `inspired_by` claim, look at the authors' websites *first*.

### 5e. Meta-science calibration: what April 2026 Nature tells us to discount

The Nature "Reliable research in the social and behavioural sciences" collection (issue of 1 April 2026) reports four large-scale meta-science projects that should directly shape how much we trust any single finding we cite. Their headline numbers are the calibration layer this plan needs — even a Top-5 publication is not automatically fit for constitutional support. Preprints of all four are kept locally in `research/nature/` (gitignored; not for public hosting). Links to the project repositories appear at the end of this subsection.

**1. Brodeur et al. — Reproducibility and robustness of economics and political science.** The Institute for Replication re-ran and re-specified 110 articles (79 economics, 31 political science) from 12 leading journals, 2022–2023, all of which operate mandatory data/code sharing and mostly have dedicated data editors.
- **Computational reproducibility: ~85%** — when given the original data and code, independent researchers can reproduce the published results 85% of the time. The remaining 15% fail on path issues, partial data, or inconsistent output.
- **Robustness: ~72%** — of statistically significant estimates, 72% remain significant and in the same direction under reasonable alternative specifications. The other 28% flip or lose significance.
- Median reproduced effect size ≈ **99% of the original** in the reported reproduction exercise. This does not establish that magnitudes are stable in the separate subset passing robustness tests.
- **More experienced re-analysis teams found lower robustness** — a warning that a fresh look by a skilled sceptic often reveals weaknesses the original authors did not see.
- **Author characteristics did not predict robustness** — so the §5c criterion 5 ("authorial and institutional track record") is a useful prior but must not dominate: well-known authors publish non-robust findings at roughly the same rate.

**2. Miske et al. — Reproducibility across 62 social/behavioural journals, 2009–2018.** A stratified random sample of 600 papers.
- **Only 24% of papers made their data available** to assess reproducibility. This is the first filter: most of the literature cannot even be checked.
- Of papers that could be assessed: **53.6% precisely reproducible, 73.5% approximately reproducible** (within 15% of original effects or 0.05 of p-values).
- **Economics and political science were the most reproducible fields** in the sample — which corroborates §5a's choice to anchor on Top-5 econ/polisci rather than psychology, sociology, or business journals.
- **More recent papers are more reproducible** than older ones, and papers from journals that require data sharing are more reproducible than those from journals that do not. This means we should weight post-~2015 Top-5 and field-journal publications higher.

**3. Aczel, Szászi et al. — Analytical robustness (Multi100 project).** Hundreds of independent analysts re-analysed the same studies with their own justifiable statistical choices.
- **Only ~34% of studies were robust** in the strict sense that *every* re-analyst reached the same conclusion as the original.
- **74% of individual re-analyses converged with the original conclusion**, but the variation across analysts was substantial enough that many specific studies would flip depending on who was running the code.
- **Analyst experience and field expertise had little effect** — the variance is driven by the choices, not the choosers. Different but equally defensible data-processing, model-specification, and inference decisions lead to different answers on the same data.
- Implication for us: when a constitutional clause would rest on a single paper's point estimate, it is almost certainly resting on one justifiable analytic path among many. Prefer findings that have been tested by multi-analyst projects, multiverse analyses, or specification curves.

**4. Tyner et al. — Replicability of 274 claims from 164 papers.** High-powered replications (median power 99.6%) of claims drawn from 54 journals.
- **~49% of papers replicated** (statistical significance with the same pattern, weighted by paper). Across 13 different metrics, success rates ranged from 28.6% to 74.8%, with a median of 49.3%.
- **Replication effect sizes were about 40% of the originals** (median Pearson's r: 0.25 → 0.10; a ~82% reduction in shared variance).
- Replication rates across disciplines were modest: 42.5%–63.1% for fields with at least 20 replications.
- Implication: examine replication estimates and publication-bias evidence for the relevant finding or literature. These sample-level comparisons do not justify halving every reported effect size or estimating the true effect of an unrelated constitutional rule.

#### What these findings can and cannot establish

The four projects study different populations, units and outcomes; some tests also overlap conceptually. Their headline rates are not independent stages of one experiment and cannot be multiplied into the probability that a policy claim is true or will survive all scrutiny. The earlier “well under 20%” assertion is withdrawn; even its optimistic arithmetic was about 22.2%, but correcting that arithmetic would not validate the inference.

Keep computational reproduction, robustness to justified analytic choices, replication in new data and external validity separate. Evidence about one does not automatically establish another. A causal constitutional recommendation additionally requires a plausible mechanism, appropriate comparison, and a reason the finding transfers to Hungary.

#### Operational consequences for this project

1. **Look for independent convergence.** Check whether relevant findings agree across credible designs and settings, including null or contrary results. Several papers sharing data or assumptions are not independent confirmation; paper counts do not outweigh research quality.

2. **Prefer literatures that have been meta-analysed or replicated.** If the I4R, SCORE, Multi100, or similar projects have touched the sub-literature we care about, use their assessments as the first pass. The Brodeur/I4R corpus is explicitly economics and political science — exactly the fields we rely on most.

3. **Use study-specific uncertainty and sensitivity.** Report the original estimate and its uncertainty, relevant replication or meta-analytic estimates, and threats to identification or transferability. Where magnitude affects a recommendation, state how the recommendation changes under plausible smaller, null or opposite effects. Label hypothetical scenarios as sensitivity analysis; do not call an arbitrary adjustment a replication estimate or declare a clause “safe” on that basis.

4. **Add a "robustness status" field to each empirical citation.** Every `inspired_by` or `research/` note that cites a specific paper should record:
   - Has it been computationally reproduced? (I4R, journal data editor, independent verification, or "not checked")
   - Has it been independently re-analysed with alternative specifications?
   - Is there a published replication or meta-analysis?
   - Journal's data-sharing regime at time of publication (mandatory + data editor / mandatory / voluntary / none)

5. **Favour journals with mandatory data sharing and data editors** — the Brodeur and Miske results both show that such journals produce more reproducible work. Econometrica, QJE, AER, JPE, REStud, AEJs, APSR, and AJPS all qualify; many field journals do not yet. When choosing between equally relevant findings, break the tie in favour of the stricter-data-policy venue.

6. **Take the "skilled sceptic" result seriously.** Brodeur's finding that *more experienced re-analysts found lower robustness* implies that our own re-reading of a paper will tend to find more problems than the authors acknowledged. Budget for this: when a paper's central claim seems to line up *too* neatly with the clause we want to write, that is a signal to slow down, not speed up.

#### Project repositories (for follow-up in research sessions)

- Multi100: <https://github.com/marton-balazs-kovacs/multi100>
- OSF project pages: <https://osf.io/dtzx4/overview>, <https://osf.io/bzfgy/overview>, <https://osf.io/g5sny/overview>, <https://osf.io/8wsqx/overview>

The preprints themselves live at `research/nature/{brodeur,miske,szászi,tyner}.pdf` and are gitignored.

### 5f. Balance with public legibility

A constitution is not an economics seminar. The rule is: *don't make empirical claims you cannot defend, but don't force fragile empirics into the text where a neutral, principle-based formulation will do*. Where a modern empirical finding is relevant to an article, record it in the `inspired_by` block as justification; the constitutional text itself should remain accessible and uncontested.

**Explicitly:** Do not use the constitution to push any ideological position — on either side — dressed up as social science. "Woke" reformulations and reactionary counter-reformulations are equally unsuitable. The test is whether the claim could appear, uncontroversially, in a methodologically rigorous cross-country dataset's codebook — with the evidential status and untested assumptions recorded under §5e. Normative choices must be identified as such; they cannot acquire legitimacy from a statistical checklist.

---

## 6. Hungarian translation: sources and conventions

The final deliverable includes a Hungarian translation mirroring the English articles in the `translation/` directory. To keep the translation legally fluent and terminologically stable, the translator must use the Hungarian-language originals of earlier Hungarian constitutions as the *primary* source of legal vocabulary — *not* machine translation from English.

### 6a. Primary reference texts

| Document | Use | URL |
|---|---|---|
| **Magyarország Alaptörvénye (2011)** — currently in force; the text this project replaces | Main terminological reference; most legal terms the average Hungarian reader expects come from here | [net.jogtar.hu/jogszabaly?docid=a1100425.atv](https://net.jogtar.hu/jogszabaly?docid=a1100425.atv) |
| **A Magyar Köztársaság Alkotmánya (1949/XX, rewritten 1989)** — the previous, pre-2011 constitution | Secondary reference; preferred where the 2011 text introduced novel framings that will *not* survive in this draft | [alkotmanybirosag.hu/alkotmany-1989](https://alkotmanybirosag.hu/alkotmany-1989/) |

### 6b. Translation rules

1. **For clauses that survive (in substance) from prior Hungarian constitutions, use the existing Hungarian wording** as the base and adapt only where the English draft differs. Example: the capital is `Budapest`, not a back-translation of "Budapest"; the national anthem is `Himnusz`; the official language is `magyar nyelv`. These formulations exist already and work; do not reinvent them.

2. **For clauses imported from other constitutions, first look for an established Hungarian legal equivalent.** The 1989 and 2011 Hungarian texts both borrowed from German, Austrian, and French constitutional traditions, so a Hungarian rendering of *"constructive vote of no confidence"*, *"proportionality"*, *"human dignity"* etc. already exists in Hungarian legal vocabulary. Use it.

3. **Where the 1989 and 2011 wording diverge**, prefer:
   - The **1989 version** for clauses that the 2011 redraft politicised, narrowed, or loaded with ethno-religious framing (preamble themes, family definitions, heritage clauses).
   - The **2011 version** for clauses that are technically updated and uncontroversial (EU accession mechanics, modern rights vocabulary, data protection).

4. **Tone:** solemn but modern Hungarian. Avoid both (a) the archaic ceremonial register of the Horthy-era texts and (b) the bureaucratic, abbreviation-heavy register of recent ordinary-law statutes. The model is the cleaner passages of the 1989 text and modern Hungarian-language scholarly constitutional writing.

5. **New vocabulary** (for genuinely novel concepts — e.g. digital-age rights, environmental stewardship formulations borrowed from the Swiss or Portuguese constitutions) should be coined with an explanatory footnote in the commentary (not in the constitutional text itself), cross-referenced to the English source.

### 6c. Translation workflow

1. Draft article in English (Phase 1–7 in §8).
2. For each clause, identify whether it corresponds to an existing Hungarian-language constitutional formulation in the two reference texts; paste that as the starting point.
3. Adapt wording to match the English draft's intent, retaining legal-register Hungarian.
4. Record in `translation/XX-topic.md` a comment block listing which clauses carry over from which prior Hungarian text.

---

## 7. Abuse-resistance watchlist

Certain topics are not neutral for Hungary given constitutional history since 2010. Each requires explicit abuse-resistance testing: could a simple parliamentary majority weaponise this clause?

| Topic | Risk in Hungarian context | What to borrow |
|---|---|---|
| Constitutional Court | Jurisdiction stripped; packed with loyalists | Germany: broad jurisdiction, staggered terms, qualified majority for appointment |
| Amendment procedure | 2/3 supermajority alone is insufficient when one party holds it | Ireland: mandatory referendum for certain changes; German *Ewigkeitsklausel* (art. 79.3) |
| Electoral system | Gerrymandering; media capture; franchise manipulation | Independent delimitation commission (Ireland, Netherlands); constitutional floor on electoral law cycles |
| Executive power | PM dominance; cardinal laws used to entrench ordinary policy | Germany: constructive vote of no confidence; explicit narrow list of matters that may be cardinal |
| Judicial independence | Appointment politicised; mandatory retirement age weaponised | Denmark/Netherlands: judicial appointments via independent council |
| Public media | State capture of public broadcaster | Finland, Germany: independent oversight boards, funding insulated from annual budget politics |
| EU law supremacy | Sovereignty-based challenges | Germany art. 23; Estonia art. 1: explicit EU integration clauses |
| Human dignity | Used selectively and rhetorically | Germany art. 1: inviolable, unamendable, foundational to all other rights |
| Asylum and migration | Politicised at constitutional level after 2015 | Stay at the level of international-law compliance; avoid constitutionalising current political positions |
| Family definition | Loaded into the 2011 text in ways the ECJ and ECtHR have challenged | Stay neutral; leave definitional details to ordinary law, constitutionalise non-discrimination |
| Church recognition | 2011 tiered recognition was found non-compliant by ECtHR | Austria, Portugal: neutral recognition regime, no tiering |

---

## 8. Topic-by-topic research schedule

**Article numbering note.** This section uses the original 16-article phase outline used during the research phase. The full draft skeleton (`research/SKELETON.md`) refines this into 100 articles across 17 parts. The mapping is:

| Phase | Phase article(s) | SKELETON article(s) |
|---|---|---|
| 1 | Arts 1–3 | Preamble + Arts 1–6 |
| 2 | Arts 4–7 | Arts 7–36 |
| 3 | Arts 8–9 | Arts 37–46 (plus Art 42a — Cardinal Acts) |
| 4 | Arts 10–11 | Arts 47–58 |
| 5 | Arts 12–13 | Arts 59–69 |
| 6 | Arts 14–15 | Arts 70–85 |
| 7 | Art 16 | Arts 95–96 |

The phase labels in the schedule below refer to the original 16-article scheme.

Articles are grouped into phases. Complete one phase before starting the next — later articles build on earlier ones.

### Phase 1 — Foundations (Articles 1–3)

Do not draft later articles until Phase 1 is settled.

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 1 — State definition, basic principles, preamble** | `preamble`, `Basic_Principles`, `State_Definition_and_Symbols` | Germany art. 20, Ireland arts. 5–6, Finland §§ 1–2; apply §4a adaptation rules |
| **Art. 2 — Human dignity and rights framework** | `rights_and_duties`, `Physical_Integrity_Rights` | Germany art. 1, Netherlands art. 10, Ireland art. 40 |
| **Art. 3 — EU membership and international law** | `Explicit_References_to_Int_Law`, `Treaties` | Germany art. 23, Estonia art. 1, Austria § 9 |

### Phase 2 — Rights catalogue (Articles 4–7)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 4 — Civil and political rights** | `Civil_and_Political_Rights` | Netherlands, Ireland, Germany |
| **Art. 5 — Legal procedural rights** | `Legal_Procedural_Rights` | Germany, Austria, Denmark |
| **Art. 6 — Social and economic rights** | `Social_Rights`, `Economic_Rights` | Finland §§ 15–20, Portugal (selective), Spain |
| **Art. 7 — Equality and minority rights** | `Minority_Rights` | Netherlands art. 1, Germany art. 3, Slovenia arts. 64–65 |

### Phase 3 — Legislature (Articles 8–9)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 8 — Parliament: structure and powers** | `Structure_of_the_Legislature`, `First_Chamber`, `Legislative_Independence_and_Power` | Sweden (unicameral), Denmark, Finland |
| **Art. 9 — Legislation and cardinal laws** | `Legislation`, `Special_Legislation`, `Legislative_Rules_and_Restrictions` | Germany (organic-law limits), Ireland, Netherlands |

**Key question for Art. 9:** Hungary has used cardinal (super-majority) laws to entrench ordinary policy, putting it beyond democratic contestation. Research Germany's *einfaches Gesetz* / *Verfassungsgesetz* distinction and how Ireland limits the scope of what can be constitutionalised.

### Phase 4 — Executive (Articles 10–11)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 10 — Head of state** | `Head_of_State`, `Executive_Independence_and_Power` | Germany (ceremonial), Ireland (semi-ceremonial), Finland (shared) |
| **Art. 11 — Government and Prime Minister** | `Head_of_Government`, `Cabinet`, `Structure_of_the_Executive` | Germany (constructive vote of no confidence), Sweden, Denmark |

### Phase 5 — Judiciary (Articles 12–13)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 12 — Constitutional Court** | `Constitutional_Court`, `Judicial_Review` | Germany, Austria, Spain |
| **Art. 13 — Ordinary courts and judicial independence** | `Judicial_Autonomy_and_Power`, `Ordinary_Courts`, `Supreme_Court`, `Administrative_Courts` | Netherlands, Denmark, Ireland |

**Key question for Art. 12:** Appointment process, staggered terms, qualified majority, age limit set in constitution (not statute), and scope of jurisdiction — specifically whether the Court may review constitutional amendments themselves (Germany: yes, via *Ewigkeitsklausel*).

### Phase 6 — Elections and democratic oversight (Articles 14–15)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 14 — Elections and suffrage** | `Electoral_Rules_and_Regulations`, `Suffrage_and_Turnout`, `Electoral_Oversight` | Ireland (STV, independent commission), Netherlands, Denmark |
| **Art. 15 — Independent institutions** | `Independent_Agencies_and_Commissions`, `Media_and_Communications` | Sweden (ombudsman origin), Germany (media oversight), Finland |

### Phase 7 — Amendment and entrenchment (Article 16)

| Article | Constitute topic keys | Priority sources |
|---|---|---|
| **Art. 16 — Amendment procedure and unamendable core** | `amend`, `unamend` | Ireland (mandatory referendum), Germany (*Ewigkeitsklausel*), Denmark (double-election + referendum) |

**Key question:** What belongs in the unamendable core? At minimum: human dignity (Art. 2), EU membership (Art. 3), the democratic republic, the separation of powers, and the rights enforcement mechanism.

> **Resolved during drafting (2026-06):** Article 96 protects human dignity,
> the rule of law, the democratic and parliamentary character of the State,
> the separation of the branches of state power (added 2026-06-10, CS-9/T-9),
> and the Constitutional Court's review jurisdiction. **EU membership was
> deliberately excluded** from the core (triage decision 2026-06-10: zero peer
> precedent; membership is constitutionally anchored in Art 93(1) and shielded
> by the Art 95(3) referendum trigger instead). This paragraph's "at minimum"
> list is therefore superseded by DECISIONS — do not re-add EU on its
> authority.

---

## 9. Landing site (Cloudflare Pages)

Public-facing site presenting the current draft, inviting contributions,
and explaining the methodology. Hosted on Cloudflare Pages, served from a
custom Cloudflare-registered domain (TBD; see `site/ARCHITECTURE.md` for
the open hosting parameters).

### 9a. Scope

**v1 — at launch:**
- Hero with mission statement (Hungarian primary, English secondary).
- Bilingual constitution view: every article rendered with a HU/EN
  toggle, anchor links per article, defined-term tooltips from GLOSSARY.
- Per-article sidebar: `inspired_by` block, links to source constitutions
  on Constitute Project, link to GitHub source.
- Contribution CTA: "Javaslat" → GitHub web-UI edit URL for the article's
  Hungarian translation file; "Fork és PR" → repo fork URL.
- Methodology section: condensed Hungarian summary of PLAN §2 weighting,
  §3 old-vs-new logic, §5 meta-science calibration.
- Sources & attribution: rendering of `SOURCES.md` plus the licence text.
- Acknowledgements: contributors (auto-generated from git log).
- Cloudflare Web Analytics (cookieless; no consent banner needed).

**v2 — after the draft stabilises:**
- Live PR tracker via GitHub API (recent proposed changes, open
  discussions per article).
- Pagefind-based on-device full-text search across articles in both
  languages.
- Constitution-to-Constitute deep linking (click any `inspired_by` source
  to jump to the corresponding clause on constituteproject.org).

### 9b. Technology choices

- **Static-site generator: Astro 5** — static by default, islands
  architecture for the few interactive bits (language toggle,
  per-article sidebar), first-class Markdown/MDX, builds to plain HTML
  for Cloudflare Pages.
- **Styling: Tailwind CSS v4 (Oxide)** — design tokens for colour (sober
  palette: deep green + stone grey, *not* red-white-green nationalism),
  Hungarian-diacritic-safe serif body (Source Serif 4 or Literata),
  geometric sans headings (Geist or Inter).
- **Typography rules:** large type, generous leading, no emoji, no stock
  photography, no decorative dividers. The dignity is in the restraint.
- **Bilingual rendering:** Astro content collections per language;
  toggle via View Transitions API for instant client-side switching.
- **Search (v2):** Pagefind — on-device WASM full-text index, ~100 KB,
  zero server.
- **Analytics:** Cloudflare Web Analytics — cookieless, GDPR-compliant
  by default, zero JS overhead when hosted on Cloudflare Pages.
- **Deployment:** Cloudflare Pages, auto-build from `main` push,
  preview URLs per PR. Domain attached via Cloudflare DNS.

### 9c. Repo layout for the site

```
site/                                Self-contained Astro project
  ARCHITECTURE.md                   This subsection in long form + open hosting questions
  astro.config.mjs
  package.json
  src/
    pages/
      index.astro                   Hero + CTA + status snapshot
      alkotmany/[slug].astro        One article page per article, HU/EN side
      modszertan.astro              Methodology in Hungarian
      forrasok.astro                Sources + acknowledgements
      en/                           English mirror tree
    layouts/
      Base.astro
      ArticlePage.astro
    content/
      articles-hu.config.ts         Pulls /translation/*.md at build time
      articles-en.config.ts         Pulls /articles/*.md at build time
    components/
      LangToggle.astro
      InspiredBySidebar.astro
  public/
    favicon.svg
    og-card.png
.github/workflows/
  site-preview.yml                  Build PR previews (uploaded to CF Pages preview)
```

`site/` reads directly from `articles/`, `translation/`, `constitution.md`,
`SOURCES.md`, and `research/GLOSSARY.md` at build time — no content
duplication.

### 9d. Out of scope (for now)

- Comment system on the site itself (GitHub issues fill this role).
- Account / login flows.
- Server-side rendering or any dynamic backend.
- Non-EN / non-HU languages.

---

## 10. Local-data query patterns

These are the canonical patterns for working with the local CCP files.
Save outputs to `research/raw/` (gitignored) before further processing.

### 10a. Latest in-force snapshot per country

```python
import pandas as pd

df = pd.read_csv("data/characteristics/ccpcnc_v5.csv", low_memory=False)
# Historical reproduction: latest in-force record per polity, including defunct polities.
latest = (df[df["c_inforce"] == 1]
            .sort_values("year")
            .drop_duplicates("cowcode", keep="last"))
print(latest.shape, latest["country"].nunique())
```

### 10b. Topic prevalence in an explicitly defined pool

The historical pass-2 filter has 215 terminal in-force polity records; retaining
terminal years from 1990 onward gives 200, including South Yemen (1990), the GDR
(1990), and Czechoslovakia (1992). Requiring `year == 2023` gives 197 CCP polity
records. Neither result is automatically a UN-membership census or a 2026
cross-section. See the errata's polity register before using a global claim.

The ten decision-relevant checks use 26 named EU peers, excluding Hungary,
with 2023 records. Their membership is explicit in
`country-weights-extract.csv` (`country`, `cowcode`, `score`, `status`). The
extract is generated from the EU rows of `country-weights.md`; it is not a
complete 174-country scoring dataset.

```python
# Example: coded presence of an eternity clause among the 26 EU peers.
weights = pd.read_csv("research/country-weights-extract.csv")
eu = latest.loc[latest["year"].eq(2023)].merge(
    weights, on=["cowcode", "country"], how="inner", validate="one_to_one")
assert len(eu) == 26
values = pd.to_numeric(eu["unamend"], errors="coerce")
raw_presence = values.eq(1).sum() / len(eu)
weighted_presence = eu.loc[values.eq(1), "score"].sum() / eu["score"].sum()
# Always report the full code distribution and missing observations too.
print(values.value_counts(dropna=False).sort_index())
```

Presence, explicit negative coding, other responses (96), undetermined (97),
unspecified (98), inapplicable (99), and missing data must remain distinct.
Code 90 means explicitly left to non-constitutional law where the variable
allows it. Numeric variables have their own special codes: for `CONTERM`,
0 means unspecified and 100 means no fixed term/life tenure. Consult each
variable's codebook and conditional eligibility; do not use a universal
“not 1 means absent” interpretation. A share of the whole pool is a share
with that constitutional feature coded, not a census of real-world
institutions. Report a conditional denominator separately when relevant.

`scripts/verify-pass2-claims.py` verifies the pinned data hash, membership,
weights, and rounding, prints code distributions and coding coverage, and
checks both the 12-year term's whole-peer (4.1%) and CC-state (5.4%) rates.
Use `--write-extract` only to deliberately regenerate the peer crosswalk.

### 10c. Provision durability across constitutional events

```python
chr_df = pd.read_csv("data/chronology/ccpcce_v6.csv")
# All amendment events per country
amends = chr_df[chr_df["evnttype"].str.lower() == "amendment"]
# Within a constitutional system, the survival of a given clause
# requires joining chronology with the characteristics rows for the
# years bracketing each event and checking whether the variable
# value flipped. Treat any flip as a "potentially contentious" signal
# and inspect the original article text on Constitute.
```

The first-pass topic files in `research/topics/` already contain
verbatim quotations from priority constitutions. *Before* hitting the
Constitute API for new verbatim text, re-read the relevant topic file —
the quote you need is likely already there.

### 10d. The fallback Constitute API workflow

For verbatim text *not* already in a topic file:

```python
import requests
BASE = "https://www.constituteproject.org/service"

# Top 26 EU constitutions (score-ordered from research/country-weights.md)
EU_PRIMARY = [
    "Ireland_1937", "Malta_1964", "Austria_1945", "Germany_1949",
    "Luxembourg_1868", "Finland_1999", "Slovenia_1991", "Slovakia_1992",
    "Sweden_1974", "Denmark_1953", "Greece_1975", "Spain_1978",
    "Portugal_1976", "Poland_1997", "Netherlands_2008", "Lithuania_1992",
    "Estonia_1992", "Czech_Republic_1993", "Latvia_1922", "Cyprus_1960",
    "Croatia_1991", "Romania_1991", "France_1958", "Italy_1947",
    "Bulgaria_1991", "Belgium_2014",
]

NON_EU_SELECT = [
    "Switzerland_1999", "Iceland_1944", "Norway_1814",
    "New_Zealand_1986", "Canada_1982", "Australia_1901",
    "South_Korea_1987", "Taiwan_1947", "Japan_1946",
]

def get_topic_sections(topic_key, cons_ids):
    params = [("key", topic_key)] + [("cons_id", cid) for cid in cons_ids]
    r = requests.get(f"{BASE}/sectionstopicsearch", params=params, timeout=60)
    r.raise_for_status()
    return r.json()
```

Note: API IDs can lag behind the chronology (see the preamble topic
file §1) — Slovakia and Slovenia in particular use version-stamped IDs
(`Slovakia_2017`, `Slovenia_2016`) for topic queries. When `EU_PRIMARY`
above fails, try the latest version from the `constitutions` index.

---

## 11. Data hygiene before making the repo public

The following files are under `research/` and are licensed or embargoed such that they must **not be redistributed** or hosted publicly:

```
research/weighing/country_SCI.csv                  (Facebook SCI)
research/weighing/cultural_distance_PSW2024.csv    (PSW 2024)
research/weighing/religious_distance_PSW2024.csv   (PSW 2024)
research/nature/brodeur.pdf                        (preprint)
research/nature/miske.pdf                          (preprint)
research/nature/szászi.pdf                         (preprint)
research/nature/tyner.pdf                          (preprint)
```

In addition, two files committed in early history must be stripped before
going public: `research/weighing/country_SCI.csv` (commit `f9b7d5a`) and
`data/chronology/ccpcce_v6.csv` (untracked as of 2026-06-10 but present in
history); the tracked `.DS_Store` files were removed the same day. Use
`scripts/strip-history.sh`, which wraps the recipe below with pre-flight
checks. If any of the others were committed in early history, rewrite history
before going public:

```bash
git filter-repo --path research/weighing/country_SCI.csv --invert-paths
git filter-repo --path research/weighing/cultural_distance_PSW2024.csv --invert-paths
git filter-repo --path research/weighing/religious_distance_PSW2024.csv --invert-paths
git filter-repo --path-glob 'research/nature/*.pdf' --invert-paths
git push --force-with-lease
```

Requires `git filter-repo` (`brew install git-filter-repo`). Do this before any collaborators fork the repo.

The *derived* scores, rankings, and tables in this PLAN.md are fine to publish — they do not reconstruct the underlying proprietary datasets.

---

## 12. Second-pass research methodology

The first-pass topic files in `research/topics/` were built from priority
constitutions (top-26 EU + select non-EU) using direct text extraction
from the Constitute Project. The second pass extends that coverage to
**the explicitly defined CCP polity pools described in §10b** using the local datasets, with
three goals:

1. **Test SKELETON design choices against the universe.** For each
   provision currently in `research/SKELETON.md`, compute its prevalence
   across the chosen dated polity pool (raw) and the named peer pool
   (raw and weighted by editorial score). Flag any choice that is present in fewer than 20% of the pool
   without a strong durability or peer-quality argument.
2. **Detect contentious flip-flops.** Use `ccpcce_v6.csv` to identify
   constitutional systems where the relevant clause type has been added
   *and later removed*, or added in some constitutions and rejected in
   later replacements. STYLE.md forbids such provisions; if the SKELETON
   contains one, surface it.
3. **Surface omissions.** Identify provisions that appear in a large
   majority of high-ranked EU constitutions but are absent from SKELETON
   — candidates to add (subject to abuse-resistance scrutiny per §7).

### 12a. Workflow per topic

Each second-pass session reads the corresponding first-pass topic file
and produces a `research/topics/{topic}-pass2.md` that **appends to**,
rather than replaces, the first-pass file. The pass-2 file is a
quantitative complement to the pass-1 qualitative analysis.

Pass-2 structure (mirrors the first-pass topic files' header conventions):

```
# Topic NN — <name> (pass 2)

*Quantitative complement to research/topics/<topic>.md.*
*Source: data/characteristics/ccpcnc_v5.csv (CCP v5, Nov 2025) and
data/chronology/ccpcce_v6.csv (CCP v6, Apr 2026). Both CC BY-NC 3.0.*

## 1. Variables covered by this topic
| CCP variable | Codebook section | Range / values |
| ... |

## 2. Prevalence in the in-force pool
- Raw count of constitutions adopting each design pattern.
- Weighted prevalence using research/country-weights.md.
- Cross-tab by EU vs non-EU vs candidate.

## 3. Provision durability (chronology evidence)
- For each pattern in §2: counted additions, amendments, removals over
  all constitutional events 1789–2025.
- Specific systems where the pattern was adopted-then-repealed.

## 4. SKELETON design check
- For each article in SKELETON tagged with this topic:
  - Stated design → prevalence cell in §2 → durability cell in §3 → verdict.
- Flag any choice in <20% of weighted pool without strong justification.
- Flag any contentious-flip-flop.

## 5. Candidate additions
- Provisions in ≥66% of weighted EU pool that are absent from SKELETON.
- For each: abuse-resistance assessment (PLAN §7), proposed treatment.

## 6. Updates needed
- DECISIONS.md entries to add.
- SKELETON.md edits to propose (do not apply; flag for human review).
```

### 12b. Inputs available to second-pass sessions

Each second-pass session has access to:

- The full local data: `data/characteristics/ccpcnc_v5.csv`,
  `data/chronology/ccpcce_v6.csv`, plus the codebook PDFs.
- The corresponding first-pass topic file under `research/topics/`.
- `research/SKELETON.md`, `research/DECISIONS.md`,
  `research/country-weights.md`.
- The hungarian-baseline topic file.
- Standard Python: pandas, duckdb-via-pandas, pypdf. No internet
  required for the prevalence/durability layer.

### 12c. Outputs and discipline

- Primary output: `research/topics/{topic}-pass2.md`.
- Updates to `research/HANDOFF.md` recording what flipped, what was
  flagged, what needs a human decision.
- *No* edits to SKELETON, STYLE, DECISIONS, or any article file
  directly. Pass-2 surfaces; humans decide.
- Commit with `research: pass-2 quantitative complement for <topic>`.

### 12d. Sequencing

All 16 topic pass-2 sessions are independent and may run in parallel.
The batch runner (see `prompts/research/pass-2/README.md`) is designed
for that. Expected duration per session with Opus 4.8 at max thinking
effort: ~10–25 minutes wall-clock (each session reads ~50–200 MB of
local CSV, runs a few dozen pandas pivots, and writes one Markdown
file).

After all 16 are complete, a final reconciliation pass — analogous to
the 2026-05-28 scaffolding reconciliation — consolidates the flagged
items into a single batch of decisions for human approval.

---

*Sources: Constitute Project (CC BY-NC 3.0); EIU Democracy Index 2024; Facebook Social Connectedness Index; PSW Cultural Distance Dataset 2024; PSW Religious Distance Dataset 2024 (2020 wave); IMF World Economic Outlook 2026; Comparative Constitutions Project Characteristics v5 (Nov 2025); Comparative Constitutions Project Chronology v6 (Apr 2026); V-Dem; Polity5.*
