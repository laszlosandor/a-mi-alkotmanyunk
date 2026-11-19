# Alignment with the peers, measured in both directions (18 November 2026)

This review replaces `corpus-alignment-2026.md` (October). That file scored 47
features that were all coded as present in the draft, so it could show only
agreement; it also described an earlier text. Here the current draft is coded
on the questionnaire of the Comparative Constitutions Project (CCP), the same
one on which every peer constitution was coded, and compared with each peer
cell by cell. A feature that a peer has and the draft lacks counts exactly as
much as the reverse.

- Draft coding, with the article behind every answer: `draft-ccp-coding-2026-11.csv`
- One row per compared item: `peer-alignment-2026-11.csv`
- Recompute: `python3 scripts/peer_alignment.py --lists --csv research/reviews/peer-alignment-2026-11.csv`

## November 18 results

Across 336 scored items, weighted agreement with the 26 EU peers is 67.7%.
The median peer agrees with the other 25 on 67.9% (range 63.8–71.5%).
The draft includes 77 features absent from the weighted majority and omits 17
that the majority includes. On 17 November the figures were 68.0%, 72 and 18.

## What was compared

The comparison uses the 2023 CCP Characteristics v5 row for each of the 26
other EU member states, weighted as in `country-weights.md`. Each yes/no
question and each single-answer question contributes one item. Each substantive
option on a multiple-answer question is scored separately if it appears in
the draft or in the comparison data. The 336 items come from 226 questions.
A country contributes to a pairwise comparison only where both answers can
be scored.

Treaty review, mandate loss, interpretation, silence and child employment now
have explicit constitutional text. Treaty review also changes the Court's
list of powers. CCP v5 codes sociocultural autonomy for domestic communities
as “other” (SELFDET, 96). Article 5(5) now fits that definition. This analysis
uses the same binary questionnaire for all benchmarks and omits this item
from each. The narrower radio question still scores zero because Article 14
covers media of all kinds. State operation of media is outside this selected
questionnaire. The two coding files linked above contain the current values.

## Two benchmarks from the same data

| Weighted mean agreement with the 26 peers | All peers | Top ten |
|---|---:|---:|
| Draft | 67.7% | 65.5% |
| 2011 Fundamental Law | 68.3% | 66.6% |
| A peer with the other 25 (median; range) | 67.9% (63.8–71.5) | |

| Answer equals the weighted majority answer | |
|---|---:|
| Draft | 70.5% |
| 2011 Fundamental Law | 75.4% |
| A peer against the rest (median; range) | 75.1% (68.6–83.3) |

Both Hungarian texts fall within the range of the peers. The similarity of
the two scores illustrates how little the presence of an institution tells us
about its independence, appointments or practical operation.

## By block

| Block | Items | Draft | 2011 text | Median peer with the others |
|---|---:|---:|---:|---:|
| General and amendment | 36 | 70.0% | 66.2% | 67.0% |
| Executive | 52 | 70.4% | 74.5% | 71.7% |
| Emergency | 11 | 68.3% | 50.4% | 68.7% |
| Legislature | 21 | 76.2% | 74.5% | 68.6% |
| Courts and review | 57 | 67.2% | 71.6% | 69.5% |
| Territory, parties, elections | 19 | 73.2% | 74.7% | 76.7% |
| Independent bodies, international law | 18 | 74.4% | 67.5% | 75.1% |
| Duties and criminal procedure | 29 | 63.1% | 57.8% | 62.4% |
| Citizenship and rights | 92 | 62.9% | 66.1% | 64.6% |

No block is more than four points from the median peer. The largest gain over
the 2011 text is in the emergency chapter, where the Fundamental Law is the
outlier and the draft is not.

## Peer by peer

| Rank | Peer | Draft | 2011 text | The peer with the other peers |
|---:|---|---:|---:|---:|
| 1 | IE | 52.3% | 56.4% | 63.9% |
| 2 | MT | 66.8% | 64.8% | 66.6% |
| 3 | AT | 59.5% | 62.6% | 66.1% |
| 4 | DE | 68.0% | 73.6% | 67.7% |
| 5 | LU | 61.3% | 61.7% | 70.0% |
| 6 | FI | 69.6% | 72.3% | 71.5% |
| 7 | SI | 79.6% | 75.8% | 69.8% |
| 8 | SK | 78.1% | 76.7% | 69.8% |
| 9 | SE | 64.6% | 66.1% | 68.7% |
| 10 | DK | 57.0% | 57.2% | 67.7% |
| 11 | GR | 68.3% | 69.0% | 66.4% |
| 12 | ES | 64.4% | 66.8% | 66.4% |
| 13 | PT | 73.0% | 74.2% | 65.8% |
| 14 | PL | 76.7% | 76.3% | 69.2% |
| 15 | NL | 57.9% | 58.6% | 68.1% |
| 16 | LT | 78.2% | 76.2% | 69.4% |
| 17 | EE | 71.9% | 73.2% | 68.9% |
| 18 | CZ | 72.4% | 71.7% | 69.4% |
| 19 | LV | 68.6% | 67.1% | 70.9% |
| 20 | CY | 64.8% | 65.9% | 67.2% |
| 21 | HR | 77.8% | 79.5% | 68.5% |
| 22 | RO | 73.0% | 72.6% | 67.5% |
| 23 | FR | 56.2% | 58.4% | 63.8% |
| 24 | IT | 68.8% | 68.7% | 67.2% |
| 25 | BG | 75.8% | 74.3% | 68.1% |
| 26 | BE | 58.5% | 59.1% | 66.6% |

Slovenia and Croatia are among the closest peers on the questionnaire.
Shorter constitutional texts, including Denmark's and Ireland's, leave more
features outside the written constitution. Below are counts of differing
binary items, including the options on multiple-answer questions.

| Top-ten peer | Only the draft has it | Only the peer has it |
|---|---:|---:|
| IE | 101 | 35 |
| MT | 78 | 17 |
| AT | 96 | 18 |
| DE | 59 | 27 |
| LU | 97 | 9 |
| FI | 72 | 15 |
| SI | 39 | 20 |
| SK | 42 | 22 |
| SE | 83 | 14 |
| DK | 111 | 12 |

Across the top ten, the draft alone has a feature in 778 comparisons and the peer alone in 189. Source-by-source comparisons are in the [source review](source-resolution-2026-11.md).

## What peers have and the draft lacks

The mechanical list is short. Only items that at least 13 peers answer are
listed; a feature qualifies if most weighted peers, or at least six of the top
ten, have it.

| Feature (CCP item) | Peers with it | Top ten | Draft | Assessment |
|---|---:|---:|---|---|
| The head of state formally dismisses ministers (`cabdiss_1`) and appoints them (`cabappr_1`) | 70% and 50% | 7 and 5 | The Prime Minister appoints and dismisses (55(3)) | Deliberate. Sweden IG 6:1 is the anchor; the choice removes a presidential veto over the cabinet. The owner confirmed this on 18 November. |
| A deputy head of government (`depexec`) | 59% | 6 | A law designates the acting Minister (54(5)) | No change. The function is covered. |
| Decree power of the head of state or of government (`hosdec`, `hogdec`) | 70%, 56% | 4 and 4 answering | Regulations are issued by the Government (58(3)) | No change. The draft's rule is the stricter one. |
| Tax and finance bills as a special class (`specleg_3`, `specleg_4`) | 42%, 38% | 6 and 5 | Taxes only by law (79(2)); new spending names its resources (79(3)); excluded from referendum (77(3)) | No change. |
| Ownership of natural resources (`resrce`) | 50% | 5 | Silent | Left to law. Not a likely failure. |
| Radio or television named (`radio`) | 51% | 5 | Pluralism across media and optional public-service media (14(4)) | Media-neutral wording. |

### Decisions on the seven candidates of 17 November

The owner accepted five proposals. Articles 68(3) and 51(2)(d) now allow
treaty review before consent, Article 5(5) protects the rights of nationalities,
Article 39(5)–(6) governs incompatibilities and loss of a seat, Article 20(2)
protects silence and interpretation, and Article 30(4) limits child employment.
The owner left border changes and extradition of citizens outside this revision.
For the peer provisions and Hungarian cases behind these decisions, see the
[18 November decision log](../DECISIONS.md#2026-11-18--owner-rulings-on-the-november-comparison-media-and-ministers)
and the [17 November comparison before the revisions](https://github.com/laszlosandor/a-mi-alkotmanyunk/blob/40b8020/research/reviews/peer-alignment-2026-11.md).

## What the draft has and few peers do

Items that at most a quarter of the weighted peers have.

| Feature | Peers | Article | Basis |
|---|---:|---|---|
| The Constitutional Court reviews states of emergency | 7% | 90 | Hungarian experience, 2020–2022; France 16 and Slovakia 129(6) |
| The Prosecutor General is nominated by the judicial council and confirmed by the Assembly | 7% | 64(3) | Bulgaria 129; Hungarian experience |
| The Government may initiate a referendum | 7% | 77(1) | Hungarian baseline |
| No detention for debt | 8% | 10(4) | Protocol 4 to the European Convention; Slovakia 17(2), Estonia 20 |
| Age and sexual orientation among the grounds of discrimination | 8% | 8(2) | EU Charter 21 |
| A nominating body proposes the constitutional judges; the Assembly elects | 11–15% | 67 | Owner decision of 10 November; partial anchors in Italy 135, Lithuania 103, Bulgaria 147 |
| The preamble names the dictatorships of the past | 12% | Preamble | Hungarian baseline |
| Limits on campaign money | 12% | 16(5) | Portugal 51(6), Poland 11(2); Hungarian experience |
| A media regulator named in the text | 16% | 86(1) | Portugal 39, Greece 15, Malta 118; Hungarian baseline |
| Dissenting opinions of the Constitutional Court are published | 16% | 70(3) | Spain 164; Hungarian practice |
| Property and birth among the grounds of discrimination | 18–23% | 8(2) | European Convention 14 |
| Consumer protection | 19% | 19(3) | Hungarian baseline; Lithuania 46, Poland 76 |
| Incapacity as a ground for ending the President's term | 23% | 52(4) | Ireland 12.3, Poland 131 |
| Natural disaster as a separate emergency | 23% | 88(1) | Poland 232; Hungarian baseline |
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
- **Weights rank countries, not texts.** See the note under the peer table.
