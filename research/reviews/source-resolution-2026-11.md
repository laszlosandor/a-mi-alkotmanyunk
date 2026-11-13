# Source resolution — first tranche of the provenance rebuild (12 November 2026)

`python3 scripts/peer_corpus.py resolve --csv research/reviews/source-resolution-2026-11.csv`
looks up every `primary_sources` entry of the 102 units in the offline
Constitute corpus and records where the cited provision is and how it begins.

| Status | Entries | Meaning |
|---|---:|---|
| found | 265 | The cited article exists in the cached in-force English text; the CSV gives its place and first 200 characters. |
| no article number | 16 | Preambles, named instruments and the like; nothing to look up mechanically. |
| not in offline corpus | 15 | ECHR, EU Charter, GDPR, ICCPR, Japan: outside the 30 cached texts. |
| 1989 text not in corpus | 6 | Hungary's 1989 Constitution is not on Constitute. |
| not found | 1 | Article 63 cites Portugal 217–218; the label did not resolve and needs a manual check. |

What this is: proof that 265 citations point at a real provision, with its
opening words beside the draft article that cites it. What it is not: a check
that the draft follows that provision. That reading is still to be done entry
by entry, and until it is the site lists these under "Lásd még", not as sources.

After the November round the frontmatter cites 20 of the 26 EU peers; Malta,
Luxembourg, Denmark, Latvia, Cyprus and Bulgaria are still never cited. Germany
remains the first-listed source of most units, because the skeleton-era entries
were kept and new ones appended. Re-ranking each article's entries by what was
really borrowed is the second tranche.

The excerpts are short quotations from the Constitute Project's English texts
(Comparative Constitutions Project, CC BY-NC 3.0). The full cached texts stay
out of the repository.

Related: `python3 scripts/peer_corpus.py gaps` prints the reverse prevalence
scan (yes/no CCP features common among the EU peers) that the round audit
introduced; it needs the local CCP characteristics file.
