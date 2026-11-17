# Alignment with the peers, measured in both directions (17 November 2026)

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

## Result in four sentences

On 337 items the draft agrees with the weighted EU peers 68.0 per cent of the
time. The median peer agrees with the other 25 peers 67.9 per cent of the time,
and the range among peers is 63.7 to 71.5, so the draft is as typical of the
group as its middle member: 13 of the 26 peers are less typical. Where the
draft departs from the majority answer, it does so 72 times by having something
most peers lack and 18 times by lacking something most peers have. Against the
ten highest-ranked peers the same asymmetry is 747 to 209.

## What was compared

| | |
|---|---|
| Peers | The 26 EU members, weighted as in `country-weights.md` |
| Peer data | CCP Characteristics v5, the 2023 row of each country |
| Questions | 190 yes/no questions that at least one peer answers yes, 18 single-answer questions (how the head of state is chosen, term lengths, amendment majority), 25 multiple-answer questions (who may challenge a law, who proposes an amendment, grounds of equality) |
| Items | 337, after each option of a multiple-answer question becomes its own yes/no item and options nobody has are dropped |
| Draft | Coded by hand from the text of 17 November 2026; six questions that cannot apply (second chamber, indigenous groups) are left out |

## Two benchmarks from the same data

| Weighted mean agreement with the 26 peers | All peers | Top ten |
|---|---:|---:|
| Draft | 68.0% | 66.0% |
| 2011 Fundamental Law | 68.3% | 66.6% |
| A peer with the other 25 (median; range) | 67.9% (63.7–71.5) | |

| Answer equals the weighted majority answer | |
|---|---:|
| Draft | 71.8% |
| 2011 Fundamental Law | 75.4% |
| A peer against the rest (median; range) | 75.1% (68.4–83.4) |

The draft is inside the peers' own spread on both measures: at the median on
the first, in the lower third on the second. The second is lower because the
draft says yes more often than the majority does.

The Fundamental Law of 2011 scores the same as the draft. This is the most
important limit of the exercise. A count of features cannot see what went wrong
in Hungary after 2010: the same offices and rights are listed in a text that
allowed one majority to fill every office. Alignment of this kind is a
necessary check that the draft is not eccentric. It is no evidence that the
safeguards work.

## By block

| Block | Items | Draft | 2011 text | Median peer with the others |
|---|---:|---:|---:|---:|
| General provisions and amendment | 36 | 70.0% | 66.2% | 67.0% |
| Executive | 52 | 70.4% | 74.5% | 71.7% |
| Emergency | 11 | 68.3% | 50.4% | 68.7% |
| Legislature | 21 | 76.3% | 74.5% | 68.6% |
| Courts and constitutional review | 57 | 68.0% | 71.6% | 69.5% |
| Territory, parties, elections | 19 | 73.2% | 74.7% | 76.7% |
| Independent bodies, international law | 18 | 71.6% | 67.5% | 75.1% |
| Duties and criminal procedure | 29 | 65.4% | 57.8% | 62.4% |
| Citizenship and rights | 93 | 63.6% | 66.1% | 64.5% |

No block is more than four points from the median peer. The largest gain over
the 2011 text is in the emergency chapter, where the Fundamental Law is the
outlier and the draft is not.

## Peer by peer

| Rank | Peer | Draft | 2011 text | The peer with the other peers |
|---:|---|---:|---:|---:|
| 1 | IE | 53.5% | 56.4% | 63.9% |
| 2 | MT | 65.9% | 64.8% | 66.7% |
| 3 | AT | 60.3% | 62.6% | 66.1% |
| 4 | DE | 69.4% | 73.6% | 67.7% |
| 5 | LU | 62.8% | 61.7% | 70.0% |
| 6 | FI | 70.0% | 72.3% | 71.5% |
| 7 | SI | 79.0% | 75.8% | 69.7% |
| 8 | SK | 76.9% | 76.7% | 69.6% |
| 9 | SE | 65.8% | 66.1% | 68.7% |
| 10 | DK | 58.2% | 57.2% | 67.7% |
| 11 | GR | 68.8% | 69.0% | 66.5% |
| 12 | ES | 65.2% | 66.8% | 66.4% |
| 13 | PT | 73.0% | 74.2% | 65.8% |
| 14 | PL | 76.7% | 76.3% | 69.2% |
| 15 | NL | 59.3% | 58.6% | 68.1% |
| 16 | LT | 76.4% | 76.2% | 69.3% |
| 17 | EE | 71.0% | 73.2% | 68.7% |
| 18 | CZ | 71.8% | 71.7% | 69.4% |
| 19 | LV | 70.3% | 67.1% | 70.9% |
| 20 | CY | 65.2% | 65.9% | 67.2% |
| 21 | HR | 77.6% | 79.5% | 68.5% |
| 22 | RO | 73.1% | 72.6% | 67.5% |
| 23 | FR | 56.7% | 58.4% | 63.7% |
| 24 | IT | 69.1% | 68.7% | 67.2% |
| 25 | BG | 75.2% | 74.3% | 68.1% |
| 26 | BE | 60.3% | 59.1% | 66.6% |

The draft is closest to Slovenia, Croatia, Slovakia, Poland and Lithuania: it
reads as a constitution of the generation written after 1989. It is furthest
from Ireland, France, Denmark, the Netherlands, Austria and Belgium. Those are
the oldest and tersest texts in the pool, and they are also the peers that
agree least with everyone else.

The distance from the top-ranked peers runs almost entirely one way. Counting
yes/no items only:

| Top-ten peer | Only the draft has it | Only the peer has it |
|---|---:|---:|
| IE | 97 | 36 |
| MT | 77 | 21 |
| AT | 92 | 20 |
| DE | 55 | 27 |
| LU | 93 | 9 |
| FI | 69 | 17 |
| SI | 37 | 24 |
| SK | 41 | 27 |
| SE | 79 | 15 |
| DK | 107 | 13 |

Denmark's 1953 text has 13 features the draft lacks and lacks 107 that the
draft has. A low agreement score with Ireland, Denmark or Austria therefore
does not mean the draft ignores them. It means their constitutions are short,
and much of what they protect lives in statute, in the European Convention
(which has constitutional rank in Austria) and in practice. The weighting
ranks countries by how well they are governed, not by how complete their
constitutional text is. Both facts are worth keeping in view when the ranking
is used: for those peers the borrowed wording matters more than the feature
count, and the source reading (`source-resolution-2026-11.md`) is the better
record of what was taken from them.

## What peers have and the draft lacks

The mechanical list is short. Only items that at least 13 peers answer are
listed; a feature qualifies if most weighted peers, or at least six of the top
ten, have it.

| Feature (CCP item) | Peers with it | Top ten | Draft | Assessment |
|---|---:|---:|---|---|
| Treaties can be reviewed for constitutionality (`treatrvw`) | 13 of 13 answering | all answering | Silent; listed on the debate page | **Recommended.** Hungarian law already allows prior review. See candidate 1 below. |
| The head of state formally dismisses ministers (`cabdiss_1`) and appoints them (`cabappr_1`) | 70% and 50% | 7 and 5 | The Prime Minister appoints and dismisses (55(3)) | Deliberate. Sweden IG 6:1 is the anchor; the choice removes a presidential veto over the cabinet. Worth an owner's confirmation, because it departs from the Hungarian baseline as well. |
| Rules on removing a member of parliament or on incompatibility (`remleg`) | 12 of 25 | 5 of 9 | Silent; listed on the debate page | **Recommended.** See candidate 3. |
| A deputy head of government (`depexec`) | 59% | 6 | A law designates the acting Minister (54(5)) | No change. The function is covered. |
| Decree power of the head of state or of government (`hosdec`, `hogdec`) | 70%, 56% | 4 and 4 answering | Regulations are issued by the Government (58(3)) | No change. The draft's rule is the stricter one. |
| Tax and finance bills as a special class (`specleg_3`, `specleg_4`) | 42%, 38% | 6 and 5 | Taxes only by law (79(2)); new spending names its resources (79(3)); excluded from referendum (77(3)) | No change. |
| Ownership of natural resources (`resrce`) | 50% | 5 | Silent | Left to law. Not a likely failure. |
| Radio or television named (`radio`) | 51% | 5 | Public-service broadcasting (14(4)) | Coding artefact. |

CCP's questions are coarse, so the mechanical list was checked against the
full reading of the peer texts done for the source register. That reading adds
four omissions that no CCP item captures cleanly.

### Candidates for the owner's ruling

None of these has been drafted. Each could be placed in an existing article,
so no article would be renumbered.

1. **Review of a treaty before ratification.** Poland 133(2) and 188, Slovenia
   160(2), Slovakia 125a, Czech Republic 87(2), Spain 95(2), France 54,
   Bulgaria 149; Hungarian law already has it. One line in Article 68(1), with
   standing for the President and the Government. Gates: peer anchor met;
   likelihood met (conflicts between treaty and constitution reached the
   Hungarian Constitutional Court more than once).
2. **Rights of the nationalities.** The draft protects their languages (5(2)),
   their participation in the Assembly (38(3)) and allows a commissioner (85).
   It has no sentence on preserving identity and culture, on education in the
   mother tongue, or on self-government. Finland 17(3), Slovenia 64, Slovakia
   34, Austria 8(2), Poland 35, Latvia 114, Lithuania 37 and 45, Croatia 15 and
   Romania 6 have one; so did the 1989 Constitution (68) and so does the 2011
   text (XXIX). This is the only place where the draft falls short of both the
   peers and the Hungarian baseline. A paragraph in Article 5 would close it.
3. **Loss of mandate and incompatibility of members.** Malta 54–55, Finland
   27–28, Slovakia 77, Sweden, Denmark 30 and 33, Germany 41, Austria 141,
   Slovenia 82; Hungarian baseline (1989: 20/A; 2011: 4). A paragraph in
   Article 39, with the decision reviewable by the Constitutional Court.
4. **Two rights of the defence: an interpreter and the right to remain
   silent.** Nine peers each. Both bind Hungary already through Article 6 of
   the European Convention. A clause in Article 20(2).
5. **Limits on the employment of children.** Seven peers, the EU Charter (32),
   and the 2011 text (XVIII). One sentence in Article 30.
6. **Changing the borders only by treaty approved by the Assembly.** Finland
   4, Denmark 19, Luxembourg 6, Slovakia 3, Estonia 122, Lithuania 10. Listed
   on the debate page. Low likelihood.
7. **Extradition of citizens.** Germany 16(2), Finland 9(3), Slovakia 23(4),
   Poland 55, Estonia 36, Latvia 98 forbid it except under a treaty or Union
   law. The draft forbids expulsion (33(3)) and is silent on extradition; the
   source note on Article 6 records that this was left out on purpose.

My recommendation is to take 1, 2 and 3, to consider 4 and 5 as short
additions, and to leave 6 and 7.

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
