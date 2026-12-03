# Alignment with the peers, measured in both directions

This review replaces `corpus-alignment-2026.md` (October). That file scored 47
features that were all coded as present in the draft, so it could show only
agreement; it also described an earlier text. Here the current draft is coded
on the questionnaire of the Comparative Constitutions Project (CCP), the same
one on which every peer constitution was coded, and compared with each peer
cell by cell. A feature that a peer has and the draft lacks counts exactly as
much as the reverse.

- Draft coding, with the article behind every answer: `draft-ccp-coding-2026-11.csv`
- One row per compared item: `peer-alignment-2026-11.csv`
- Recompute the EU benchmark with `python3 scripts/peer_alignment.py --pool eu --lists --csv research/reviews/peer-alignment-2026-11.csv`. The [full ranked comparison](weighted-alignment-2026-11-22.md) includes the other 24 published country weights.

## Current comparison, 22 November 2026

Article 18(1) now expressly includes disposal of property, changing TRANSFER to yes. The draft also explicitly protects intellectual property generally. The comparison now includes the four substantive options of CCP item 582 (patents, copyrights, trademarks and a general IP reference), previously outside the chosen questionnaire. Only the general reference is coded present in the draft. The downloadable current table has **340 items** and **67.2%** weighted draft agreement with the 26 peers. The median peer has 66.9% and the 2011 Hungarian text 68.0%. On the original 336 items, the revised draft also rounds to 67.2%. Earlier dated results use the earlier wording and questionnaire. The score measures shared codings. [Ranked peer reading](ranked-peer-reading-2026-11-21.md)

## November 19 results

Across 336 scored items, weighted agreement with the 26 EU peers is 67.4%.
The median peer agrees with the other 25 on 66.7% (range 62.5–70.7%).
The draft includes 75 features absent from the weighted majority and omits 19
that the majority includes.

The 18 November report gave 67.7%, 77 and 17 respectively. Its calculations
counted some inapplicable answers as absences. With the corrected calculation,
the 18 November text scores 67.5%. The change in today's text that affects
this questionnaire is the mention of jury service in Article 2(4).

## What was compared

The comparison uses the 2023 CCP Characteristics v5 row for each of the 26
other EU member states, weighted as in `country-weights.md`. Each yes/no
question and each single-answer question contributes one item. Each substantive
option on a multiple-answer question is scored separately if it appears in
the draft or in the comparison data. The 336 items come from 226 questions.
A country contributes to a pairwise comparison only where both answers can
be scored. In the wide CCP file, a skipped multiple-answer question can carry
99 in every option column. This occurs in 70 question–country combinations
across the 26 peers and Hungary. Each option enters the comparison only where
its cell contains an observed zero or one and the question was not skipped.
An explicit “not specified” response still counts as absence of the named
options. A peer with no jointly observed item in a block contributes no
weight to that block's comparison.

The 18 November changes mean that treaty review, mandate loss, interpretation, silence and child employment
have explicit constitutional text. Treaty review also changes the Court's
list of powers. CCP v5 codes sociocultural autonomy for domestic communities
as “other” (SELFDET, 96). Article 5(5) now fits that definition. This analysis
uses the same binary questionnaire for all benchmarks and omits this item
from each. The narrower radio question still scores zero because Article 14
covers media of all kinds. State operation of media is outside this selected
questionnaire.

Article 2(4) permits ordinary law to provide for selection by lot for jury
service. CCP v5 question 509 (JURY) instructs coders to answer yes when a
constitution mentions jury service without distinguishing civil and criminal
trials. The draft therefore scores 1. It leaves the decision to establish
juries to legislation. The weighted share answering yes is 35% among the 23
peers with a binary answer. Civilian participation in indictment is a different
question.

## Two benchmarks from the same data

| Weighted mean agreement with the 26 peers | All peers | Top ten |
|---|---:|---:|
| Draft | 67.4% | 65.3% |
| 2011 Fundamental Law | 68.0% | 66.3% |
| A peer with the other 25 (median; range) | 66.7% (62.5–70.7) | |

| Answer equals the weighted majority answer | |
|---|---:|
| Draft | 70.5% |
| 2011 Fundamental Law | 75.7% |
| A peer against the rest (median; range) | 75.3% (68.0–83.2) |

Both Hungarian texts fall within the range of the peers. The similarity of
the two scores illustrates how little the presence of an institution tells us
about its independence, appointments or practical operation.

## By block

| Block | Items | Draft | 2011 text | Median peer with the others |
|---|---:|---:|---:|---:|
| General and amendment | 36 | 70.0% | 66.2% | 67.0% |
| Executive | 53 | 68.5% | 72.5% | 69.4% |
| Emergency | 11 | 63.0% | 48.1% | 58.5% |
| Legislature | 21 | 76.2% | 74.5% | 68.6% |
| Courts and review | 57 | 66.7% | 69.6% | 67.2% |
| Territory, parties, elections | 19 | 72.5% | 75.1% | 75.8% |
| Independent bodies, international law | 18 | 74.4% | 67.5% | 75.1% |
| Duties and criminal procedure | 29 | 62.1% | 57.8% | 62.4% |
| Citizenship and rights | 92 | 62.9% | 66.1% | 64.6% |

The legislative block has the widest gap between the draft and the median
peer (7.6 percentage points). The emergency block has the largest difference
between the two Hungarian texts (14.9 percentage points). Ireland and Italy
have no scorable answers in that block. The executive total includes both
scored options on confirmation of the prosecutor general.

## Peer by peer

| Rank | Peer | Draft | 2011 text | The peer with the other peers | Items shared with the draft |
|---:|---|---:|---:|---:|---:|
| 1 | IE | 52.2% | 55.9% | 62.5% | 278 |
| 2 | MT | 66.4% | 65.1% | 65.9% | 304 |
| 3 | AT | 59.7% | 63.3% | 65.2% | 293 |
| 4 | DE | 67.6% | 73.6% | 66.7% | 290 |
| 5 | LU | 60.3% | 60.6% | 68.4% | 277 |
| 6 | FI | 69.8% | 71.9% | 70.7% | 291 |
| 7 | SI | 79.6% | 75.8% | 69.3% | 313 |
| 8 | SK | 77.7% | 76.7% | 69.3% | 319 |
| 9 | SE | 64.8% | 66.4% | 67.5% | 273 |
| 10 | DK | 56.2% | 54.3% | 65.3% | 267 |
| 11 | GR | 68.6% | 69.0% | 66.3% | 303 |
| 12 | ES | 63.8% | 65.2% | 64.6% | 290 |
| 13 | PT | 72.9% | 73.4% | 64.7% | 310 |
| 14 | PL | 76.3% | 76.3% | 68.5% | 317 |
| 15 | NL | 57.2% | 57.6% | 66.7% | 283 |
| 16 | LT | 77.9% | 76.2% | 69.5% | 317 |
| 17 | EE | 72.2% | 72.9% | 67.7% | 291 |
| 18 | CZ | 71.9% | 70.8% | 68.6% | 303 |
| 19 | LV | 68.2% | 67.0% | 70.1% | 308 |
| 20 | CY | 64.4% | 66.2% | 66.4% | 309 |
| 21 | HR | 77.5% | 79.5% | 68.1% | 316 |
| 22 | RO | 72.3% | 71.8% | 66.3% | 310 |
| 23 | FR | 54.9% | 57.0% | 62.7% | 297 |
| 24 | IT | 69.1% | 69.8% | 66.2% | 288 |
| 25 | BG | 76.1% | 74.3% | 68.0% | 314 |
| 26 | BE | 57.8% | 58.8% | 63.8% | 263 |

Slovenia and Croatia are among the closest peers on the questionnaire.
Shorter constitutional texts, including Denmark's and Ireland's, leave more
features outside the written constitution. Below are counts of differing
binary items, including the options on multiple-answer questions.

| Top-ten peer | Only the draft has it | Only the peer has it |
|---|---:|---:|
| IE | 91 | 34 |
| MT | 77 | 17 |
| AT | 90 | 17 |
| DE | 58 | 27 |
| LU | 91 | 9 |
| FI | 67 | 15 |
| SI | 39 | 20 |
| SK | 43 | 22 |
| SE | 74 | 14 |
| DK | 98 | 11 |

Across the top ten, the draft alone has a feature in 728 comparisons and the peer alone in 186. Source-by-source comparisons are in the [source review](source-resolution-2026-11.md).

## What peers have and the draft lacks

Nine items meet the threshold. At least 13 peers must give a scorable answer.
A binary feature qualifies if at least 50% of the answering peers by weight,
or at least 60% of the answering top ten by weight, have it. Percentages in
the table are rounded after applying these thresholds.

| Feature (CCP item) | Weighted peers with it | Answering peers | Weighted top ten | Treatment in the draft |
|---|---:|---:|---:|---|
| The head of state formally dismisses ministers (`cabdiss_1`) and appoints them (`cabappr_1`) | 70%, 50% | 26 | 70%, 50% | The Prime Minister appoints and dismisses under 55(3). The owner confirmed the Swedish approach on 18 November. |
| A deputy head of government (`depexec`) | 59% | 26 | 60% | A law designates the acting minister under 54(5). |
| Decree power of the head of state (`hosdec`) or head of government (`hogdec`) | 70%, 56% | 21, 18 | 66%, 67% | The Government issues regulations under 58(3). |
| The first or sole chamber nominates constitutional judges (`connom_4`) | 59% | 20 | 50% | Article 67 separates nomination by a judge-majority body from election by the Assembly. |
| The Constitutional Court supervises elections (`conpow_1`) | 55% | 20 | 50% | Article 76 assigns electoral administration to the independent National Election Commission. The Court's power over early application of changes to electoral rules is narrower than general supervision. |
| Ownership of natural resources (`resrce`) | 50% | 26 | 51% | Left to law. |
| Radio or television named (`radio`) | 51% | 26 | 50% | Article 14(4) protects pluralism across media and permits public-service media. |

### Decisions on the seven candidates of 17 November

The owner accepted five proposals. Articles 68(3) and 51(2)(d) now allow
treaty review before consent, Article 5(5) protects the rights of nationalities,
Article 39(5)–(6) governs incompatibilities and loss of a seat, Article 20(2)
protects silence and interpretation, and Article 30(4) limits child employment.
The owner left border changes and extradition of citizens outside this revision.
For the peer provisions and Hungarian cases behind these decisions, see the
[18 November decision log](../DECISIONS.md#2026-11-18--owner-rulings-on-the-november-comparison-media-and-ministers)
and the [17 November comparison before the revisions](https://github.com/laszlosandor/a-mi-alkotmanyunk/blob/728df44/research/reviews/peer-alignment-2026-11.md).

## What the draft has and few peers do

Seventeen items are present in the draft and in at most a quarter of the answering peers by weight. At least 13 peers have a scorable answer on each.

| Feature | Peers | Article | Basis |
|---|---:|---|---|
| The Constitutional Court reviews states of emergency | 10% | 90 | Hungarian experience, 2020–2022; France 16 and Slovakia 129(6) |
| The Prosecutor General is nominated by the judicial council and confirmed by the Assembly | 10% | 64(3) | Bulgaria 129; Hungarian experience |
| The Government may initiate a referendum | 9% | 77(1) | Hungarian baseline |
| No detention for debt | 8% | 10(4) | Protocol 4 to the European Convention; Slovakia 17(2), Estonia 20 |
| Age and sexual orientation among the grounds of discrimination | 8% | 8(2) | EU Charter 21 |
| A nominating body proposes the constitutional judges; the Assembly elects | 15–20% | 67 | Owner decision of 10 November; partial anchors in Italy 135, Lithuania 103, Bulgaria 147 |
| The preamble names the dictatorships of the past | 12% | Preamble | Hungarian baseline |
| Limits on campaign money | 12% | 16(5) | Portugal 51(6), Poland 11(2); Hungarian experience |
| A media regulator named in the text | 16% | 86(1) | Portugal 39, Greece 15, Malta 118; Hungarian baseline |
| Dissenting opinions of the Constitutional Court are published | 16% | 70(3) | Spain 164; Hungarian practice |
| Property and birth among the grounds of discrimination | 18–23% | 8(2) | European Convention 14 |
| Consumer protection | 19% | 19(3) | Hungarian baseline; Lithuania 46, Poland 76 |
| Merit recruitment of civil servants | 23% | 59(2) | Germany 33(2), Sweden IG 12:5, Finland 125, Poland 153 |

Nothing on this list is new to European constitutions; each has an anchor or
rests on Hungarian experience. The source reading lists separately the six
provisions for which no peer text was found.

## Limits

- **The draft was coded by a language model, not by CCP coders.** The risk is
  leniency. Every answer cites an article so that it can be checked, and
  doubtful cases were coded no (housing, standard of living, a quota for
  nationalities, market economy). One answer was changed after the first run:
  Article 11(2) regulates searches, which CCP counts as regulating evidence.
- **Peer rows are CCP's.** 17 of the 26 are carried forward from earlier
  coding. Luxembourg's row may predate its 2023 constitution. Some answers are
  doubtful on their face: the 2011 Fundamental Law is coded as having no
  judicial council.
- **Presence is not strength.** "Has an ombudsman" is the same answer for an
  office elected by a simple majority and for one elected by two-thirds.
- **Many items are answered by few peers.** The headline uses every item. The
  difference lists use only items that at least 13 peers answer.
- **Weights rank countries.** The project’s geographic, institutional and cultural weights are documented in `research/country-weights.md`.

## November 20 check

The ten revised articles retain the same scored answers. Rerunning the comparison gives 67.4% on 336 items. The source note for the evidence question now identifies the judicial order in Article 11(3). The [round review](consistency-2026-11-20.md) also compares text lengths and checks safeguards that these questions do not distinguish.
