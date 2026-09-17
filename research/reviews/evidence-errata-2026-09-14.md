# Evidence errata — 14–15 September 2026

Focused reproduction completed 15 September 2026. This register corrects the completed research protocol while preserving dated topic dossiers, old article numbering and decision history. Current article numbers are used unless a historical reference is identified. It does not repeat the comparative literature review or certify all causal or durability claims.

## 1. Pinned data and actual universes

| Input | Verified fact |
|---|---|
| Characteristics | CCP Characteristics of National Constitutions v5.0; local codebook dated 10 November 2025; observations through 2023. **21,735 data rows** (21,736 lines including header), 2,030 columns. |
| CSV SHA-256 | `11a3e203676edae97dbaa54d6d8008fb80fac95cd3149c59d587953013958ccf` |
| Characteristics codebook SHA-256 | `87e29569cad08eb153eae9a412aad6adfa60e15ea8cba7e1d73f85c8fb2d3955` |
| Chronology | Local v6 CSV absent; no new chronology reproduction or provision-survival certification performed. Restore privately before those claims are reused as freshly checked evidence. |
| Historical filter | `c_inforce=1`, latest year per `cowcode`: 215 terminal polity rows; keeping terminal years ≥1990 yields 200. |
| Dated reference-year filter | 197 terminal in-force CCP polity records have year 2023. This is a dataset universe, not an asserted UN-membership census or September 2026 legal census. |
| Peer filter | 26 explicitly named EU peers other than Hungary, all with 2023 records; total editorial weight 16.537. The [peer crosswalk](../country-weights-extract.csv) records CCP names, identifiers and scores. |

The three post-1990 historical rows outside the 2023 cross-section are:

| CCP identifier | Polity | Terminal year | Treatment |
|---:|---|---:|---|
|265|German Democratic Republic|1990|Retained only when reproducing the old 200-row pool; excluded from 2023 pool.|
|680|Yemen People’s Republic|1990|Same.|
|315|Czechoslovakia|1992|Same.|

The earlier audit and election dossier noticed only the GDR; South Yemen and Czechoslovakia must also be disclosed. The 197-row CCP pool includes disputed polities and follows the codebook’s state-universe conventions. No new global prevalence percentage is asserted here; future global claims require an explicit membership crosswalk for their stated population. These exclusions do **not** change the named EU-peer results below.

There are two rows for Serbia 2006 associated with distinct constitutional-system identifiers. This historical duplicate does not affect any terminal observation used here. The verifier rejects duplicate terminal polity-year observations rather than silently choosing one.

**Coding coverage matters:** 17/26 EU-peer rows have `CODING_IMPUTED=1` and `CODING_AVAILABLE=0`, accounting for weight 10.813/16.537; nine have direct coding available and no imputation. A 2023 observation can therefore carry coding from another event. Reproducing a CCP cell is not verification of the corresponding constitutional text as amended in 2023, still less 2026. German twelve-year court terms entrenched in 2024 are an example of a subsequent change outside this snapshot.

## 2. Reproduced decision-relevant percentages

Whole-peer rates include all 26 peers in their denominators. Weighted percentages use editorial scores; counts remain unweighted. The old rounded claims are reproduced exactly under ordinary rounding, with no discretionary 3-percentage-point or 1.5-point tolerance.

| Feature / code | Count / pool | Weight numerator / denominator | Derived% | Published rounding |
|---|---|---|---:|---:|
| Voting age 18 (`votemin=1`) | 19/26 EU-26 | 12.083/16.537 | 73.0665 | 73% |
| Limited immunity (`immunity=2`) | 26/26 EU-26 | 16.537/16.537 | 100.0000 | 100% |
| Four-year legislative term (`lhterm=4`) | 18/26 EU-26 | 11.488/16.537 | 69.4685 | 69% |
| Electoral commission (`oversght=1`) | 5/26 EU-26 | 3.385/16.537 | 20.4693 | 20% |
| 12-year CC term (whole peer pool) (`conterm=12`) | 1/26 EU-26 | 0.671/16.537 | 4.0576 | 4.1% |
| 12-year CC term (CC states) (`conterm=12`) | 1/20 EU-CC | 0.671/12.513 | 5.3624 | 5.4% |
| Emergency regime (`em=1`) | 21/26 EU-26 | 13.314/16.537 | 80.5104 | 81% |
| Eternity clause (`unamend=1`) | 10/26 EU-26 | 6.109/16.537 | 36.9414 | 37% |
| Two-thirds amendment threshold (`amndapct=3`) | 13/26 EU-26 | 8.187/16.537 | 49.5072 | 50% |
| Referendum mechanism (`referen=1`) | 22/26 EU-26 | 14.055/16.537 | 84.9912 | 85% |
| Environment clause (`env=1`) | 23/26 EU-26 | 14.534/16.537 | 87.8878 | 88% |

**The 12-year-term issue is a denominator error in the old verifier, not a false 5.4% in the judiciary dossier.** The dossier expressly used 20 EU constitutional-court states: 0.671/12.513=5.3624%. Across all 26 peers the same numerator is 4.0576%. The updated verifier checks both 4.1% and 5.4% with labelled pools. Do not “correct” the historical conditional figure to 4.1% without changing its denominator. Neither figure counts statutory twelve-year terms or proves the chosen design effective.

Conditional eligibility: `VOTEMIN` is asked when `VOTERES=1` (all 26 here); `CONTERM` when a constitutional court is coded (20); `AMNDAPCT` when `AMNDAMAJ=1` (21, weight 13.025). The amendment rate above deliberately remains the historical share of the whole peer pool, not the conditional 21-state rate.

## 3. Missing, residual and negative codes

The verifier prints each selected variable’s full code counts and weights (`--json` for machine-readable output). None of the ten selected EU columns has a missing numeric cell, but several have residual or unspecified codes. These must not be treated as explicit absence:

| Variable | Material distribution beyond the numerator |
|---|---|
|VOTEMIN|Two adult/majority responses (4), two left-to-law (90), one other (96), two unspecified (98).|
|LHTERM|Five five-year terms, one seven-year constitutional maximum, one left-to-law (90), one unspecified (98).|
|OVERSGHT|19 code 4 “neither” dedicated electoral commission/court; two “other”(96). “Neither” is 71.5366% EU-weighted, not evidence that 71.5% lack election administration or explicitly leave it to law.|
|CONTERM|Four 0 unspecified; six 99 inapplicable outside the CC-state pool; three 100 no fixed term/life; remaining values are coded term lengths.|
|EM|Three explicit no (2), two other (96).|
|AMNDAPCT|Two absolute-majority (1), four three-fifths (2), two other (96), five inapplicable (99).|
|REFEREN|Three explicit no (2), one other (96). The code does not by itself identify a citizen-triggered referendum.|
|IMMUNITY,UNAMEND,ENV|The selected EU observations have only substantive answer codes; consult each variable’s definition rather than treating a shared numeric value as a shared meaning.|

For allowed variables 90=explicitly left to non-constitutional law, 96=other, 97=undetermined, 98=unspecified, 99=inapplicable; numeric term variables have their own definitions. Constitutional silence does not establish institutional absence. The election dossier’s “zero repeals/net+29” remains a historical longitudinal claim, not reverified by this cross-sectional run.

## 4. Meta-science and ranking corrections

PLAN §5 e previously treated rates from four different studies as independent stages and multiplied them into a synthetic probability below 20%. That inference is withdrawn. The optimistic arithmetic would be about 22.2%, but a corrected product would still have no valid probabilistic interpretation. The universal “halve the effect” rule is also withdrawn. Use study-specific uncertainty, replication estimates and sensitivity to plausible smaller/null/opposite effects; do not relabel a hypothetical discount a replication estimate.

A targeted text search of `research/topics/`, `DECISIONS.md` and both HANDOFF files for probability, halving, effect-halving and replication-adjusted rules found no explicit application that changes a recorded constitutional choice. This is a limited dependency check, not proof that the earlier rule never influenced drafting. Reopen a decision if its actual rationale relies on one of these unsupported operations; no wholesale research rerun is justified by the search result.

Country weights represent editorial consultation priorities. Cultural/religious distance, GDP, enactment year and the EU multiplier do not measure constitutional efficacy. The 26-row extract is now generated from the recorded table and checked in ordinary verifier runs; it no longer duplicates weights in a separate hardcoded dictionary or silently overwrites the file. Sensitivity of the original 174-entry ranking has not been demonstrated. A topic-specific mechanism can justify departing from country order; citation counts are not weighted votes for national systems.

## 5. Source provenance and effects on the draft

See the [source register](source-provenance-register-2026-09-14.md) and its 234-entry CSV. Priority repairs are Article 17’s unrelated no-extradition rationale and Article 76’s false commission/boundary attributions. Additional pinpoint repairs and unresolved material assertions are separately listed. The maintained article metadata, generated SOURCES and site links must carry these corrections; dated research dossiers remain identifiable through this errata.

Public scope claims should distinguish 174 reportedly scored entries, 50 tabulated ranking entries, 26 explicitly weighted EU peers, 37 topic files and the actual cited-source inventory. None of these counts establishes that “more than fifty constitutions were read in full,” that the resulting text is scientifically optimal, or that all institutional thresholds are empirically validated.

## 6. Verification and limits

Run `python3 scripts/verify-pass2-claims.py` with the restricted CSV available. It verifies the pinned hash, extracts the 26 peer scores from the table, checks the public crosswalk, checks terminal membership, reproduces eleven labelled rates for ten distinct claims, and reports coding coverage/distributions. `--write-extract` deliberately regenerates the crosswalk; `--json` changes only output format. Ordinary runs are read-only. The September verification passed all eleven checks. Focused mutation checks also passed: swapping the 4.1%/5.4% denominators fails; changing Slovakia’s coded 12-year term fails both rates; the six inapplicable 99 responses remain separately reported. All 234 inventory identifiers are unique and every dossier pointer resolves.

The broader completed research, causal papers, imputed events and survival counts were not re-researched. Current legal sourcing was retrieved only for material attribution defects and version ambiguity. No restricted CSV/PDF has been copied into a public artifact, and no general global-membership or current-institution census is claimed.
