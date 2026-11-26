# SKELETON: Proposed Constitution of Hungary

This file is the single source of truth for the structure of the proposed
constitution. The article-prompt generator script reads this file to produce
one drafting prompt per article.

Each article is described by a YAML metadata block followed by a one-paragraph
summary. The metadata block must appear in a fenced code block tagged `yaml`.

The [20 November plan for the next drafting round](reviews/constitutional-depth-2026-11-20.md)
extends the drafting agenda within the existing numbering. The first round
proposed citizenship by birth, redress and naturalisation (33 and 50), expression
and access to information (14), entry into a trade or profession (19),
proportionate criminal penalties (21) and timely parliamentary scrutiny of EU
proposals (94). The November 21 notes led to revisions on private initiative (3),
access to public information (14), property (18) and trade entry (19). The
word budget is illustrative. The article summaries describe the discussion text.

When the skeleton changes, regenerate the article prompts:

```
python scripts/generate-article-prompts.py
```

---

## Preamble

```yaml
id: P
slug: preamble
title: Preamble
part: Preamble
topics: [preamble-and-state-identity]
primary_sources:
  - country: DE
    article: Preamble
    why: dignified civic register; brief; non-essentialist
  - country: PL
    article: Preamble
    why: balances national history with civic universalism
  - country: EE
    article: Preamble
    why: short, lyrical, oriented to future generations
  - country: CZ
    article: Preamble
    why: civic enacting subject ("we, the citizens"); European anchoring
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Acknowledges Hungary's history, culture, and people without ethno-religious
essentialism — including the revolutions of 1848 and 1956 and the democratic
order established in 1989–1990. Affirms commitment to democracy, the rule of
law, human dignity, European cooperation, peace, and stewardship of the natural
and cultural heritage for future generations. Cherishes the bonds with
Hungarians living beyond the borders in the culture-and-language register (no
citizenship or territorial content). Avoids partisan formulations. One page
maximum.

---

## Part I — Foundational Provisions

```yaml
id: 1
slug: state-and-its-form
title: The State and its form
part: I — Foundational Provisions
topics: [preamble-and-state-identity, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 20
    why: parliamentary, democratic, social federal state — minus federalism
  - country: ES
    article: 1
    why: parliamentary monarchy adapted as parliamentary republic
  - country: EE
    article: 1
    why: "short and clear: independent and sovereign democratic republic"
  - country: SK
    article: 1
    why: explicit ideological and religious neutrality clause (PLAN §7 watchlist)
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Establishes Hungary as an independent, democratic, parliamentary republic
founded on the rule of law and on the inviolable dignity of the human person.
The State is not bound to any ideology or to any religion. Affirms the
indivisibility of the State.

```yaml
id: 2
slug: sovereignty
title: Sovereignty and source of authority
part: I — Foundational Provisions
topics: [preamble-and-state-identity, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 20(2)
    why: all state authority emanates from the people
  - country: PL
    article: 4
    why: supreme power vested in the Nation; exercised directly or through representatives
  - country: ES
    article: "125"
    why: "citizens may participate in justice through juries as provided by law"
  - country: GR
    article: "86(4)"
    why: "judges are drawn by lot for the special court trying ministers"
  - country: BE
    article: "Decree of 25 February 2019 on the permanent citizens' dialogue, Art. 3(2)"
    why: "the German-speaking Community uses selection by lot for citizen participation"
    url: "https://www.buergerdialog.be/fileadmin/user_upload/20190225_Buergerdialog-Dekret_DT.pdf"
  - country: HU
    article: "46(2) (1989 Constitution)"
    why: "lay members participate in adjudication as provided by law"
    url: "https://njt.jog.gov.hu/jogszabaly/1949-20-00-00"
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Sovereignty belongs to the People, expressly defined as Hungarian citizens collectively. Sovereignty is exercised directly through referendum under Article 77 and indirectly through elected representatives. No body or person may appropriate sovereign authority. Where this Constitution leaves the method of selection open, law may provide for selection by lot for public offices, seats on public bodies or jury service.

```yaml
id: 3
slug: rule-of-law-and-constitutional-supremacy
title: Rule of law and constitutional supremacy
part: I — Foundational Provisions
topics: [structure-of-government-separation-of-powers, the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 20(3)
    why: legislature bound by constitutional order; executive and judiciary by law and justice
  - country: PL
    article: 8
    why: the Constitution is the supreme law of the Republic
  - country: SK
    article: "2(2)–(3)"
    why: "public bodies require legal authority and individuals may do what the law does not prohibit"
  - country: PL
    article: "31(2)"
    why: "no one may be compelled to do what the law does not require"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

This Constitution is the supreme law of Hungary. State power is exercised by
separate legislative, executive, and judicial branches, which check and balance
one another. All legislative, executive, and judicial authorities are bound by
it. Laws and other legal acts inconsistent with this Constitution have no force. Every person is free to act unless a legal rule prohibits it. A public authority may require a permit only where authorised by law.

```yaml
id: 4
slug: national-symbols-and-capital
title: National symbols, capital, and national holidays
part: I — Foundational Provisions
topics: [preamble-and-state-identity, misc-provisions]
primary_sources:
  - country: FR
    article: "2"
    why: "symbols, language and motto; the capital is supplied by the other cited models"
  - country: DE
    article: 22
    why: short, factual treatment of capital and flag
  - country: PL
    article: 28-29
    why: emblem, colours, anthem, capital in parallel articles
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Names the flag, coat of arms, and national anthem. Designates Budapest as the
capital. Lists the principal national holidays. Heraldic and technical detail
is set out in law.

```yaml
id: 5
slug: official-language
title: Languages and nationalities
part: I — Foundational Provisions
topics: [preamble-and-state-identity, fundamental-rights-and-freedoms]
primary_sources:
  - country: FI
    article: 17
    why: official languages plus protection of minority languages
  - country: ES
    article: 3
    why: official language plus recognition of regional languages
  - country: SI
    article: "64"
    why: education in the national communities' languages and self-government
  - country: HU
    article: "XXIX(1), XXIX(2) (2011 Fundamental Law)"
    why: individual nationality rights and local and national self-governments
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Hungarian is the official language. The State recognizes and protects the
languages of nationalities living in Hungary and guarantees their use under
conditions set by law. Hungary supports Hungarian Sign Language. Members of
the nationalities have the right to preserve their identity, maintain their
culture and receive education in their mother tongue. Their communities may
establish local and national self-governments.

```yaml
id: 6
slug: citizenship-principles
title: Citizenship — basic principles
part: I — Foundational Provisions
topics: [fundamental-rights-and-freedoms, misc-provisions]
primary_sources:
  - country: DE
    article: "16(1)"
    why: "protection against deprivation of citizenship; no extradition rule is borrowed here"
  - country: PL
    article: 34-36
    why: citizenship by descent, naturalization, protection abroad
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Establishes the principle of Hungarian citizenship, protection against
arbitrary deprivation, and the State's duty to protect Hungarian citizens
abroad. Detailed rules of acquisition and loss are reserved for Article 33.

---

## Part II — Fundamental Rights and Freedoms

```yaml
id: 7
slug: human-dignity
title: Human dignity
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 1
    why: foundational, inviolable, binds all state authority
  - country: FI
    article: 1(2)
    why: incorporates dignity into the foundational article
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [24]
```

Human dignity is inviolable. The State shall respect and protect it. All
fundamental rights set out in this Constitution flow from human dignity.

```yaml
id: 8
slug: equality-and-non-discrimination
title: Equality before the law and non-discrimination
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 3
    why: equality before the law plus enumerated grounds
  - country: FI
    article: 6
    why: broad equality plus express prohibition on grounds including age
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every person is equal before the law. No person may be discriminated against
on grounds of sex, race, colour, language, religion, political or other
opinion, national or social origin, property, birth, age, disability, sexual
orientation, gender identity, or other status. Men and women have equal rights.

```yaml
id: 9
slug: right-to-life
title: Right to life and physical and mental integrity
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 2(2)
    why: right to life and physical integrity; statutory limits on those rights
  - country: PT
    article: 24-25
    why: explicit prohibition of torture and inhuman treatment
  - country: ICCPR
    article: 6(1), 7
    why: prohibition of arbitrary deprivation of life and torture
hungarian_baseline: yes
length: short
cross_refs_out: [24]
cross_refs_in: [24, 35]
```

Everyone has the right to life and physical and mental integrity. Arbitrary deprivation of life is prohibited. Torture, inhuman or degrading treatment or punishment, and the death penalty are prohibited in all circumstances. Integrity may be limited only under Article 24; emergencies do not relax its ordinary safeguards.

```yaml
id: 10
slug: personal-liberty
title: Personal liberty and security
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 2(2), 104
    why: deprivation only on legal basis and with judicial control
  - country: FI
    article: 7
    why: clear procedural protections
  - country: ECHR
    article: "5(3), 5(4)"
    why: "trial within a reasonable time or release pending trial, and release from unlawful detention"
    url: "https://www.echr.coe.int/documents/d/echr/convention_eng"
  - country: CA
    article: "10(c)"
    why: "release where the court finds the detention unlawful"
    url: "https://laws-lois.justice.gc.ca/eng/Const/page-12.html"
  - country: IS
    article: "67"
    why: "reasoned judicial decision on remand and a limit based on continuing necessity"
  - country: SG
    article: "9(2)"
    why: "the High Court inquires into a complaint and orders release unless satisfied that custody is lawful"
    url: "https://sso.agc.gov.sg/Act/CONS1963?ProvIds=pr9-"
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to personal liberty and security. (2) No person
may be deprived of liberty except on grounds and according to procedures
established by law. (3) Anyone deprived of liberty has the right to be informed
promptly of the reasons, to a prompt judicial review of its lawfulness, and to
legal assistance. A court orders immediate release where the deprivation of liberty is unlawful. (4) No person may be deprived of liberty merely because of
inability to fulfil a contractual obligation. (5) Every person unlawfully
deprived of liberty has the right to compensation. (6) Anyone held pending trial has a right to trial within a reasonable time or release pending trial. A court may attach conditions necessary to secure attendance.

```yaml
id: 11
slug: privacy-and-correspondence
title: Privacy of person, home, and communications
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: "10, 13"
    why: "secrecy of correspondence; judicial orders for technical surveillance of a home, with exceptions defined in Article 13"
  - country: FI
    article: "10"
    why: "integrated treatment of privacy, communications, and the home"
  - country: SI
    article: "35, 36, 37"
    why: "privacy and inviolability of dwellings; communications privacy may be limited for a specified time on a court order"
  - country: IT
    article: "15"
    why: "restrictions on confidential communications require a reasoned act of the judicial authority"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to respect for private and family life, home,
communications, and good reputation. (2) A search or a measure of surveillance
may be authorized only by law and, where this Constitution or law so requires,
by judicial order. (3) A public authority may covertly monitor a home or
secretly access the contents of private communications only under a prior,
reasoned court order for a specified period. Anyone may ask a court to examine
whether they were unlawfully subjected to such surveillance.

```yaml
id: 12
slug: data-protection
title: Protection of personal data
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms, ombudsman-and-oversight-bodies]
primary_sources:
  - country: PT
    article: 35
    why: pioneering, detailed informational self-determination
  - country: ES
    article: 18(4)
    why: explicit protection in the constitutional text
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to the protection of personal data concerning
them. (2) Personal data may be processed only with the consent of the person
concerned, or on another lawful basis laid down by law. (3) Compliance with the
right to the protection of personal data is supervised by an independent
authority. (4) Personal data may be processed for official statistics and for
scientific research under safeguards set out in law. Published results may not
identify any person.

```yaml
id: 13
slug: freedom-of-conscience-and-religion
title: Freedom of thought, conscience, and religion
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 4
    why: classic formulation; separation of religion from coercion
  - country: NL
    article: 6
    why: parallel treatment of religious and non-religious convictions
hungarian_baseline: partial
length: medium
cross_refs_out: [24]
cross_refs_in: [24]
```

Every person enjoys freedom of thought, conscience, religion and belief, including adopting or changing a conviction, and manifesting it alone or with others. The State is neutral; religious communities have equal rights and are separate from it. Conscientious objection is recognized under conditions set by law, without the English guarantee being confined to military service. Manifestation may be limited only under Article 24; inner freedom may neither be suspended nor limited, even in an emergency.

```yaml
id: 14
slug: freedom-of-expression-and-media
title: Freedom of expression and freedom of the media
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 5
    why: speech, press, broadcasting, art and scholarship in one article
  - country: SE
    article: Freedom of Press Act / Fundamental Law on Freedom of Expression
    why: freedom of the press and protection of sources
  - country: GR
    article: 14(9)
    why: limits on concentration of control across media
  - country: PT
    article: 38(4), 38(6)
    why: limits on concentration and independence of public media where provided
  - country: LT
    article: 44
    why: prohibition of public and private media monopolies
  - country: PL
    article: "61(1)"
    why: "access follows the public function or management of public assets, including outside government"
  - country: HU
    article: "VI(3), 39(2) (2011 Fundamental Law)"
    why: "access to public-interest data and accountability for public funds and national assets"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to freely express opinions in speech, writing,
image, or any other form. The freedom and pluralism of the press are
guaranteed. There shall be no prior censorship. The protection of journalistic
sources is guaranteed by law. The law prevents concentrations of media
ownership or control that threaten pluralism. It may provide for public-service
media, which serve the public interest and have operational and editorial
independence. Every person has the right of access to data of public interest held by or on behalf of public authorities. This right also covers data of public interest held in performing a public task, and those concerning the use of public funds or public property, whoever holds them. Limits are set by law. A court may order disclosure if access is unlawfully refused or delayed.

```yaml
id: 15
slug: freedom-of-assembly
title: Freedom of assembly
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 8
    why: assembly without prior notice in private; notification regime for public
  - country: FI
    article: 13
    why: combined treatment with freedom of association
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to assemble peacefully and without weapons.
Assemblies in public places may be subject to prior notification under
conditions set by law, but not to prior permission.

```yaml
id: 16
slug: freedom-of-association
title: Freedom of association
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 9
    why: associations, trade unions, prohibition of unconstitutional associations
  - country: PT
    article: 46
    why: clear treatment of formation and dissolution
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to form and to join associations, including
political parties and trade unions, freely and without prior authorization. (2)
Associations whose aims or activities are contrary to the criminal law or
directed against the constitutional order are prohibited. An association may be
dissolved only on those grounds and only by decision of a court. (3) No person
may be compelled to join an association or to remain a member of one. (4)
Political parties take part in forming and expressing the will of the People.
Their internal organization conforms to democratic principles. They may not
exercise public power directly. (5) Political parties account publicly for the
sources and the use of their funds and for their assets. Law sets limits on the
financing of parties and of election campaigns, and makes it public.

```yaml
id: 17
slug: freedom-of-movement
title: Freedom of movement and residence
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 11
    why: internal movement and residence; extension beyond German citizens is a drafting choice
  - country: PL
    article: 52
    why: freedom of movement plus right to leave and return
  - country: ECHR
    article: Protocol 4 Articles 2, 3(2)
    why: everyone may leave; citizens may not be deprived of entry
hungarian_baseline: yes
length: short
cross_refs_out: [24]
cross_refs_in: []
```

Everyone lawfully present in Hungary may move and choose residence freely; everyone may leave Hungary. Hungarian citizens may enter and return and may not be deprived of that right. Only domestic movement/residence and exit are subject to Article 24 limits.

```yaml
id: 18
slug: right-to-property
title: Right to property
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms, social-and-economic-rights]
primary_sources:
  - country: DE
    article: 14
    why: classic formulation; property serves the public good; expropriation rules
  - country: ES
    article: 33
    why: clear expropriation procedure with compensation
  - country: PT
    article: "62(1)"
    why: "private property and its transfer during life or on death"
  - country: SI
    article: "60"
    why: "protection of copyright and rights arising from creative and inventive work"
  - country: SE
    article: "IG 2:16"
    why: "rights in works of authors, artists and photographers under law"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to own property and to use and dispose of it. Intellectual property is protected by law. (2) Property entails obligations; its
use shall also serve the public good. (3) Expropriation is permitted only in the
public interest, on the basis of law, and against immediate and fair
compensation. A restriction on the use of property that is equivalent in effect
to expropriation is compensated in the same way. (4) The right of inheritance is
guaranteed.

```yaml
id: 19
slug: freedom-of-occupation-and-enterprise
title: Freedom of occupation and enterprise
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms, social-and-economic-rights]
primary_sources:
  - country: DE
    article: 12
    why: freedom of occupation; prohibition of forced labour
  - country: IT
    article: 41
    why: free economic initiative subject to social purpose
  - country: SE
    article: "IG 2:17"
    why: "restrictions on entry to a trade or profession require a public interest and cannot solely favour a private economic interest"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) Every person is free to choose an occupation, start a business and pursue economic activity. The law may restrict entry into an economic activity or profession only in the public interest. Protecting existing providers from competition is insufficient by itself to justify a restriction. (2) Forced labour is
prohibited. (3) The State protects fair economic competition and the rights of
consumers. It acts against the abuse of economic power.

```yaml
id: 20
slug: fair-trial
title: Right to a fair trial and effective remedy
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms, the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 19(4), 103
    why: effective remedy plus procedural guarantees
  - country: ECHR
    article: 6, 13
    why: convention-aligned wording for predictable interpretation
  - country: SK
    article: "47, 50(4)"
    why: right to an interpreter and right of the accused to refuse to testify
hungarian_baseline: yes
length: long
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right of access to a court and to a fair and public
hearing within a reasonable time. The court shall be an independent and
impartial tribunal established by law. Every judgment states its reasons. (2)
Suspects and accused persons have the right to remain silent and to a free
interpreter if they cannot understand or speak the language of the proceedings.
Every person charged with a criminal offence also has the right: (a) to be informed
promptly of the charge; (b) to legal assistance, including free legal assistance
where the interests of justice so require; (c) to examine witnesses; and (d) to
appeal against a conviction to a higher court. (3) Every person has the right to
an effective remedy before a court against a decision of a court or of a public
authority that infringes their rights.

```yaml
id: 21
slug: legality-in-criminal-matters
title: Principle of legality in criminal matters
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 103(2)
    why: classic nulla poena sine lege
  - country: ECHR
    article: 7
    why: convention-aligned wording
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [24]
```

(1) No person may be punished for an act that did not constitute a criminal
offence under law in force at the time it was committed. (2) No penalty heavier
than the one applicable at the time of the act may be imposed. Where the law in
force after the act provides a lighter penalty, that law applies. (3) Every
person charged with an offence is presumed innocent until proven guilty
according to law. (4) No person may be tried or punished again for an offence of
which they have already been finally acquitted or convicted according to law.
(5) The principle of legality in criminal matters may not be suspended or
limited, even during a state of exception.

```yaml
id: 22
slug: political-rights
title: Political rights of citizens
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms, elections-and-referenda]
primary_sources:
  - country: DE
    article: 33, 38
    why: equal access to public office; universal suffrage
  - country: PT
    article: 48-50
    why: comprehensive treatment of political participation
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every Hungarian citizen of voting age has the right to vote and to stand for
election under the conditions set by law. The voting age is not higher than
eighteen years. Every Hungarian citizen has equal access to public office on
the basis of qualification. Citizens have the right to participate in public
affairs directly or through freely chosen representatives.

```yaml
id: 23
slug: petition-and-good-administration
title: Right of petition and right to good administration
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms, ombudsman-and-oversight-bodies]
primary_sources:
  - country: DE
    article: "17"
    why: "classic right of petition"
  - country: EU CFR
    article: "41"
    why: "prior hearing before an adverse individual measure; reasoned decisions and compensation in Union administration"
  - country: GR
    article: "20(2)"
    why: "prior hearing before administrative action adverse to a person’s rights or interests"
  - country: ES
    article: "105(c)"
    why: "administrative procedures safeguard a hearing for interested parties where appropriate"
  - country: FI
    article: "21, 118"
    why: "a hearing and a reasoned decision among the legal safeguards; compensation for unlawful acts of officials"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to address petitions or complaints to public
authorities and to receive a reasoned reply within a reasonable time. (2) Every
person has the right to have their affairs handled by public authorities
impartially, fairly, and within a reasonable time. Before making an individual
administrative decision adverse to a person, the authority gives that person an
opportunity to be heard. Authorities give reasons for their decisions. (3) The
State compensates damage unlawfully caused in the exercise of public authority,
as set out in law.

```yaml
id: 24
slug: general-limitations
title: General provisions on rights and their limitation
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 19
    why: limitation only by general law, never touching the essential content
  - country: EU CFR
    article: 52
    why: necessity and proportionality test in modern form
  - country: ECHR
    article: 15(2)
    why: non-derogation principle; the draft adopts a broader protected list
  - country: ICCPR
    article: 4(2), 18
    why: ordinary manifestation limits coexist with non-derogation in emergencies
hungarian_baseline: partial
length: medium
cross_refs_out: [7, 9, 13, 21, 88, 89]
cross_refs_in: [9, 13, 17, 89]
```

(1) A fundamental right may be limited only by law. A limit may serve only the
rights of others, national security, public safety and order, public health, the
environment, or another value protected by this Constitution. A limitation is
permitted only where it is necessary to achieve that aim and proportionate to
it. A law limiting a fundamental right shall apply generally and not to a single
case. (2) The essential content of a fundamental right may not be restricted.
(3) Even during a state of exception under Articles 88 and 89, the following
rights and principles may not be suspended, and their ordinary constitutional
safeguards may not be relaxed: (a) human dignity (Article 7); (b) the right to
life and to physical and mental integrity, and the prohibitions in Article 9;
(c) freedom of thought, conscience, and religion (Article 13); and (d) the
principle of legality in criminal matters (Article 21). (4) Some rights under
this Constitution are reserved to Hungarian citizens. Such a right extends to
nationals of other member states of the European Union, and to other foreigners,
only as this Constitution or a treaty binding on Hungary expressly provides. (5)
Fundamental rights and duties also apply to legal persons, to the extent that
their nature permits. (6) Where this Constitution sets an objective of the
State, public authorities pursue it within the means available. An objective
guides the making and the interpretation of laws. It creates no individual
claim, except as law provides.

---

## Part III — Social, Economic, and Cultural Rights and Objectives of the State

```yaml
id: 25
slug: right-to-education
title: Right to education
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights]
primary_sources:
  - country: DE
    article: 7
    why: parental rights, school system, religious instruction
  - country: PT
    article: 73-77
    why: comprehensive but not prescriptive
  - country: FI
    article: "16, 123"
    why: freedom of science and higher education, and university self-government
  - country: HR
    article: "68"
    why: "university autonomy and independent decisions on organisation and operation according to law"
    url: "https://www.sabor.hr/en/information-access/important-legislation/constitution-republic-croatia-consolidated-text"
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to education. (2) Primary education is free and
compulsory. (3) In higher education maintained by the State, every person has an
equal opportunity of admission according to ability. (4) Parents have the right
to choose the education of their children. Schools may be founded freely under
conditions set out in law. All schools are subject to State supervision of the
standards that law prescribes. (5) The freedom of science, of the arts, and of
teaching is guaranteed. The State may not decide questions of scientific truth;
only those engaged in science may evaluate scientific research. (6) It is an
objective of the State that secondary and higher education be open to all who
are able, and that science and culture flourish and be accessible to all. (7) Universities and research institutions entrusted with a public task decide academic matters independently under any form of governance. Teachers and researchers decide the content of their work and may publish their findings. Teachers or researchers in the field select the appointee when the institution fills an academic post. Each institution accounts publicly for its use of public funds and assets.

```yaml
id: 26
slug: right-to-health
title: Right to health protection
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights]
primary_sources:
  - country: IT
    article: 32
    why: health as fundamental right plus public service guarantee
  - country: PT
    article: 64
    why: detailed but flexible system organization
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to the protection of their health. (2) Every
person has the right of access to basic health care, whose scope and conditions
are set out in law. This guarantee does not exclude further care at a person's
own expense. (3) No person may be compelled to undergo medical treatment, except
in the cases set out in law. (4) It is an objective of the State to protect
public health and to promote healthy living conditions.

```yaml
id: 27
slug: right-to-work
title: Work and fair working conditions
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights]
primary_sources:
  - country: IT
    article: 4, 35-40
    why: comprehensive treatment with social-republican framing
  - country: ES
    article: 35
    why: right to work plus dignity and remuneration
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every worker has the right to fair and safe working conditions. (2) Every
worker has the right to just remuneration, to rest and leisure, and to
protection against unfair dismissal, under conditions set out in law. (3)
Workers have the right to organize in trade unions, to bargain collectively, and
to take industrial action, under conditions set out in law. Employers have the
right to organize and to bargain collectively. (4) It is an objective of the
State that every person who is able and willing to work can find employment.

```yaml
id: 28
slug: right-to-social-security
title: Right to social security
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights]
primary_sources:
  - country: DE
    article: 20(1)
    why: principle of the social state without enumerated benefits
  - country: PT
    article: 63
    why: structured but adaptable system
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person who cannot provide for themselves has the right to the
assistance indispensable for a life in dignity. (2) In old age, sickness,
disability, parenthood, and unemployment, every person is entitled to the
benefits set out in law. (3) The State maintains social insurance and a system
of social benefits. Their terms are set out in law, and reflect the principles
of solidarity and personal contribution. (4) It is an objective of the State
that every person have social security, adequate housing, and access to basic
public services.

```yaml
id: 29
slug: family-and-parenthood
title: Protection of marriage, family, and parenthood
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights]
primary_sources:
  - country: DE
    article: 6
    why: marriage, family, parenthood under special protection
  - country: PL
    article: "18"
    why: "family and parenthood protection adapted; the source defines marriage as a man-woman union, which this draft does not adopt"
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Marriage and family enjoy the protection of the State. The right and duty of
parents to raise their children is protected. The detailed legal forms of
family relationships are set out in ordinary law.

```yaml
id: 30
slug: rights-of-the-child
title: Rights of the child
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights, fundamental-rights-and-freedoms]
primary_sources:
  - country: FI
    article: 6(3)
    why: child treated as an individual with own rights
  - country: PT
    article: 69
    why: protection of children and prohibition on employment of school-age children
  - country: EU CFR
    article: "32"
    why: school-leaving age, limited exceptions and protection at work
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every child has the right to the care and protection necessary for their
well-being. (2) In all actions concerning children, whether by public
authorities or by private institutions, the best interests of the child shall be
a primary consideration. (3) Every child has the right to express their views on
matters that concern them. Those views are given due weight according to the
child's age and maturity. (4) Employment below the minimum school-leaving age
is permitted only in exceptional cases set by law. Work that endangers a
child's health or development or interferes with education is prohibited.

```yaml
id: 31
slug: persons-with-disabilities-and-elderly
title: Rights of persons with disabilities and the elderly
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights, fundamental-rights-and-freedoms]
primary_sources:
  - country: PT
    article: 71-72
    why: integrated treatment of vulnerable groups
  - country: ES
    article: 49-50
    why: state action duty plus dignity guarantee
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) Persons with disabilities have the right to live independently and to take
part in the life of the community. Law ensures accessibility and reasonable
accommodation. (2) Older persons have the right to lead a life of dignity and
independence and to take part in social and cultural life. (3) It is an
objective of the State to promote the autonomy, social participation, and
inclusion of persons with disabilities and of older persons.

```yaml
id: 32
slug: environment
title: Environmental protection and sustainability
part: III — Social, Economic, and Cultural Rights and Objectives of the State
topics: [social-and-economic-rights]
primary_sources:
  - country: DE
    article: 20a
    why: state objective formulation; future generations
  - country: FR
    article: Charter for the Environment
    why: integrated rights-and-duties framing
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person has the right to a healthy environment. (2) Every person shares
responsibility for protecting the environment. Those who cause environmental
damage bear the cost of restoring it. (3) It is an objective of the State to
protect the natural environment, biodiversity, and the cultural heritage for
present and future generations.

---

## Part IV — Duties and Citizenship

```yaml
id: 33
slug: acquisition-and-loss-of-citizenship
title: Acquisition and loss of citizenship
part: IV — Duties and Citizenship
topics: [misc-provisions, fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 116
    why: combination of descent and other grounds
  - country: PL
    article: 34
    why: balanced treatment of descent and naturalization
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Hungarian citizenship is acquired primarily by descent. Naturalization is
available under conditions set by law. No Hungarian citizen may be deprived
of citizenship arbitrarily, nor may a citizen by birth be deprived of
citizenship without consent. No Hungarian citizen may be expelled from the
territory of Hungary.

```yaml
id: 34
slug: foreigners-and-stateless-persons
title: Foreigners and stateless persons
part: IV — Duties and Citizenship
topics: [misc-provisions, fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: "16a"
    why: "asylum background for the Article 35 cross-reference, not a source for a general residence right"
  - country: ES
    article: 13
    why: foreigners enjoy public freedoms under treaty and law
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

Foreigners present in Hungary enjoy the fundamental rights set out in this
Constitution except where rights are expressly reserved to citizens.
Stateless persons enjoy protection on the basis of international law and law.
The collective expulsion of foreigners is prohibited.

```yaml
id: 35
slug: right-of-asylum
title: Right of asylum
part: IV — Duties and Citizenship
topics: [misc-provisions, fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 16a
    why: limited but explicit right
  - country: IT
    article: 10
    why: asylum tied to lack of freedoms in country of origin
hungarian_baseline: partial
length: short
cross_refs_out: [9]
cross_refs_in: []
```

Hungary grants asylum on the conditions set by law and by international
agreements binding on Hungary. Every application for asylum is examined
individually. No person may be returned to a country where they would face a
real risk of persecution or of treatment contrary to Article 9.

```yaml
id: 36
slug: civic-duties
title: Fundamental duties
part: IV — Duties and Citizenship
topics: [misc-provisions]
primary_sources:
  - country: IT
    article: 52-54
    why: balanced articulation of duties
  - country: PL
    article: 82-86
    why: loyalty, defence, taxes, environment in compact form
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Every person in Hungary shall observe this Constitution and the laws of
Hungary. (2) Every person contributes to public burdens according to their
ability, as set out in law. (3) Citizens have the duty to defend Hungary, under
conditions set out in law.

---

## Part V — The National Assembly

```yaml
id: 37
slug: assembly-status-and-composition
title: Status and composition of the National Assembly
part: V — The National Assembly
topics: [the-legislature, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 38-39
    why: clear treatment of representation and free mandate
  - country: PL
    article: 95-96
    why: combined institutional and compositional treatment
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

The National Assembly is the supreme representative body of the People. It
consists of one hundred and ninety-nine members. Members exercise their
mandate freely and according to conscience.

```yaml
id: 38
slug: assembly-election-and-term
title: Election and term of the National Assembly
part: V — The National Assembly
topics: [the-legislature, elections-and-referenda]
primary_sources:
  - country: DE
    article: 38, 39
    why: universal suffrage; fixed term
  - country: ES
    article: 68
    why: constitutional electoral requirements with statutory detail; the Hungarian cardinal-Act reservation is an adaptation
hungarian_baseline: yes
length: medium
cross_refs_out: [40, 43, 75, 91]
cross_refs_in: [43, 76, 96, 101]
```

The Assembly's four-year electoral period runs from its first sitting.
The regular poll occurs in the sixty days before the fourth anniversary;
the National Election Commission publishes the date at least ninety days ahead.
Only Article 91 permits postponement. Universal equal direct secret voting,
the proportional-or-mixed model, nationality participation and the cardinal-Act
framework remain unchanged.

```yaml
id: 39
slug: status-of-members
title: Status of members of the National Assembly
part: V — The National Assembly
topics: [the-legislature]
primary_sources:
  - country: DE
    article: "41, 46-48"
    why: parliamentary decision on loss of seat with appeal to the Constitutional Court; immunity and protection against obstruction
  - country: IT
    article: 67-69
    why: free mandate plus immunity plus remuneration
  - country: FI
    article: 27
    why: certain judicial offices are incompatible with a seat
  - country: HU
    article: "20(5), 20/A (1989 Constitution)"
    why: judges and prosecutors cannot serve as members; incompatibility and early termination
    url: "https://njt.jog.gov.hu/jogszabaly/1949-20-00-00"
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) A member of the National Assembly may not be held liable before any court or
authority for a vote cast or an opinion expressed in the exercise of the
mandate. This immunity continues after the mandate has ended. (2) Criminal
proceedings may be brought against a member only with the consent of the
National Assembly, unless the member is caught in the act of committing an
offence. (3) The National Assembly may give that consent only by a majority of
two-thirds of the members voting. (4) No person may be prevented from accepting
or exercising the mandate of a member. Judges and prosecutors cannot serve as
members. Law defines other incompatible offices, activities and interests. A
mandate ends with the term, on resignation or death. The Assembly may declare
a vacancy only on grounds fixed by law before election, including loss of
eligibility or unresolved incompatibility. Two-thirds of those present must
agree. The member may appeal directly to the Constitutional Court.

```yaml
id: 40
slug: assembly-sessions-and-rules
title: Sessions, quorum, and rules of procedure
part: V — The National Assembly
topics: [the-legislature]
primary_sources:
  - country: DE
    article: 39, 40
    why: short, functional treatment
  - country: PL
    article: 109-112
    why: parallel articles on quorum, presiding, rules of procedure
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [38, 49]
```

Public sittings, majority quorum, votes-cast default and the all-member
two-thirds closed-sitting rule remain. One-fifth can require an extraordinary
session within fifteen days. The first sitting is held within thirty days of
polling, automatically on day thirty if not earlier convened, with the oldest
member presiding until a Speaker is elected. The Assembly elects its Speaker
and deputies; predesignated deputies also replace a Speaker who misses a
constitutional deadline.

```yaml
id: 41
slug: committees-and-inquiry
title: Committees and powers of inquiry
part: V — The National Assembly
topics: [the-legislature, ombudsman-and-oversight-bodies]
primary_sources:
  - country: DE
    article: 44-45a
    why: explicit inquiry committees with judicial-like powers
  - country: IT
    article: 82
    why: inquiry committees mirror parliamentary composition
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43]
```

The National Assembly may establish standing and ad hoc committees, with seats
reflecting the proportions of the political groups. It may
appoint committees of inquiry, which have the right to demand information,
documents, and testimony as set out in a cardinal Act. A committee of inquiry
shall be established at the request of one-quarter of the members.

```yaml
id: 42
slug: legislative-process
title: Legislative process
part: V — The National Assembly
topics: [the-legislature]
primary_sources:
  - country: DE
    article: 76-82
    why: structured process with executive and legislative initiative
  - country: ES
    article: 87-91
    why: clear initiative, procedure, and promulgation
  - country: CH
    article: "147"
    why: "participants are invited to comment while important legislation is being prepared"
  - country: ZA
    article: "59(1)(a)"
    why: "the National Assembly facilitates public involvement in its legislative process"
hungarian_baseline: yes
length: long
cross_refs_out: [43, 78]
cross_refs_in: [50, 96]
```

(1) A law may be initiated by: (a) the Government; (b) any member of the
National Assembly; (c) a committee of the National Assembly; or (d) citizens,
under the conditions set out in Article 78. (2) The Assembly publishes the text of bills and substantive amendments and allows a reasonable opportunity for public comment before the vote. It may shorten the comment period only for urgent reasons it publishes before the vote. Laws are adopted by the National
Assembly. A cardinal Act is adopted as provided in Article 43. (3) Within five
days of adoption, the Speaker of the National Assembly signs the law and
transmits it to the President of the Republic. (4) The President signs and
promulgates the law within fifteen days of transmission. Within that period the
President may instead, once for the same law: (a) return the law to the National
Assembly with reasoned objections; or (b) refer the law to the Constitutional
Court to examine its conformity with this Constitution. (5)
The Constitutional Court decides the referral within thirty days. The law may
not be promulgated while the referral is pending, or if the Court finds a
provision unconstitutional. (6) The National Assembly may readopt a returned law
by the majority required for its adoption. It may also amend a law to remedy the
defects that the Court has identified. (7) The President signs and promulgates
within five days a law that the National Assembly has readopted, or that the
Court has found consistent with this Constitution. (8) If the President does not
promulgate a law within a deadline set by this Article, the Speaker signs and
promulgates it within five days.

```yaml
id: 43
slug: cardinal-acts
title: Cardinal Acts
part: V — The National Assembly
topics: [the-legislature, structure-of-government-separation-of-powers]
primary_sources:
  - country: ES
    article: 81
    why: organic-law concept with a closed catalogue reserved by the Constitution itself
  - country: DE
    article: 79
    why: distinction between ordinary and constitutional legislation; bounded supermajority entrenchment
  - country: HU
    article: T (2011 Fundamental Law)
    why: cardinal-Act concept retained per hungarian-baseline §6e, but narrowed to a closed list
hungarian_baseline: partial
length: medium
cross_refs_out: [38, 41, 69, 76, 81, 85, 86, 88, 89, 90, 91, 94]
cross_refs_in: [38, 42, 96]
```

A cardinal Act is a law adopted by a two-thirds majority of all members of
the National Assembly. Cardinal Acts govern only the matters this Constitution
reserves to them. Those matters are, exhaustively: the electoral system
(Article 38); the rules of the National Assembly's committees of inquiry
(Article 41); the procedure of the Constitutional Court (Article 69); the
rules of the National Election Commission (Article 76); the public-debt
exceptions for extraordinary circumstances (Article 81); the establishment of
specialized commissioners (Article 85); the establishment of independent
regulatory authorities (Article 86); the framework of states of exception
(Articles 88 to 91); and the rules of European Union participation
(Article 94). No other matter may be governed by a cardinal Act. No matter
reserved to a cardinal Act may be regulated by ordinary law.

```yaml
id: 44
slug: state-budget
title: Adoption of the state budget
part: V — The National Assembly
topics: [the-legislature, public-finances-and-fiscal-rules]
primary_sources:
  - country: DE
    article: 110-115
    why: comprehensive but disciplined budget framework
  - country: PL
    article: 219-225
    why: clear procedure plus deadlines
hungarian_baseline: yes
length: medium
cross_refs_out: [47]
cross_refs_in: []
```

(1) The National Assembly adopts the state budget each year, on the proposal of
the Government. (2) If the state budget is not adopted before the start of the
financial year, expenditure continues on the basis of the previous budget. That
expenditure is scaled to each month, until a new budget is adopted. (3) If the
state budget is not adopted within three months of the start of the financial
year, the President of the Republic dissolves the National Assembly, subject to
Article 47.

```yaml
id: 45
slug: ratification-of-treaties
title: Ratification of international treaties
part: V — The National Assembly
topics: [the-legislature, eu-integration-and-international-law]
primary_sources:
  - country: DE
    article: 59
    why: the President concludes treaties; specified categories require legislative consent
  - country: ES
    article: 93-96
    why: treaty hierarchy and procedure clearly set out
  - country: HU
    article: "30/A(1)(b) (1989 Constitution)"
    why: "presidential conclusion of treaties with prior parliamentary consent for legislative matters"
    url: "https://njt.jog.gov.hu/jogszabaly/1949-20-00-00"
  - country: HU
    article: "Treaty Procedure Act (Act L of 2005), §§5–8"
    why: "the Government directs negotiations; the President normally gives consent to parliamentary treaties and the foreign minister to others"
    url: "https://njt.jog.gov.hu/jogszabaly/2005-50-00-00"
hungarian_baseline: yes
length: medium
cross_refs_out: [94]
cross_refs_in: [50]
```

The Government directs treaty negotiations. The President of the Republic
represents Hungary in international relations and, on the Government’s proposal,
concludes treaties requiring parliamentary approval. Law governs the conclusion
of other treaties. The National Assembly’s prior approval is required before
Hungary consents to be bound by a treaty affecting fundamental rights,
committing public funds or concerning a matter reserved to legislation. A treaty
transferring competences to the European Union is subject to Article 94.

```yaml
id: 46
slug: oversight-of-executive
title: Oversight and accountability of the executive
part: V — The National Assembly
topics: [the-legislature, the-executive, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: "43, 67, 68"
    why: "questioning, no-confidence, confidence vote"
  - country: DE
    article: "91d"
    why: "comparative studies of administrative performance, published"
  - country: CH
    article: "170"
    why: "federal measures are evaluated with regard to their effectiveness"
  - country: FR
    article: "24, 47-2"
    why: "Parliament evaluates public policies; the Court of Accounts assists Parliament in that evaluation"
  - country: AT
    article: "52"
    why: "the National Council examines the conduct of the Government and questions its members"
  - country: DE
    article: "45d"
    why: "a parliamentary panel oversees federal intelligence activities"
  - country: RO
    article: "65(2)(h)"
    why: "the chambers oversee the activities of the intelligence services"
  - country: PT
    article: "164(q)"
    why: "Parliament sets the legal framework for the intelligence system and state secrecy"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) The Government is collectively responsible to the National Assembly. (2)
Members of the National Assembly may address questions and interpellations to
the Government and to its members, who shall reply within the time the rules of
procedure set. (3) The National Assembly shall ensure that the effects of laws
and of public spending are evaluated. The State Audit Office assists it, and the
evaluations are public. (4) A standing committee of the National Assembly
oversees all intelligence activities conducted on behalf of the State. The law
defines the powers of the bodies conducting them. The committee has access to
the information it needs for oversight, including classified information, which
it shall protect.

```yaml
id: 47
slug: dissolution
title: Dissolution and end of term
part: V — The National Assembly
topics: [the-legislature, the-executive]
primary_sources:
  - country: DE
    article: 68
    why: conditional dissolution after a failed confidence vote; formation failure is a separate route under German Article 63
  - country: ES
    article: 115
    why: dissolution power balanced with cooling-off
hungarian_baseline: partial
length: short
cross_refs_out: [91]
cross_refs_in: [44, 50, 54]
```

(1) The term of the National Assembly ends when the National Assembly elected at
the next general election holds its first sitting. (2) The President of the
Republic may dissolve the National Assembly only in the cases set out in this
Constitution. (3) The National Assembly may not be dissolved during a state of
exception. A dissolution that falls due during a state of exception takes place
within five days after it ends. (4) Within five days of dissolution, the
National Election Commission sets and publishes the date of the general
election. Polling takes place between forty-five and sixty days after
dissolution, subject to Article 91.

---

## Part VI — The President of the Republic

```yaml
id: 48
slug: president-status-and-election
title: Status and election of the President of the Republic
part: VI — The President of the Republic
topics: [the-executive, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 54
    why: indirect election; ceremonial role; fixed term
  - country: IT
    article: 83-85
    why: indirect election; representation function
  - country: IE
    article: 12
    why: ceremonial presidency with codified reserve powers (top-ranked peer)
  - country: FI
    article: 56
    why: solemn affirmation before Parliament; the alternative oath venue and deadlines are Hungarian adaptations
    url: https://www.finlex.fi/api/media/statute-foreign-language-translation/688686/mainPdf/main.pdf
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [49, 101]
```

(1) The President of the Republic is the head of state. The President represents
the unity of the nation and is the guardian of this Constitution. (2) The
President is elected by the National Assembly for a term of five years. (3)
Election requires a majority of two-thirds of all the members of the National
Assembly in the first two ballots. From the third ballot, a majority of all the
members suffices. Unsuccessful ballots are repeated within seven days until a
President is elected. (4) Before assuming office, the President takes the oath
of office before the National Assembly. The text of the oath is set out in law.
(5) The Speaker begins the election between sixty and thirty days before the
President's term expires, or within fifteen days of an earlier vacancy. (6) A
President elected before the preceding term expires assumes office when that
term ends. After a vacancy or a delayed election, the President assumes office
within seven days of election.

```yaml
id: 49
slug: president-term-and-replacement
title: Term and replacement of the President
part: VI — The President of the Republic
topics: [the-executive]
primary_sources:
  - country: DE
    article: 54(2), 57
    why: term limit and acting president
  - country: IT
    article: 86
    why: continuity through acting president
hungarian_baseline: yes
length: short
cross_refs_out: [40, 48, 52]
cross_refs_in: [52]
```

The President may be re-elected once. The term begins on taking office under
Article 48 and ends after five years, without holdover. The Speaker acts until
a successor takes office on vacancy/expiry, or during Court-determined incapacity
or suspension under Article 52. The acting President relinquishes parliamentary
duties to a designated Deputy Speaker; further deputies provide separate
presidential and parliamentary replacement if the Speaker cannot act.

```yaml
id: 50
slug: president-powers
title: Powers and duties of the President
part: VI — The President of the Republic
topics: [the-executive, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 58-60
    why: enumerated but limited powers; countersignature
  - country: IT
    article: 87
    why: representative function plus specific powers
hungarian_baseline: yes
length: long
cross_refs_out: [42, 45, 47, 51]
cross_refs_in: []
```

(1) The President of the Republic: (a) promulgates laws, and may return or refer
them, as provided in Article 42; (b) represents Hungary in international
relations and concludes treaties, as provided in Article 45; (c) accredits and
receives diplomatic representatives; (d) dissolves the National Assembly in the
cases set out in this Constitution, as provided in Article 47; (e) convenes the
National Assembly in extraordinary session; (f) exercises the power of pardon in
individual cases, under conditions set out in law; (g) awards state honours; and
(h) exercises the further powers conferred by this Constitution. (2) The acts of the President require
countersignature as provided in Article 51.

```yaml
id: 51
slug: countersignature-and-accountability
title: Countersignature and accountability
part: VI — The President of the Republic
topics: [the-executive, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 58
    why: countersignature rule with enumerated exceptions
  - country: IT
    article: 89
    why: countersignature requirement with named exceptions
  - country: PL
    article: "133, 144"
    why: treaty referral by the President and the exemption of court referrals from countersignature
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [50]
```

Presidential acts require the Prime Minister's or responsible Minister's
countersignature, except proposing a Prime Minister, dissolution, signing and
promulgating laws or constitutional amendments, returning laws, referring laws,
amendments or treaties to the Constitutional Court, extraordinary sessions,
and addresses to the National Assembly. Countersigning ministers answer for the act to the
National Assembly. The President does not appoint the Prime Minister.

```yaml
id: 52
slug: removal-and-incapacity
title: Removal and incapacity of the President
part: VI — The President of the Republic
topics: [the-executive, the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 61
    why: high threshold for impeachment via Constitutional Court
  - country: IT
    article: 90
    why: criminal liability only for treason or against the Constitution
hungarian_baseline: partial
length: short
cross_refs_out: [49]
cross_refs_in: [49]
```

Removal requires the Constitutional Court's decision, initiated by two-thirds
of all MPs for grave constitutional violation or serious crime; the Court may
suspend office pending proceedings and removes the President if it establishes
the violation or offence. The Court determines incapacity and recovery
on request of the President, Government, Speaker or one-fifth of all MPs within
five days, hearing the President where possible and using independent medical
evidence when relevant. Interim replacement follows Article 49. Political
disagreement is not incapacity. Continuing incapacity is reviewed every thirty
days and on the President's request; permanence creates a vacancy.

---

## Part VII — The Government

```yaml
id: 53
slug: government-status
title: Status and composition of the Government
part: VII — The Government
topics: [the-executive, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 62, 65
    why: clear distinction between Chancellor and Ministers
  - country: ES
    article: 97-98
    why: government as executive of policy and administration
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) The Government is the general organ of executive power. It exercises every
executive function that this Constitution or a law does not assign to another
body. (2) The Government consists of the Prime Minister and the Ministers. (3)
The Prime Minister heads the Government; the Ministers head the ministries.

```yaml
id: 54
slug: government-formation
title: Formation of the Government
part: VII — The Government
topics: [the-executive]
primary_sources:
  - country: DE
    article: 63
    why: Chancellor proposed by President and elected by Bundestag (three-stage procedure)
  - country: ES
    article: 99
    why: investiture procedure with confidence vote (two-month outer window)
  - country: GR
    article: 37
    why: three-attempts-then-dissolution timing close to the synthesised 60-day window
hungarian_baseline: yes
length: medium
cross_refs_out: [47, 57]
cross_refs_in: [57]
```

(1) Government formation begins at the first sitting after a general election,
upon another vacancy in the office of Prime Minister, or as required by Article
57. The President of the Republic proposes a candidate to the National Assembly
within seven days. (2) The Speaker holds a vote within seven days of nomination.
A candidate is elected by a majority of all the members and takes office upon
election. (3) After an unsuccessful vote, the President proposes a candidate
within seven days. From then on, one-fifth of all the members may also nominate
a candidate. (4) If no Prime Minister is elected within sixty days from the
start of formation, the President dissolves the National Assembly within five
days, subject to Article 47. (5) The outgoing Government conducts only the
ordinary affairs of administration until the new Prime Minister takes office. A
law designates in advance the Minister who acts when the Prime Minister cannot.

```yaml
id: 55
slug: prime-minister
title: The Prime Minister
part: VII — The Government
topics: [the-executive]
primary_sources:
  - country: DE
    article: 64-65
    why: appointment of Ministers and directional authority
  - country: ES
    article: 98(2)
    why: directs and coordinates government activity
  - country: SE
    article: IG 6:1, 6:8
    why: the Prime Minister appoints and dismisses the other ministers
  - country: AT
    article: 72(1)
    why: oath before the President, adapted as an optional ceremony
  - country: HU
    article: 16(7), 16(9) (2011 Fundamental Law)
    why: ministers take office on appointment or the named date, independently of the oath
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

The Prime Minister directs the work of the Government and bears political
responsibility for its policy. The Prime Minister appoints and dismisses
Ministers and may propose changes in the structure of ministries. Ministers
take office on appointment or a later date specified in the appointment.
They may take their oath before the President of the Republic.

```yaml
id: 56
slug: ministers
title: Ministers and ministries
part: VII — The Government
topics: [the-executive]
primary_sources:
  - country: DE
    article: 65, 65a
    why: minister responsibility within department; collective coordination
  - country: NL
    article: 44
    why: ministries established by Royal Decree
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Ministers head ministries. Each Minister is responsible for the affairs of
their portfolio and accountable to the National Assembly. The structure of
ministries is set out in law.

```yaml
id: 57
slug: constructive-no-confidence
title: Constructive vote of no confidence
part: VII — The Government
topics: [the-executive, the-legislature]
primary_sources:
  - country: DE
    article: 67
    why: gold standard for stable governance
  - country: ES
    article: 113
    why: also constructive, with detailed procedure
  - country: PL
    article: 158
    why: widely-spreading-and-durable adoption of the constructive mechanism
hungarian_baseline: yes
length: medium
cross_refs_out: [54]
cross_refs_in: [54]
```

(1) The National Assembly may express no confidence in the Prime Minister only
by electing a successor, by a majority of all its members. On that election, the
previous Prime Minister's mandate ends and the successor takes office. (2) A
motion of no confidence names a candidate for successor, and requires the
support of at least one-fifth of all the members of the National Assembly. The
Speaker holds the vote no earlier than forty-eight hours and no later than seven
days after filing. (3) The Prime Minister may ask the National Assembly for a
vote of confidence. The Speaker holds it within seven days, with at least forty-
eight hours' notice. Confidence requires a majority of all the members. (4) Upon
refusal of confidence, the Government continues as a caretaker and government
formation begins under Article 54.

```yaml
id: 58
slug: government-powers
title: Powers and duties of the Government
part: VII — The Government
topics: [the-executive]
primary_sources:
  - country: DE
    article: 80
    why: regulatory authority delegated by law
  - country: ES
    article: 97
    why: direction of domestic and foreign policy and administration
hungarian_baseline: yes
length: medium
cross_refs_out: [87, 88]
cross_refs_in: []
```

(1) The Government directs domestic and foreign policy and the civil
administration, and ensures that the laws are carried out. (2) The Government
directs the armed forces, subject to Articles 87 and 88. (3) The Government
issues regulations to carry out the laws. A regulation that imposes duties on
persons or limits their rights requires an authorization by law, which states
its content, purpose, and scope. (4) A regulation may not conflict with a law.
Outside a state of exception, it may neither suspend a law nor exempt any person
from it.

```yaml
id: 59
slug: civil-service
title: Civil service and public administration
part: VII — The Government
topics: [the-executive, misc-provisions]
primary_sources:
  - country: DE
    article: 33(2)-(5)
    why: merit principle and professional civil service
  - country: PT
    article: 269
    why: impartiality and rule of law in administration
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Public administration acts according to law, impartially, and in service of
the public interest. The civil service rests on merit, professionalism, and
political neutrality, as set out in law.

---

## Part VIII — The Judiciary

```yaml
id: 60
slug: judicial-power
title: Judicial power and independence
part: VIII — The Judiciary
topics: [the-judiciary-and-constitutional-court, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 92, 97
    why: judicial power vested in courts; judicial independence
  - country: IT
    article: 101-104
    why: judges subject only to the law; autonomous order
  - country: SE
    article: Instrument of Government Ch. 11 Art. 3
    why: functional independence — no outside direction of individual cases or case allocation
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Judicial power is exercised by independent courts established by law. Judges
are independent and subject only to the Constitution and to the law.

```yaml
id: 61
slug: court-structure
title: Courts and structure of the judiciary
part: VIII — The Judiciary
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 95-96
    why: structured court hierarchy with named highest courts
  - country: ES
    article: 117, 123
    why: organization plus highest tribunal
  - country: IT
    article: 102
    why: prohibition of extraordinary courts; specialized courts only within the ordinary structure
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

The court system consists of the Curia as the supreme judicial body, regional
courts of appeal, and courts of first instance. Specialized courts may be
established by law within this structure.

```yaml
id: 62
slug: status-of-judges
title: Status of judges
part: VIII — The Judiciary
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 97-98
    why: classic guarantees of tenure and immovability
  - country: IT
    article: 105-107
    why: detailed protections by self-governing body
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [64]
```

Judges are appointed for life, until the retirement age set by law. Judges
may not be removed, transferred, suspended, or otherwise sanctioned except
under the conditions and procedures set out in law. Judges may not hold
political office or engage in political activity.

```yaml
id: 63
slug: administration-of-judiciary
title: Administration of the judiciary
part: VIII — The Judiciary
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: IT
    article: 104-105
    why: self-governing judicial council balancing political and judicial members
  - country: PT
    article: 217-218
    why: comparable autonomous body
hungarian_baseline: partial
length: medium
cross_refs_out: [86]
cross_refs_in: []
```

(1) The administration of the judiciary is conducted by the National Council of
the Judiciary. (2) The Council consists of judges elected by their peers and of
further members elected by the National Assembly. The National Assembly elects
them by a majority of two-thirds of all its members, as provided in Article 86.
The judges elected by their peers form the majority of the Council. (3) The
Council appoints judges and decides on their assignment, promotion, and
discipline. (4) The administration of the courts may not be concentrated in a
single official.

```yaml
id: 64
slug: public-prosecution
title: The Public Prosecution Service
part: VIII — The Judiciary
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: IT
    article: 107(4)
    why: prosecutor independence within autonomous order
  - country: PT
    article: 219-220
    why: detailed autonomous prosecution
hungarian_baseline: partial
length: medium
cross_refs_out: [62]
cross_refs_in: []
```

The Public Prosecution Service exercises the State's authority to prosecute
criminal offences and to represent the public interest in proceedings set
out by law. The Prosecutor General is appointed for a non-renewable term of
nine years on the nomination of the National Council of the Judiciary,
subject to confirmation by the National Assembly. The Prosecutor General may
be removed before the end of the term only on the grounds and by the
procedure applicable to judges (Article 62); the Service exercises its
functions subject only to the law.

```yaml
id: 65
slug: legal-profession
title: The legal profession
part: VIII — The Judiciary
topics: [the-judiciary-and-constitutional-court, misc-provisions]
primary_sources:
  - country: DE
    article: "12(1)"
    why: "occupational freedom; no unidentified case-law holding is claimed"
    url: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html
  - country: PT
    article: "208"
    why: "lawyers role in the administration of justice and essential professional immunities"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) The legal profession is independent. (2) Lawyers and their bar associations
regulate themselves under the conditions set by law, for the protection of the
public interest.

---

## Part IX — The Constitutional Court

```yaml
id: 66
slug: constitutional-court-status
title: Status and composition of the Constitutional Court
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: HU
    article: 24 (2011 Fundamental Law)
    why: 15-justice composition retained as the "kept" shell per hungarian-baseline §6e
  - country: DE
    article: "93(1)–(4) (post-2024 Basic Law)"
    why: "composition, nonrenewable term, and procedural autonomy; the separate two-thirds statutory election model is BVerfGG §§6–7"
    url: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html
  - country: ES
    article: 159-160
    why: staggered renewal by thirds every three years and election of the Court President by the justices
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [101]
```

The Constitutional Court is the body that interprets and protects this
Constitution. It consists of fifteen justices. The justices elect the President
of the Constitutional Court from among their members, and the Court adopts its
own rules of procedure within the framework of law.

```yaml
id: 67
slug: constitutional-court-election
title: Election and term of justices
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: "93(2) (post-2024 Basic Law)"
    why: "split election adapted to a unicameral system; the draft nomination gate and fallback are separate choices"
    url: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html
  - country: ES
    article: 159
    why: qualified majority requirement
hungarian_baseline: partial
length: medium
cross_refs_out: [86]
cross_refs_in: [101]
```

(1) The justices of the Constitutional Court are elected by the National
Assembly by a majority of two-thirds of all its members, as provided in Article
86. (2) The National Assembly elects each justice from among the candidates put
forward, for that office, by a nominating body in which judges elected by their
peers form the majority. It may not elect a person who has not been so
nominated. The nomination process is set out in law. (3) A justice may not be
re-elected. The regular term attached to each seat is nine years. A justice
elected during that term serves its unexpired portion. (4) The terms of one-
third of the seats expire every three years. A delayed election or continued
service by an incumbent does not change the renewal dates. (5) Only a jurist of
high standing may be elected as a justice.

```yaml
id: 68
slug: constitutional-court-jurisdiction
title: Jurisdiction of the Constitutional Court
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: "94(1)–(3) (post-2024 Basic Law)"
    why: "enumerated jurisdiction and statutory additions"
    url: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html
  - country: ES
    article: 161-162
    why: clear list of competences and standing
  - country: SK
    article: "125a"
    why: prior treaty referral by the President or Government; adverse ruling bars ratification
  - country: CZ
    article: "87(2), 89(3)"
    why: ratification waits for judgment and for removal of any constitutional conflict
hungarian_baseline: yes
length: long
cross_refs_out: [69]
cross_refs_in: []
```

The Constitutional Court rules on the conformity of laws and other legal
acts with this Constitution; on individual constitutional complaints; on
disputes between state organs over their constitutional powers; on the
constitutionality of political parties; and on other matters expressly
conferred upon it by this Constitution. Before Hungary consents to be bound
by a treaty, the President or Government may refer it to the Court. Consent
waits for judgment and for removal of any constitutional conflict it finds.

```yaml
id: 69
slug: constitutional-court-procedure
title: Procedure and access to the Constitutional Court
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: "93(5), 94(1)(4a), 100(1) (post-2024 Basic Law)"
    why: "complaint procedure, individual complaint and judicial referral; the draft standing and interim-relief guarantees are adaptations"
    url: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html
  - country: ES
    article: 162-163
    why: standing rules and referral by ordinary judges
hungarian_baseline: yes
length: medium
cross_refs_out: [96, 97, 99]
cross_refs_in: [43, 68]
```

A cardinal Act regulates Constitutional Court procedure without denying or narrowing the constitutional access floor. Individual complaints cover final judicial/administrative decisions and laws causing direct rights violations without an individual decision, after available and effective ordinary remedies. Abstract standing belongs to one-fifth of all Assembly members, the President, Government and Commissioner; it includes amendment review under Articles 96 and 97. Courts refer laws they consider unconstitutional before deciding validity-dependent cases, preserving Article 99 and EU-law powers. The Court can grant necessary interim protection against serious and irreparable harm; other courts retain theirs.

```yaml
id: 70
slug: constitutional-court-decisions
title: Effects of decisions of the Constitutional Court
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: "94(4) (post-2024 Basic Law)"
    why: "binding effect on constitutional organs, courts and authorities"
    url: https://www.gesetze-im-internet.de/englisch_gg/englisch_gg.html
  - country: ES
    article: 164
    why: clear distinction between general and inter partes effect
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

Decisions of the Constitutional Court are final and binding on all public
authorities and on all persons. A finding of unconstitutionality of a law
takes effect on publication, with such temporal effects as the Court
determines. A justice may attach a dissenting or concurring opinion, published
with the decision.

---

## Part X — Local Self-Government

```yaml
id: 71
slug: local-self-government-principle
title: Principle of local self-government
part: X — Local Self-Government
topics: [local-government]
primary_sources:
  - country: DE
    article: "28"
    why: "municipal self-government through elected representatives or an assembly of local voters"
  - country: ES
    article: "137, 140"
    why: "territorial self-government plus autonomy"
  - country: IT
    article: "118"
    why: "subsidiarity as the principle of competence assignment"
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) Local communities have the right of local self-government. They administer
their affairs through elected councils or directly, within the framework of law.
(2) Public responsibilities are exercised, so far as practicable, by the level
of government closest to the citizen at which they can be discharged
effectively. (3) The voters of a local community may decide local public affairs
by local referendum, as set out in law.

```yaml
id: 72
slug: local-authorities-and-organs
title: Local authorities and their organs
part: X — Local Self-Government
topics: [local-government]
primary_sources:
  - country: PL
    article: "164, 169"
    why: "tiered local government with elected councils"
  - country: PT
    article: "239, 245"
    why: "elected assembly and accountable executive; all registered electors may meet in place of the assembly in a very small parish"
  - country: DE
    article: "28(1)"
    why: "a municipal assembly of voters may take the place of an elected council"
  - country: ECLSG
    article: "3(2)"
    why: "elected councils, accountable executive organs and direct citizen participation"
    url: "https://njt.jog.gov.hu/jogszabaly/1997-15-00-00"
  - country: AT
    article: "108"
    why: "capital with combined municipal and county-tier functions (Vienna model)"
  - country: AT
    article: "117"
    why: "the municipal council is elected by equal, direct, personal, free and secret proportional suffrage; the mayor"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Hungary is divided into municipalities and counties. The municipality is the
basic unit of local self-government; it may comprise one settlement or several.
(2) A local community has an elected council or, in a small municipality, an
assembly open to every local voter. The council is elected for five years by
universal, equal, direct and secret suffrage. Where law permits, local voters
may decide by referendum that the assembly will take the council’s place when
its term ends. (3) Each local community has a mayor or a council president. Law
governs their election. Where law permits, a municipality may select its mayor
by lot instead of election and may entrust particular decisions to residents
selected by lot. Those selected by lot are accountable to the council or
assembly of local voters. (4) The capital, Budapest, is a municipality that also
performs the functions of a county. Its division into districts is set out in
law.

```yaml
id: 73
slug: local-powers
title: Powers and competences of local government
part: X — Local Self-Government
topics: [local-government]
primary_sources:
  - country: DE
    article: 28(2)
    why: local autonomy; the Constitutional Court requires objective grounds for differential treatment of municipalities (2 BvF 1/15, para 213)
  - country: PT
    article: 235-243
    why: comprehensive local competences
  - country: JP
    article: 95
    why: a law aimed at a single community requires that community's consent (anti-targeting)
  - country: HU
    article: "43(1) (1989 Constitution)"
    why: "local governments have equal fundamental rights while their duties may differ"
    url: "https://njt.jog.gov.hu/jogszabaly/1949-20-00-00"
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [101]
```

(1) Local governments manage the local public affairs of their territory. Within
the limits of law, these include local services, planning, and local taxes, and
other matters conferred on them by law. (2) The boundaries of a local community
may not be altered without consulting the community concerned. (3) A statutory provision directed in substance at a single local community applies
only with that community’s consent. Differences in the treatment of local
communities must rest on objective grounds relevant to the purpose of the law.

```yaml
id: 74
slug: local-finances-and-supervision
title: Local finances and supervision
part: X — Local Self-Government
topics: [local-government, public-finances-and-fiscal-rules]
primary_sources:
  - country: PL
    article: "165, 167-168"
    why: "judicial protection of local self-government, revenue adequate to tasks, and power to set local taxes within statutory limits"
  - country: ECLSG
    article: "9(3), 11"
    why: "a local share of revenues from charges or taxes with local rate discretion; judicial protection of local autonomy"
    url: "https://njt.jog.gov.hu/jogszabaly/1997-15-00-00"
  - country: IT
    article: "119"
    why: "local tax autonomy, balanced budgets and limits on borrowing and State guarantees"
  - country: FI
    article: "Local Government Act 410/2015, section 110"
    why: "the municipal financial plan identifies measures to cover accumulated deficits over several years"
    url: "https://www.finlex.fi/en/legislation/2015/410"
  - country: HU
    article: "32(1)(h) (2011 Fundamental Law)"
    why: "local governments decide the types and rates of local taxes within statutory limits"
  - country: PT
    article: "238, 242"
    why: "local resources plus state supervision limited to legality"
  - country: GR
    article: "102"
    why: "supervision consists exclusively in review of legality and may not impede initiative"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) Local governments dispose of their own revenues. Within statutory limits,
they may levy local taxes and set their rates. They receive transfers from the
central budget sufficient, under criteria set out in law, to perform their
tasks. (2) Where a law confers a new task on local governments, it shall provide
the resources required to perform it. (3) State supervision of local governments
is limited to the verification of legality. It may not impede their initiative
or freedom of action. Local governments may seek judicial protection of their
right to self-government. (4) Local governments cover operating expenditure from
current revenues over a period of years. A local government with persistent
operating deficits or unable to pay its debts shall adopt and implement a public
recovery plan that maintains mandatory public services. The State may assume
local debt or provide exceptional aid for its repayment only under such a plan.

---

## Part XI — Elections and Direct Democracy

```yaml
id: 75
slug: electoral-principles
title: Electoral principles
part: XI — Elections and Direct Democracy
topics: [elections-and-referenda]
primary_sources:
  - country: DE
    article: 38
    why: universal, direct, free, equal, secret
  - country: PL
    article: 96, 97
    why: parallel treatment of universality and secrecy
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [38]
```

Elections in Hungary are universal, equal, direct, free, and secret. The
right to vote and to stand for election is set out in Article 22 and in law.

```yaml
id: 76
slug: electoral-administration
title: Electoral administration and constituency delimitation
part: XI — Elections and Direct Democracy
topics: [elections-and-referenda, ombudsman-and-oversight-bodies]
primary_sources:
  - country: PT
    article: "113(3)(c), (7)"
    why: "impartial public authorities and judicial electoral review; does not establish the draft commission"
  - country: PL
    article: "100–101"
    why: "nomination, statutory procedure and judicial election-validity complaints; not an independent administration model"
  - country: IE
    article: "Electoral Reform Act 2022 §§30(3), 56–59"
    why: "independent constituency recommendations, contiguous territory, population per seat and public reasons for proposed boundaries"
    url: https://revisedacts.lawreform.ie/eli/2022/act/30/revised/en/html
  - country: IE
    article: "16.2"
    why: population per seat based on the latest census must be equal as far as practicable
hungarian_baseline: partial
length: medium
cross_refs_out: [38]
cross_refs_in: [43]
```

(1) Elections and referenda are administered by an independent National Election
Commission. Its composition guarantees its independence from political
authorities, as set out in a cardinal Act. (2) Where the electoral system uses
constituencies, their boundaries are drawn by an independent Boundary Commission
established under the same cardinal Act. (3) Each constituency forms a contiguous territory. Boundaries and seats are
allocated using the latest census. Within each tier of elections to the same
body, the population per seat shall be as nearly equal as practicable across
constituencies. The Boundary Commission publishes each constituency’s population
per seat and explains deviations from the overall population per seat for that
tier. (4) Changes to the electoral system under Article
38, including constituency boundaries, apply only to elections held at least one
year after their promulgation. If an earlier election is called, the previous
rules apply to that election. Changes are adopted by cardinal Act. (5) The same
one-year rule applies to changes in laws regulating local elections. (6) Only
the Constitutional Court may authorize an earlier application strictly necessary
to remedy an established constitutional violation. Its published decision shall
explain the necessity and ensure that the remedy preserves free and fair
elections.

```yaml
id: 77
slug: referendum
title: Referendum
part: XI — Elections and Direct Democracy
topics: [elections-and-referenda]
primary_sources:
  - country: HU
    article: 8 (2011 Fundamental Law)
    why: existing Hungarian quorum and exclusions retained (hungarian-baseline §6e)
  - country: IT
    article: 75
    why: abrogative referendum with quorum
  - country: IE
    article: 47
    why: cleanest referendum model in the peer pool
  - country: CH
    article: "140–141"
    why: "mandatory and optional referendum mechanisms as comparative background; Hungarian triggers and quorum are separate choices"
    url: https://www.fedlex.admin.ch/eli/cc/1999/404/en
hungarian_baseline: yes
length: medium
cross_refs_out: [97]
cross_refs_in: []
```

A referendum may be initiated by the National Assembly, by the Government,
or by two hundred thousand registered voters. Referenda may not concern the
state budget, taxes, ratified international treaties, or the personal status
of officeholders; nor may a referendum limit a fundamental right or concern
the subjects protected by Article 97. A referendum is valid if one answer is
supported by a majority of the valid votes and by at least one-third of all
registered voters. The decision of a valid referendum binds the National
Assembly, for the period and under conditions set out in law, and may not be
reversed within the same parliamentary term.

```yaml
id: 78
slug: citizens-initiative
title: Citizens' initiative
part: XI — Elections and Direct Democracy
topics: [elections-and-referenda]
primary_sources:
  - country: AT
    article: 41(2)
    why: Volksbegehren as agenda-setting mechanism
  - country: ES
    article: 87(3)
    why: legislative initiative by citizens with limits
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [42]
```

One hundred thousand registered voters may submit a legislative initiative
to the National Assembly. The National Assembly shall consider the
initiative on its merits within six months and reply with reasons.

---

## Part XII — Public Finances

```yaml
id: 79
slug: public-finance-principles
title: Principles of public finance
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules]
primary_sources:
  - country: DE
    article: "109"
    why: "principles of budgetary autonomy plus stability obligations"
  - country: IT
    article: "81"
    why: "a law creating new expenditure shall identify the resources to cover it"
  - country: ES
    article: "31, 133"
    why: "contributions reflect economic capacity; local authorities may establish and levy taxes under the Constitution and laws"
  - country: IT
    article: "53"
    why: "everyone contributes to public expenditure according to capacity"
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) Public revenues and expenditures rest on the principles of legality, equity,
transparency, and sustainability. Every body managing public funds or public
property shall account publicly for its management. (2) Taxes may be imposed
only by law or, for local taxes, by local ordinance within statutory limits.
Under the law, every person contributes to public expenditure according to
ability. (3) A law that creates or increases a public expenditure shall identify
the resources to meet it, as verified under the procedure set out in law.

```yaml
id: 80
slug: state-budget-rules
title: The state budget
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules]
primary_sources:
  - country: DE
    article: "110, 114"
    why: "detailed but flexible budget framework"
  - country: PL
    article: "219, 222, 226"
    why: "the annual budget statute; the submission deadline; the report on implementation and its approval"
  - country: IT
    article: "81"
    why: "each year the Houses pass a law approving the budget and the accounts submitted by the Government"
  - country: IT
    article: "Constitutional Law 1/2012, Article 5(1)(f)"
    why: "independent analysis of public finances for Parliament, implemented by the Parliamentary Budget Office"
    url: "https://en.camera.it/application/xmanager/projects/camera_eng/file/Costituzione_della_Repubblica_Italiana_INGLESE_intero_30_novembre_2022.pdf"
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

(1) The Government prepares the draft state budget and the final accounts of its
execution. (2) The National Assembly adopts the state budget and approves the
final accounts by law. Detailed rules are set out in law. (3) An independent
body assesses the forecasts underlying the draft budget and publishes its
findings in time for parliamentary debate. The National Assembly may vote even
if the body disagrees or its report is late.

```yaml
id: 81
slug: public-debt
title: Public debt
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules]
primary_sources:
  - country: DE
    article: 115
    why: structural-deficit rule with countercyclical exceptions
  - country: AT
    article: "13(2)"
    why: "constitutional commitment to sustainable balanced budgets; no unspecified fiscal-pact instrument is relied on"
  - country: IT
    article: 81
    why: recourse to exceptional borrowing only by an absolute majority of members
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: [43, 101]
```

Public debt shall be maintained at a level consistent with sustainability
and the obligations of Hungary under European Union law. Exceptions for
extraordinary circumstances are set out in a cardinal Act and require a
qualified majority.

```yaml
id: 82
slug: national-bank
title: The National Bank of Hungary
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules, ombudsman-and-oversight-bodies]
primary_sources:
  - country: DE
    article: 88
    why: central bank with statutory mandate
  - country: ES
    article: "149(1)(11)"
    why: "state competence over monetary and credit matters; does not itself establish central-bank independence"
  - country: EU TFEU
    article: "123, 130"
    why: "monetary-financing prohibition and central-bank independence; read with applicable Union-law exceptions"
    url: https://eur-lex.europa.eu/legal-content/EN/TXT/?uri=CELEX:12016E/TXT
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

(1) The National Bank of Hungary is the central bank of the State. (2) The Bank
is independent in the performance of its mandate. Its mandate is set out in law,
in conformity with the obligations of Hungary under European Union law. (3) The
Bank may not provide credit to public authorities, bodies or undertakings, or
purchase their debt directly, except as permitted by European Union law. Other
forms of monetary financing prohibited by that law are also forbidden. Realized
profits may be distributed only in accordance with law and European Union law,
while preserving the Bank's financial independence. (4) The President of the
Republic appoints the Governor of the Bank for a term of six years. The Governor
may be removed only on the grounds that European Union law permits.

```yaml
id: 83
slug: state-audit-office
title: The State Audit Office
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules, ombudsman-and-oversight-bodies]
primary_sources:
  - country: RO
    article: "140"
    why: "nine-year non-renewable terms with judge-equivalent independence"
  - country: DE
    article: "114"
    why: "the Court examines how efficiently public finances are administered; its members enjoy judicial independence"
  - country: FI
    article: "90"
    why: "the independent audit office may obtain the information it needs from the bodies subject to its oversight"
  - country: SE
    article: "IG 13:7-8"
    why: "independent choice of audit subjects, methods and conclusions"
  - country: HU
    article: "43 (2011 Fundamental Law)"
    why: "the audit criteria include lawfulness, expediency and efficiency; the president is elected by two-thirds for twelve years"
  - country: FR
    article: "47-2"
    why: "the Court of Accounts assists Parliament with public policy evaluation and publishes reports"
hungarian_baseline: yes
length: short
cross_refs_out: [86]
cross_refs_in: []
```

(1) The State Audit Office is the National Assembly's highest authority for
auditing public finances. It audits the execution of the state budget and the
management of public funds and national assets. It examines whether publicly
funded programmes achieve their aims and at what cost. (2) The Office sets its
audit priorities independently. Bodies subject to audit shall give it the
information it needs to carry out its duties. It reports to the National
Assembly and publishes its reports. (3) The president of the State Audit Office
is elected by a majority of two-thirds of all the members of the National
Assembly, as provided in Article 86. The president's term is nine years and may
not be renewed. (4) The president and auditors of the State Audit Office enjoy
the independence of judges in the performance of their duties.

---

## Part XIII — Independent Oversight Bodies

```yaml
id: 84
slug: commissioner-for-fundamental-rights
title: The Commissioner for Fundamental Rights
part: XIII — Independent Oversight Bodies
topics: [ombudsman-and-oversight-bodies]
primary_sources:
  - country: PL
    article: 208-212
    why: comprehensive ombudsman with broad mandate; access to the ombudsman as a right
  - country: PT
    article: 23
    why: ombudsman as guarantor of fundamental rights
hungarian_baseline: yes
length: medium
cross_refs_out: [86]
cross_refs_in: []
```

(1) The Commissioner for Fundamental Rights protects the fundamental rights of
persons and investigates complaints against public authorities. Any person may
apply to the Commissioner. (2) The Commissioner is elected by a majority of two-
thirds of all the members of the National Assembly, as provided in Article 86.
The term is six years and may not be renewed. (3) The Commissioner is
independent in the exercise of the mandate and reports annually to the National
Assembly. (4) The Commissioner may apply directly to the Constitutional Court. The law
governs the procedure and may not subject the application to prior conditions.

```yaml
id: 85
slug: specialized-commissioners
title: Specialized commissioners
part: XIII — Independent Oversight Bodies
topics: [ombudsman-and-oversight-bodies, fundamental-rights-and-freedoms]
primary_sources:
  - country: PL
    article: Commissioner for Children's Rights (Art. 72)
    why: independent body with focused mandate
  - country: EU GDPR
    article: 51 et seq.
    why: structural independence for data protection
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43]
```

Specialized commissioners may be established by cardinal Act to protect
particular rights or sectors, including the rights of children, the rights
of nationalities, and the protection of personal data. They are independent
in the exercise of their mandates.

```yaml
id: 86
slug: independent-regulatory-authorities
title: Independent authorities and offices
part: XIII — Independent Oversight Bodies
topics: [ombudsman-and-oversight-bodies, misc-provisions]
primary_sources:
  - country: PT
    article: "39"
    why: "independent media-regulation model; extension to other regulatory fields and the draft composition rule are adaptations"
  - country: DE
    article: "93(2)–(3) (as amended 2024)"
    why: "if one electoral body fails to elect a judge in time the other may; judges stay in office until a successor is appointed; the draft adapts both to a single chamber"
    url: "https://www.gesetze-im-internet.de/gg/art_93.html"
  - country: GR
    article: "101A"
    why: "independent authorities with fixed tenure and personal and functional independence, chosen by a parliamentary supermajority"
  - country: HU
    article: "23 (2011 Fundamental Law)"
    why: "autonomous regulatory organs are established by cardinal Act"
  - country: MT
    article: "118, 119"
    why: "a Broadcasting Authority whose members are independent of direction"
  - country: MU
    article: "93(6), (8)"
    why: "a changed retirement age cannot displace the serving heads of electoral administration, prosecution, police or audit without their consent"
    url: "https://mauritiusassembly.govmu.org/mauritiusassembly/wp-content/uploads/2023/03/constitution.pdf"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43, 63, 67, 83, 84]
```

(1) Independent regulatory authorities may be established by cardinal Act for
sectors that require expertise and insulation from short-term political
pressures. These sectors include the media, competition, electronic
communications, and financial supervision. (2) Their independence is guaranteed
by law. (3) The cardinal Act shall guarantee, through the composition of these
authorities, the terms of their members, and their staggered renewal, that no
single political force can determine their decisions. (4) The rules in
paragraphs (5) to (7) apply to the election by the National Assembly of: (a) the
justices of the Constitutional Court; (b) the members of the National Council of
the Judiciary whom it elects; (c) the president of the State Audit Office; and
(d) the Commissioner for Fundamental Rights. (5) The National Assembly may elect
only a candidate proposed by a nominating body designated by law. Persons whom
neither the National Assembly nor the Government has elected or appointed form
the majority of that body. It ranks its candidates, and proposes them before the
term expires or within thirty days of an earlier vacancy. (6) The holder of the
office remains in office after the term expires until a successor takes office.
If the National Assembly elects no successor within six months after the term
expires or an earlier vacancy arises, the candidate ranked first by the
nominating body is deemed elected. (7) A term may not be extended. Before it
expires, the holder may be removed only for incapacity or serious misconduct,
established by a court. (8) A change in the retirement age may not shorten a
fixed term already under way in an independent public office. The same rule
applies to a reorganisation if the functions of the office continue.

---

## Part XIV — National Defence and Emergency Powers

```yaml
id: 87
slug: armed-forces-and-defence
title: The armed forces and national defence
part: XIV — National Defence and Emergency Powers
topics: [misc-provisions, the-executive]
primary_sources:
  - country: DE
    article: 87a, 65a
    why: armed forces under civilian control
  - country: PT
    article: 273-276
    why: clear principles for national defence
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [58]
```

The armed forces serve the defence of Hungary, the protection of its
territory, sovereignty, and population, and the fulfilment of Hungary's
international obligations. They are subject to civilian command.

```yaml
id: 88
slug: declaration-of-states-of-exception
title: Declaration of states of exception
part: XIV — National Defence and Emergency Powers
topics: [emergency-powers]
primary_sources:
  - country: ES
    article: 116
    why: three-tier emergency structure, adapted with a parliamentary two-thirds requirement
  - country: DE
    article: 80a, 115a, 115c-115k
    why: graduated parliamentary safeguards; the Joint Committee mechanism is not borrowed
  - country: CZ
    article: Constitutional Act 110/1998, Art. 5
    why: declaration must state grounds, territory, and duration (specificity rule)
hungarian_baseline: partial
length: long
cross_refs_out: []
cross_refs_in: [24, 43, 58, 89, 91, 96, 101]
```

The National Assembly declares a state of war, emergency, or natural disaster
by two-thirds of all members. A cardinal Act defines categories; all require
a grave danger beyond adequate ordinary powers, and natural disaster concerns
natural events. Grounds, proportionate territory and duration are stated.
If the Assembly cannot meet in time, the President may declare temporarily on
Speaker certification; a predesignated Deputy Speaker certifies when the Speaker
acts as President. Parliamentary confirmation is due within fifteen days;
substantially identical temporary declarations cannot be renewed or repeated
without confirmation. Articles 89–91 govern powers, review and termination.

```yaml
id: 89
slug: powers-during-state-of-exception
title: Powers during a state of exception
part: XIV — National Defence and Emergency Powers
topics: [emergency-powers]
primary_sources:
  - country: DE
    article: 115c-115k
    why: enumerated emergency powers with safeguards
  - country: ES
    article: 116(5)
    why: parliament continues in session; no dissolution
hungarian_baseline: partial
length: medium
cross_refs_out: [24, 88]
cross_refs_in: [24, 43]
```

During a state of exception declared under Article 88, the Government may take only measures authorized by the cardinal Act, necessary to address its cause and proportionate to its gravity. The Article 24(3) protected rights may not be suspended or their ordinary safeguards relaxed. The National Assembly continues to sit and cannot be dissolved. The Constitutional Court retains review under Article 90.

```yaml
id: 90
slug: limitations-and-oversight-during-state-of-exception
title: Limitations and oversight during a state of exception
part: XIV — National Defence and Emergency Powers
topics: [emergency-powers, the-judiciary-and-constitutional-court, ombudsman-and-oversight-bodies]
primary_sources:
  - country: DE
    article: 115g
    why: Constitutional Court continues to function
  - country: PT
    article: 19
    why: limits on exceptional powers and preservation of courts; automatic five-day review is a Hungarian adaptation
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43]
```

The Constitutional Court and ordinary courts retain their full functions.
Emergency measures remain judicially reviewable, with interim protection.
The Constitutional Court automatically reviews each declaration, renewal and
confirmation within five days of publication for grounds, necessity, territory,
duration and procedure. One-fifth of Assembly members, the Commissioner or the
National Election Commission may request fresh review on changed circumstances;
the Court decides within five days and may suspend the declaration or effects.

```yaml
id: 91
slug: termination-of-states-of-exception
title: Termination of states of exception
part: XIV — National Defence and Emergency Powers
topics: [emergency-powers]
primary_sources:
  - country: ES
    article: 116(2)-(4)
    why: clear durations with renewal procedures
  - country: PT
    article: 19(5)
    why: duration and renewal controls; the precise Hungarian time limits are adaptations
  - country: PL
    article: 228(7)
    why: "Post-emergency electoral recovery and local territorial exception; conditional postponement and the latest voting date are adaptations"
hungarian_baseline: partial
length: short
cross_refs_out: [88]
cross_refs_in: [38, 43, 47]
```

(1) A state of exception terminates upon the expiry of its declared term, upon
the decision of the National Assembly, or when the conditions justifying it
cease. (2) A state of exception may be prolonged only by a new declaration of
the National Assembly under Article 88(2). (3) A state of exception does not by
itself postpone an election or a referendum. The National Assembly may postpone
a vote that cannot be free and fair, by a majority of two-thirds of all its
members. (4) A postponement is limited to the affected territory and ends as
soon as its grounds cease. The Constitutional Court reviews it within five days
of its publication. (5) The postponed vote is held within one hundred and twenty
days after the postponement ends. Terms of office are extended only until the
successors take office. (6) Measures taken during a state of exception cease to
have effect on its termination, unless specifically continued by law. Such a law
remains subject to the ordinary constitutional limits.

---

## Part XV — International Relations and EU Membership

```yaml
id: 92
slug: international-law-domestic-order
title: International law in the domestic legal order
part: XV — International Relations and EU Membership
topics: [eu-integration-and-international-law]
primary_sources:
  - country: DE
    article: 25
    why: generally recognized rules of international law as part of domestic law
  - country: IT
    article: 10
    why: conformity with generally recognized rules
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

The generally recognized rules of international law form part of the legal
order of Hungary.

```yaml
id: 93
slug: international-treaties
title: International treaties
part: XV — International Relations and EU Membership
topics: [eu-integration-and-international-law]
primary_sources:
  - country: ES
    article: 96
    why: ratified treaties as part of internal legal order
  - country: PL
    article: 91
    why: hierarchy of ratified treaties above ordinary law
hungarian_baseline: yes
length: short
cross_refs_out: [94]
cross_refs_in: []
```

Ratified treaties form part of Hungary's legal order and, in accordance with their terms, prevail over conflicting laws including cardinal Acts and subordinate legal rules. Article 94 governs EU-law effects; the general treaty hierarchy creates no EU identity reservation.

```yaml
id: 94
slug: european-union-membership
title: Membership of the European Union
part: XV — International Relations and EU Membership
topics: [eu-integration-and-international-law]
primary_sources:
  - country: DE
    article: 23
    why: structured EU clause with parliamentary participation
  - country: PL
    article: 90
    why: transfer of competences procedure
  - country: FI
    article: 1
    why: membership stated as a foundational fact
hungarian_baseline: yes
length: long
cross_refs_out: []
cross_refs_in: [43, 45, 93]
```

Hungary participates in the European Union for the purpose of the common
exercise of competences set out in the Treaties. The Treaties and the law of
the European Union take effect in Hungary in accordance with their terms.
The National Assembly participates in matters of European Union law as set
out in a cardinal Act. Transfer of further competences requires the consent
of the National Assembly by a two-thirds majority.

```yaml
id: 95
slug: international-cooperation
title: International cooperation
part: XV — International Relations and EU Membership
topics: [eu-integration-and-international-law]
primary_sources:
  - country: DE
    article: 24
    why: transfer of sovereign powers to international institutions
  - country: PT
    article: 7
    why: open framing of international cooperation
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

Hungary cooperates with other states and international organizations in
pursuit of peace, justice, human rights, the rule of law, and the protection
of the environment.

---

## Part XVI — Amendment of the Constitution

```yaml
id: 96
slug: amendment-procedure
title: Initiative and procedure for amendment
part: XVI — Amendment of the Constitution
topics: [amendment-procedures]
primary_sources:
  - country: DE
    article: 79(1)-(2)
    why: clear procedure with super-majority; coupling to eternity clause
  - country: ES
    article: 167-168
    why: tiered procedures (selective referendum for core or total revision)
  - country: IE
    article: 46-47
    why: mandatory referendum model — endorsed by PLAN §7 and amendment-procedures topic file
hungarian_baseline: partial
length: medium
cross_refs_out: [38, 42, 43, 88, 97]
cross_refs_in: [69]
```

(1) An amendment to this Constitution may be initiated by the President of the
Republic, by the Government, or by one-fifth of the members of the National
Assembly. (2) An amendment requires adoption by a majority of two-thirds of all
the members of the National Assembly, in two readings separated by at least
sixty days. (3) An amendment is also submitted to a national referendum where it
affects the provisions enumerated in Article 97, other than to extend their
protection. The same applies to an amendment of this Article or of Article 38,
and to an amendment that extends the matters reserved to a cardinal Act under
Article 43. (4) An amendment requiring a referendum is adopted only if it is
approved by a majority of the valid votes and by at least one-third of all
registered voters. (5) No amendment may be initiated or adopted during a state
of exception declared under Article 88. (6) An adopted amendment is transmitted
and promulgated under Article 42. Where a referendum is required, the
transmission period starts upon publication of the final referendum result
establishing approval under paragraph (4). Otherwise it starts upon adoption in
the second reading. (7) The President may not return an amendment to the
National Assembly, but may refer it to the Constitutional Court. The deadlines
and the Speaker's duty under Article 42 apply. Review concerns compliance with
the constitutional procedure for amendment and with Article 97. (8) An amendment
found to breach those requirements may not be promulgated. Any corrected
proposal shall repeat the procedure in this Article, including the referendum
where required.

```yaml
id: 97
slug: material-limits-on-amendment
title: Material limits on amendment
part: XVI — Amendment of the Constitution
topics: [amendment-procedures]
primary_sources:
  - country: DE
    article: 79(3)
    why: eternity clause protecting human dignity, federalism, democracy
  - country: IT
    article: 139
    why: minimal eternity clause (republican form)
hungarian_baseline: no
length: short
cross_refs_out: []
cross_refs_in: [69, 77, 96]
```

The provisions of this Constitution concerning human dignity, the rule of
law, the democratic and parliamentary character of the State, the separation
of the branches of state power, and the
review jurisdiction of the Constitutional Court may not be amended in a
manner that affects their essential content. A provision concerns one of
these subjects where its amendment would diminish the protection that
subject enjoys under this Constitution.

---

## Part XVII — Final and Transitional Provisions

```yaml
id: 98
slug: entry-into-force-and-repeal
title: Entry into force and repeal of the Fundamental Law of 2011
part: XVII — Final and Transitional Provisions
topics: [transitional-provisions]
primary_sources:
  - country: ES
    article: "Repealing Provision; Final Provision"
    why: "distinguishes repeal of inconsistent prior norms from commencement and official publication"
    url: https://www.boe.es/buscar/act.php?id=BOE-A-1978-31229
  - country: PT
    article: "296 (2005 revision)"
    why: "entry into force; the draft delayed commencement window is an adaptation"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

This Constitution enters into force on a date set out in its proclamation,
and no later than one year after its promulgation. On that date the
Fundamental Law of Hungary of 2011 and its amendments cease to have effect.

```yaml
id: 99
slug: continuity-of-legislation
title: Continuity of legislation
part: XVII — Final and Transitional Provisions
topics: [transitional-provisions]
primary_sources:
  - country: PT
    article: "290(2) (2005 revision)"
    why: "continuity of prior legislation subject to constitutional conformity"
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [69]
```

(1) Laws and other legal acts in force on the date this Constitution enters into
force remain in force, to the extent that they are not contrary to it. (2) The
entry into force of this Constitution does not affect the rights and obligations
of the State, including its obligations under international treaties.

```yaml
id: 100
slug: continuity-of-institutions
title: Continuity of institutions and officeholders
part: XVII — Final and Transitional Provisions
topics: [transitional-provisions]
primary_sources:
  - country: ES
    article: Transitional Provision 8
    why: continuity of sitting chambers and government; the general incumbent guarantee is an adaptation
  - country: PL
    article: 238(1)
    why: existing constitutional officeholders complete their terms under the prior term rules
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Prior officeholders complete their terms while constitutionally permitted earlier cessation remains available, including dissolution, loss of confidence, resignation, lawful removal, incapacity and death. Successor selection alone does not end a protected fixed term; restructuring alone cannot terminate it. Transition preserves independence and continuity. After expiry, constitutional replacement/continuity rules apply; all subsequent elections and appointments follow this Constitution.

```yaml
id: 101
slug: transitional-measures
title: Transitional measures
part: XVII — Final and Transitional Provisions
topics: [transitional-provisions]
primary_sources:
  - country: PT
    article: "290–296 (2005 revision)"
    why: "general transition structure; does not supply the draft exact deadlines or institutional renewal scheme"
  - country: ES
    article: Transitional Provision 9
    why: staggered first appointments to the Constitutional Court
  - country: PL
    article: 236-243
    why: institutional bridging plus deadlines
hungarian_baseline: partial
length: medium
cross_refs_out: [38, 48, 66, 67, 73, 81, 88]
cross_refs_in: []
```

Detailed transitional measures bridging the institutions, offices, and laws
existing on the day this Constitution enters into force are set out in a
transitional constitutional Act adopted with the same majority required for
the adoption of this Constitution. The transitional constitutional Act shall
provide for the staggered first appointments to the Constitutional Court
(Articles 66 and 67), the first election of the President under this
Constitution (Article 48), the first general election of the National
Assembly (Article 38), and the treatment during the transition of existing statutory provisions directed in
substance at a single local community (Article 73). It shall also provide for the
review, for conformity with this Constitution, of the cardinal Acts in force
on that day; the cardinal Acts that Articles 81 and 88 require are confirmed
or replaced before entry into force, and any Act not confirmed within the
period it fixes ceases to have effect.
