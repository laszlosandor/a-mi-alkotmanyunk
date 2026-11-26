# Comparing the November 24 draft and the January 2026 Fundamental Law

On the same 15,626 country-by-item observations, the proposed constitution agrees with the 50 ranked peers 67.4% of the time. The Fundamental Law in force on 1 January 2026 agrees 66.7%. The calculation averages each country's match rate with the project's published consultation weights. Both figures describe answers to the questionnaire. The 0.7 percentage-point difference cannot tell us how courts behave or how well a right is protected. [Published results and country counts](../../site/public/data/alignment.json) · [Official January text](https://njt.jog.gov.hu/jogszabaly/2011-4301-02-00.23) · [January coding and amendment history](historical-baseline-2026-01-01.md)

## Which questions and countries count?

The proposal can be scored on 357 items from 216 questions in the pinned 2023 CCP Characteristics v5 data. Each peer supplies between 246 and 353 comparable answers. The full draft-to-peer mean is 67.3817%. On the 348 items also scorable for January, 67.3558% of the weighted peer answers match the draft and 66.6869% match the Fundamental Law. These are the figures paired in the Qubit draft. The older 2011 adoption coding does not enter this two-text comparison. Its separate three-way sensitivity in the JSON uses 340 items available for all three texts.

The country table and histogram use the full 357-item draft comparison. Each country appears once in the histogram. Its dashed line uses the weights from the published ranking. The EU-only mean on the same 357 items is 69.3%. All 24 ranked non-EU states enter the main statistic. Singapore has no published weight and appears separately. Thirty peer records carry forward earlier CCP coding. A shared absence can count as agreement, and the result depends on which features the questionnaire covers and how many options it asks about. [Weights](../country-weights.md) · [CCP data and codebook](https://comparativeconstitutionsproject.org/download-data/)

## Why the figures changed

Article 10 now gives an explicit right to release if a person held pending trial cannot be tried within a reasonable time. The draft response to PREREL changes to yes. CCP v5 also gives several different affirmative codes to questions such as the right to strike and choice of an electoral system. The decoder now follows each such question's codebook. For a question that uses only an affirmative answer and “not specified,” silence can establish absence of the named textual guarantee. An explicit denial and an undetermined answer have different meanings where the codebook distinguishes them.

A check against the January coding also changed the treatment of eleven draft answers. The oath's content is left to law, and free enterprise is protected without an express designation of the economic system. Employment, access to science and housing appear as objectives of the State. Assistance indispensable for a dignified life is owed to people unable to provide for themselves. The family and marriage are protected as institutions, while sex equality is guaranteed generally. The text is silent on renunciation of citizenship and distinguishes expulsion of a citizen from collective expulsion of foreigners. The coding sheet now records those qualifications or silence. Treating them as unavailable for a binary match applies the same standard to both Hungarian texts. The [dated November 22 report](weighted-alignment-2026-11-22.md) retains its original inputs and decoder. [Current draft coding](draft-ccp-coding-2026-11.csv) · [Variable-specific decoder](../../scripts/peer_alignment.py)

## What an article can show

The article pages report 125 questions across 62 of the 101 articles. The methodology page gives the two questions attributable to the Preamble, bringing coverage to 127 questions across 63 units. Each question is linked to one article, admits a binary or single categorical draft answer and has comparable responses from at least 25 countries representing at least half the published weight. The percentage is the share of responding weight with the draft's answer. The accompanying integers count countries. Jointly sourced responses and multiple-choice option families cannot stand in for independent features of a single article. A provision may be central to the article and absent from the questionnaire. For example, the legislative questions in Article 42 do not measure the new consultation requirement. This is why the site gives a question its own percentage and leaves unmeasured provisions without a numerical grade.

## Reproduce the table and figure

From the repository root, verify the published aggregate against the locally installed, hash-pinned CCP file. To export the editorial histogram as a vector SVG and a 2,310-pixel PNG, use the public JSON and Matplotlib. The figure does not need the CCP file. The [release instructions](../../site/README.md#updating-the-peer-comparisons) cover changes to the draft and PR checks.

```sh
python3 scripts/alignment_release.py verify
uv run --with matplotlib scripts/plot-peer-alignment.py --output /tmp/qubit-egyezes
```
