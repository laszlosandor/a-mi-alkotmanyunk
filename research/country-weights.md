# Country Weights for Comparative Constitutional Sourcing

*Last computed: 2026-04-15. Companion to `research/PLAN.md` §2. This file is the stand-alone weighting matrix used to rank peer constitutions for drafting the new Hungarian constitution.*

**Interpretive correction, 15 September 2026:** these scores are editorial consultation priorities, not empirical estimates of constitutional quality, effectiveness or causal success. The factors, imputation and EU multiplier reflect value judgments about relevance to Hungary. They do not validate a provision. The recorded 174-entry scoring exercise, the 50-entry table, the 26-entry EU-peer extract, the CCP polity universe and the set of sources actually cited are different sets. “EU-26” means the EU members other than Hungary, which is treated separately as the historical baseline. See [evidence errata](reviews/evidence-errata-2026-09-14.md).

---

## Formula

Each country receives a raw composite score on [0, 1] from six normalised factors, then an EU-membership multiplier is applied.

### Factor weights

| Factor | Weight | Direction | Source | Normalisation |
|---|---:|---|---|---|
| Democracy Index 2024 | 28% | Higher = better | EIU Democracy Index 2024 | Min–max over sample |
| Document recency (`year_enacted`) | 7% | Newer = slightly better | Constitute Project API | Min–max over sample |
| Social Connectedness Index with Hungary | 20% | Higher = better | Facebook SCI, country-pair | Log, then min–max |
| Cultural distance from Hungary | 18% | **Lower = better** | PSW 2024 `cultdist_std` | Inverse min–max |
| Religious distance from Hungary | 12% | **Lower = better** | PSW 2024 `reldist_weighted`, 2020 wave, standardised | Inverse min–max |
| GDP per capita PPP 2026 | 15% | Higher = better | IMF WEO 2026 | Log, then min–max |

Missing distance values use the sample median. The stated formula floors pre-1789 enactment years at 1789 for normalization; the displayed UK year of 1689 is the historical label. The original full scoring computation is not reproduced by the EU-peer extract.

### EU-membership multiplier

Applied after summing the weighted, normalised factors:

| Status | Multiplier | Rationale |
|---:|---:|---|
| EU member | × 1.00 | Full weight. EU law supremacy, Charter alignment, and free-movement compatibility are hard constraints for this project. |
| Non-EU democratic | × 0.65 | Valid models where EU law is silent (direct democracy, ombudsman, pacifism, post-authoritarian rights catalogues). |
| EU accession candidate | × 0.55 | Useful for post-communist transition comparisons; texts are often still in flux. |

The multiplier is intentional. On topics where EU membership dictates the frame, EU member texts anchor the draft. On topics where EU law is silent (direct democracy, public media, ombudsman design), a strong non-EU source can still carry the day — the multiplier reduces but does not silence it.

### Interpretation of the two distance variables

Cultural distance (PSW 2024) is built from World Values Survey questions and captures generalised value differences. Religious distance measures the composition of religious adherents. Weighting them separately prevents one from swamping the other — a culturally similar but religiously distant country will have different church–state architecture from a culturally similar and religiously close one, and both dimensions matter for constitutional drafting (church–state clauses, oath formulas, holiday regimes, freedom-of-conscience provisions).

---

## Top-50 ranking

*Cul. and Rel. are standardised distances from Hungary; more negative = closer. The 26 EU peers other than Hungary occupy the top 26 positions in the recorded ranking.*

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

---

## Notable observations

- **Ireland** takes first place: near-top democracy (9.19), very high GDP (PPP), Catholic heritage close to Hungary on both cultural and religious dimensions, moderate cultural distance.
- **Poland, Portugal, Spain** (ranks 14, 13, 12) rise substantially once religious distance is added — Catholic heritage matters for church–state, oath, and conscience clauses.
- **Japan** sits at rank 37: culturally close on several WVS dimensions, but religiously very distant (Shinto/Buddhist majority) — which is exactly the kind of divergence the two-distance scheme is meant to surface.
- **Estonia** and **Czech Republic** (17, 18) are held back by religious distance (highly secular / non-Christian-majority profile), which reflects this ranking’s normative preference, not demonstrated constitutional suitability. It should not block consulting them where their institutional mechanisms are relevant.
- **Netherlands** (15) and **Belgium** (26) score lower than their content quality would suggest because their document `year_enacted` values are old (1814, 1831). Treat them as top-tier on content regardless of the score — their texts have been continuously amended; see `PLAN.md` §3.
- **Switzerland** (27) is the highest-scoring non-EU country despite the × 0.65 multiplier: recent 1999 rewrite, high democracy (9.03), strong SCI with Hungary, moderate distances.

---

## Practical guidance for drafting

- **Ranks 1–26 (all EU)** — Always consult. Use the scores to order consultation, then assess and justify the actual mechanism.
- **Ranks 27–44 (strong non-EU democracies)** — Consult when an EU source is absent, weak, or when the topic is a known strength of that country:
  - Switzerland: direct democracy, popular initiative
  - Norway, Iceland: ombudsman, sovereign-wealth governance
  - New Zealand, Canada, Australia: rights catalogue, statutory bill of rights
  - Japan: civilian control of the military, pacifism clause
  - Taiwan: digital-age rights, transitional justice
  - South Korea: constitutional court design, post-authoritarian transition
  - Costa Rica: abolition of the military, environmental stewardship
- **Below rank 44** — Background only. Useful chiefly for *convergence* checks: a clause that appears in both top-ranked and very low-ranked constitutions is a cross-cultural signal worth taking seriously even if any single low-ranked source would not merit direct borrowing.

---

## Caveats

1. **The historical scoring exercise reports 174 entries**; only the top 50 are tabulated here. The maintained machine-readable extract contains just the 26 EU peers. No complete 174-entry scoring output is supplied here, so do not describe these tables as a reproducible all-country weighting exercise.
2. **Year enacted ≠ document quality.** The old documents in the top 26 (Netherlands 1814, Belgium 1831, Luxembourg 1868) have been continuously amended. Do not discount them on longevity grounds. See `PLAN.md` §3 on the distinction between document recency and provision durability.
3. **Country score ≠ article score.** Even a top-ranked country may have a weak clause on a particular topic, and even a low-ranked country may have a strong clause. The country score governs the *order of consultation*, not the final borrowing decision.
4. **Missing distance values** (marked with median imputation in the earlier draft — here: Costa Rica, Mauritius, Taiwan, India, Brazil, South Africa on cultural distance) should be treated as low-confidence on the distance factor specifically.
5. **Some source values are approximate** for non-EU countries where I used rounded public estimates rather than the authoritative latest IMF or WVS figures. Sensitivity of the full ranking to those approximations has not been demonstrated; do not cite exact scores as precise. Test alternative weights or plausible source values only if a borderline selection depends on the ranking.
6. **The scheme is deliberately not EU-exclusive.** The × 0.65 multiplier on non-EU democracies keeps Switzerland, Norway, New Zealand, and others in the pool for topics where EU sources are thin. See `PLAN.md` §2 for the rationale.

---

## Data provenance

| Source | File / URL | Licence |
|---|---|---|
| EIU Democracy Index 2024 | public report | fair use for scoring |
| Constitute Project | `constituteproject.org/service/constitutions?lang=en` | CC BY-NC 3.0 |
| Facebook Social Connectedness Index | `research/weighing/country_SCI.csv` (gitignored) | not for redistribution |
| PSW Cultural Distance 2024 | `research/weighing/cultural_distance_PSW2024.csv` (gitignored) | not for redistribution |
| PSW Religious Distance 2024 | `research/weighing/religious_distance_PSW2024.csv` (gitignored) | not for redistribution |
| IMF World Economic Outlook 2026 | public report | fair use |

The **derived scores in this file are safe to publish**; they do not reconstruct the underlying proprietary datasets.

---

*See `research/PLAN.md` §2 for the methodology, §3 for the old-vs-new signal, and §5 for the empirical-evidence guardrails that apply when borrowing specific provisions.*

## Using the peer extract

`country-weights-extract.csv` is a 26-row crosswalk of the table's EU peers to CCP names and `cowcode` identifiers, with their recorded three-decimal scores. Regenerate it with `python3 scripts/verify-pass2-claims.py --write-extract`; a normal verifier run checks it without editing files. The September checks use 2023 observations, not current legal inventories. A topic may legitimately rely more often on a lower-ranked source: record the particular mechanism, Hungarian adaptation and limitations instead of implying that citation frequency follows the weights.
