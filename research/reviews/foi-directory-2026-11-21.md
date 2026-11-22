# What the KiMitTud directory tells us about the right to know

The directory points to a missing safeguard in Article 14(5). An authority can have a company perform a public task and charge users directly. Its operating records can then sit outside government and concern little or no public expenditure. The revised text follows the public task and the records, including records held on an authority's behalf. A court can order disclosure after an unlawful refusal or delay. This works across changes of contractor, financing and institutional name. [KiMitTud directory](https://kimittud.hu/body/list/all) · [Hungarian FOI Act, §§26–27 and 31](https://njt.jog.gov.hu/jogszabaly/2011-112-00-00)

The initial 2023 CCP screen codes access to information (INFOACC) positively for 11 of the 26 EU peers, negatively for 12, and as other for three. It does not identify which private holders owe disclosure or who can enforce it. Polish Article 61 and the Hungarian statute answer those questions more directly.

## What was actually counted

The [CSV export](https://kimittud.hu/body/all-authorities.csv) returned HTTP 406 and an empty response, including when requested as CSV. We read the operator's paginated directory on 22 November 2026. All **57** pages displayed the same total. The first 56 yielded 100 entries each and the last 40. The 5,640 body profile links were distinct. The counts below use the institutional tags on each listing. The contact-status flag, and stray protocol strings, carry no institutional meaning. No contact details were needed.

| Group of directory tags | Records with at least one tag in the group |
|---|---:|
| Municipalities | 2,863 |
| Education, culture and research | 615 |
| Companies and public-asset managers | 462 |
| Other public institutions | 322 |
| Law enforcement | 260 |
| Health and social care | 200 |
| Central administration and regulators | 193 |
| Courts and prosecution | 176 |
| Professional chambers | 143 |
| Public services | 127 |
| Foundations, associations and sport | 122 |
| Other named constitutional institutions | 4 |

**Reconciliation.** 4,815 entries carried tags from one group, 332 from several, and 493 had no usable institutional tag. These three numbers sum to 5,640. Counting an entry in each applicable group makes the table columns non-additive. For example, a utility can be both a company and a public-service provider. The directory showed zero posted requests for 2,701 entries. Neither that count nor inclusion on the site establishes legal status, an active organisation, a duty to disclose a particular document, or the volume of requests made through other channels.

**How to repeat the count.** Start at `/body/list/all` and follow the next-page link (`/body?page=N`) until the last page. Deduplicate the profile link within each `body_listing`, then group its `tag--` classes. In table order the tag families were: `önkormányzat`; `oktatás/kultúra/akadémia/kult`; `gazd`; `egyéb`; `rend`; `egészségügy/eüellátó/eü/szociális`; `központi/hatóság/NMHH/GVH/PSZÁF/NAIH/közbesz/EBH/külképviselet`; `bíróság/ügyészség/AB/Alkotmánybíróság`; `kamara`; `közszolg`; `alapítványok/alapítvány/közalapítványok/közalapítvány/sport`; and `OGY/KE/AJB/MNB/ÁSZ`. Strip trailing commas. The operator can subsequently add, retire or retag an entry. A tag such as `sport` says little on its own about the body's legal form.

## Which institutions need constitutional grounding?

| Example and request | Where the obligation belongs |
|---|---|
| A municipal company runs water or transport services for user fees. Someone asks how the public-service tariff was calculated. | Article 14 reaches public-task records held by a private operator. Law defines the task and governs partial disclosure and justified confidentiality. Ordinary legislation or a contract can establish the operator. |
| A foundation, club or company receives public money. A resident asks for the grant agreement, amount and evidence of delivery. | Follow the award and use of public money wherever the relevant public-interest data are held. Article 79 also requires public accounting by the body managing public money. Unrelated donor lists, employee health files and private commercial records retain their protections. |
| A professional chamber decides who may practise. A candidate asks for its public licensing criteria and the reasons in their own case. | Public criteria fall within Article 14. Individual reasons and a hearing belong to Article 23, court access to Article 20, and a lawful restriction on entry to Article 19. A chamber's membership records require a distinct legal ground. |
| A hospital or university holds a public procurement contract, patient files or student files. | The contract can contain public-interest data. An identifiable person's clinical or academic history engages privacy and data protection. Redaction, individual access and applicable secrecy rules belong in law. The public task does not turn every file into a public record. |
| The entry is a ministry, court, prosecutor, elected council, central bank, auditor, ombudsman or electoral authority. | The draft already establishes the main institutions or functions (37–46, 53–59, 60–70, 71–76, 82–86). Access to administrative or financial records and public hearings is compatible with judicial independence, protected deliberations and procedural rules for case files. |
| The entry is a regulator or an organisation with mixed public and private functions. | Protect independence where the function calls for it. Specific market, procurement, media and service bodies can be organised by law within Articles 14, 19, 79 and 86. Article 12(3) requires independent supervision of personal data, as does EU law. Article 85's choice about the form of a specialised commissioner operates within that obligation. |

Hungary's Info Act already extends beyond government offices. Section 26 addresses public duties and specified public services. Section 27 covers information about public assets and public money, including certain contracting parties. In Decision 7/2020 the Constitutional Court identified a legislative omission in effective judicial protection for information sought from a private contracting party. Hungary's declaration under the Tromsø Convention also expressly includes private persons or bodies insofar as they exercise public functions or operate with public funds. Poland's Constitution 61(1) provides the closely ranked constitutional precedent. Its scope and citizenship requirement differ from the draft's right for every person. These authorities explain both the functional coverage and the express remedy. [Hungarian Constitutional Court, 7/2020](https://njt.jog.gov.hu/jogszabaly/2020-7-30-75) · [Hungary's Tromsø declaration](https://njt.jog.gov.hu/jogszabaly/2009-131-00-00) · [Polish Constitution, Article 61](https://www.sejm.gov.pl/prawo/konst/angielski/konse.htm) · [GDPR, Articles 51–52](https://eur-lex.europa.eu/eli/reg/2016/679/oj/eng)

The directory supports a general constitutional rule about access and an enforceable remedy. It supplies no basis for entrenching each listed body or creating a new commission. Ordinary law can set deadlines, copying charges, proactive publication, redaction and responsibility when a contractor holds the only copy. The institutional question that warrants a further look is what happens when a private body makes a binding decision about a person. Finland §124 reaches that broader question of delegation. [Further peer findings](ranked-peer-reading-2026-11-21.md)
