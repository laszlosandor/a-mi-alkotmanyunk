# What changes when all 50 published weights count?

The November 21 benchmark used 26 EU peers. Its script filtered the ranking through a dictionary containing only those countries. The separate text reader included Switzerland, Iceland and Norway but still omitted the other 21 published peers. Those were implementation choices. The original ranking already gave EU members more weight. The two tools now use the same 50-row table. Hungary remains a historical comparator. Singapore has a CCP record and a readable constitution, but no score in that table. It is reported separately.

## Holding the questions constant

| Weighted average agreement of the Hungarian draft with each peer | Original 340 items | Expanded 368 items |
|---|---:|---:|
| All 50 published peers | 65.4% | **67.7%** |
| EU members other than Hungary (26) | 67.2% | 69.6% |
| Ranked countries outside the EU (24) | 61.4% | 63.6% |
| Singapore alone, unweighted | 55.1% | 58.5% |

The wider group scores about two percentage points lower than the EU group in either column. The questionnaires differ **between** columns. Both start from the same 227 coded variables. A multiple-choice option enters the comparison if the draft, Hungarian baseline or the chosen comparison group uses it. The additional countries bring in 28 options. Shared absences on these options also count as agreement. Comparing the old 67.2% directly with the new 67.7% would conceal both changes.

On 368 items the 2011 Hungarian text agrees with the 50 peers on **68.8%**. A typical peer agrees with the other 49 on **68.7%** (median, range 60.7–72.8%). Twenty peers have lower leave-one-out agreement than the draft's agreement with the group. A different statistic asks how often the draft matches the most common weighted answer. That gives 72.3%; it is not the percentage used in the table. These are counts of scored features. They say little about judicial independence or whether two remedies work equally well in practice. [Country results](weighted-alignment-countries-2026-11-22.csv) · [Each question, coverage and draft coding](weighted-alignment-items-2026-11-22.csv)

## The countries the editor asked about

| Comparator | Published weight | Matches / comparable items, out of 368 | Agreement |
|---|---:|---:|---:|
| Switzerland | 0.490 | 169 / 257 | 65.8% |
| Iceland | 0.486 | 185 / 299 | 61.9% |
| Norway | 0.468 | 192 / 286 | 67.1% |
| New Zealand | 0.369 | 101 / 238 | 42.4% |
| United Kingdom | 0.357 | 117 / 240 | 48.8% |
| United States | 0.282 | 144 / 271 | 53.1% |
| Singapore | unranked | 189 / 323 | 58.5% |

For each country the numerator counts matches on items scored for both texts. Its own denominator excludes unknown or inapplicable items. The weighted mean averages the resulting country percentages with the published weights. EU peers account for 16.537 of 24.133 total weight (68.5%). A comparison excluding all 30 peers with imputed CCP coding yields 63.9% on the same 368 items. That also changes the countries being compared. The country CSV includes counts on the stricter intersection where the 2011 Hungarian record and the draft can both be compared with the peer. [CCP Characteristics v5](https://comparativeconstitutionsproject.org/download-data/) · [Earlier scoring rules and limitations](peer-alignment-2026-11.md)

The British constitution includes statutes, judgments and conventions. A coded selection of instruments captures only some of that settlement. A modest UK or New Zealand score is a reason to read the relevant Act before judging whether Hungary is missing a safeguard. In Singapore the available record is imputed. No Singaporean observation contributes to another country's score, the option list or the weighted mean. [UK Parliament on the constitutional sources](https://www.parliament.uk/site-information/glossary/constitution/) · [Examples worth reading across legal systems](beyond-eu-2026-11-22.md)

## How to reproduce the comparison

The historical project recorded 174 scored countries. Only 50 numeric weights are published. The older EU CSV is an extract for reproducing the second research pass. The local SCI and distance files are component inputs and do not contain the missing final scores. This calculation uses each published score exactly once. A 174-country weighted estimate would require the missing weights or a separately specified and labelled reconstruction. [Published weights and provenance](../country-weights.md)

With the private CCP Characteristics v5 CSV installed, run:

```sh
python3 scripts/peer_alignment.py --lists --csv /tmp/ranked-items.csv --countries-csv /tmp/ranked-countries.csv
python3 scripts/peer_alignment.py --pool ranked --items eu
python3 scripts/peer_alignment.py --pool eu --csv /tmp/eu-items.csv
```

The first command reports the EU and non-EU subgroup means on the common 368-item list and writes the country ledger including Singapore. The second holds the original 340 items fixed. The third reproduces the earlier EU item CSV byte for byte. Each matched row is in force in the pinned 2023 CCP file. The dated text collection and current primary sources serve a different purpose, identifying how a particular provision is worded.
