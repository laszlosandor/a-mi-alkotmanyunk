# SKELETON: Proposed Constitution of Hungary

This file is the single source of truth for the structure of the proposed
constitution. The article-prompt generator script reads this file to produce
one drafting prompt per article.

Each article is described by a YAML metadata block followed by a one-paragraph
summary. The metadata block must appear in a fenced code block tagged `yaml`.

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
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Sovereignty belongs to the People, expressly defined as Hungarian citizens collectively. Sovereignty is exercised directly through referendum under Article 77 and indirectly through elected representatives. No body or person may appropriate sovereign authority.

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
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

This Constitution is the supreme law of Hungary. State power is exercised by
separate legislative, executive, and judicial branches, which check and balance
one another. All legislative, executive, and judicial authorities are bound by
it. Laws and other legal acts inconsistent with this Constitution have no force.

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
title: Official and recognized languages
part: I — Foundational Provisions
topics: [preamble-and-state-identity, fundamental-rights-and-freedoms]
primary_sources:
  - country: FI
    article: 17
    why: official languages plus protection of minority languages
  - country: ES
    article: 3
    why: official language plus recognition of regional languages
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Hungarian is the official language. The State recognizes and protects the
languages of nationalities living in Hungary and guarantees their use under
conditions set by law. Hungary supports Hungarian Sign Language as a recognized
language.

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
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to personal liberty and security. No person may
be deprived of liberty except on grounds and according to procedures established
by law. Anyone deprived of liberty has the right to prompt judicial review,
to be informed promptly of the reasons, and to legal assistance.

```yaml
id: 11
slug: privacy-and-correspondence
title: Privacy of person, home, and correspondence
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: 10, 13
    why: secrecy of correspondence; inviolability of the home
  - country: FI
    article: 10
    why: integrated treatment of privacy, communications, and the home
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to respect for private and family life, home, and
correspondence. Searches and surveillance may be authorized only by law and,
where required, by judicial order.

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

Every person has the right to the protection of personal data concerning
them. Personal data shall be processed only on the basis of consent or another
lawful basis provided by law, and subject to supervision by an independent
authority.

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
    why: gold standard for media pluralism and protection of sources
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to freely express opinions in speech, writing,
image, or any other form. The freedom and pluralism of the press are
guaranteed. There shall be no prior censorship. The protection of journalistic
sources is guaranteed by law. Public broadcasting shall serve the public
interest and operate independently of political control. Every person has the
right of access to data of public interest held by public authorities or
relating to the use of public funds and public property, subject to limits set
by law.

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

Every person has the right to form and join associations, including political
parties and trade unions, freely and without prior authorization. Associations
whose aims or means are contrary to the criminal law or to this Constitution
may be dissolved only by judicial decision.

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
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

The right to property is guaranteed. Property entails social obligations.
Expropriation is permitted only in the public interest, on the basis of law,
and with immediate and fair compensation. The right of inheritance is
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
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to choose an occupation and to pursue economic
activity freely, subject to conditions set by law. Forced labour is prohibited.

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
hungarian_baseline: yes
length: long
cross_refs_out: []
cross_refs_in: []
```

Every person has the right of access to a court and to a fair and public
hearing within a reasonable time by an independent and impartial tribunal
established by law. The right to legal assistance, to be informed of charges,
to examine witnesses, and to a reasoned decision are guaranteed. Every person
whose rights are violated has the right to an effective remedy.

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

No person may be punished except on the basis of a law in force at the time
of the act. No heavier penalty may be imposed than was applicable at that
time. A more lenient subsequent law applies retroactively. Every person
charged with an offence is presumed innocent until proven guilty.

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
    article: 17
    why: classic right of petition
  - country: EU CFR
    article: 41
    why: modern right to good administration
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to address petitions to public authorities and to
receive a reasoned reply within a reasonable time. Every person has the right
to have their affairs handled by public authorities impartially, fairly, and
within a reasonable time.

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

Fundamental rights may be limited only by generally applicable law, for a legitimate constitutional aim, where necessary and proportionate; their essential content remains protected. Rights reserved to citizens retain that scope. During a state of exception under Articles 88 and 89, the protected Article 7 dignity, Article 9 life and integrity protections, Article 13 freedoms and Article 21 legality guarantees may not be suspended or their ordinary safeguards relaxed. This distinguishes absolute prohibitions from permissible ordinary limitations; emergency declaration creates no lower standard.

---

## Part III — Social, Economic, and Cultural Rights

```yaml
id: 25
slug: right-to-education
title: Right to education
part: III — Social, Economic, and Cultural Rights
topics: [social-and-economic-rights]
primary_sources:
  - country: DE
    article: 7
    why: parental rights, school system, religious instruction
  - country: PT
    article: 73-77
    why: comprehensive but not prescriptive
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every person has the right to education. Primary education is free and
compulsory. The State shall provide the conditions for accessible secondary
and higher education. Academic freedom is guaranteed.

```yaml
id: 26
slug: right-to-health
title: Right to health protection
part: III — Social, Economic, and Cultural Rights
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

Every person has the right to the protection of their health. The State
shall organize a health-care system accessible to all, and shall promote
public health, healthy living conditions, and a safe environment.

```yaml
id: 27
slug: right-to-work
title: Right to work and fair working conditions
part: III — Social, Economic, and Cultural Rights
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

Every person has the right to work, to freely chosen occupation, and to fair
and safe working conditions. The State shall promote full and productive
employment. Workers have the right to organize, to bargain collectively, and
to take industrial action under conditions set by law.

```yaml
id: 28
slug: right-to-social-security
title: Right to social security
part: III — Social, Economic, and Cultural Rights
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

The State shall provide a system of social security covering at least old
age, disability, sickness, parenthood, and unemployment, on terms set by law
that reflect the principles of solidarity and personal contribution.

```yaml
id: 29
slug: family-and-parenthood
title: Protection of marriage, family, and parenthood
part: III — Social, Economic, and Cultural Rights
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
part: III — Social, Economic, and Cultural Rights
topics: [social-and-economic-rights, fundamental-rights-and-freedoms]
primary_sources:
  - country: FI
    article: 6(3)
    why: child treated as an individual with own rights
  - country: PT
    article: 69
    why: detailed protection including against exploitation
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Every child has the right to the care and protection necessary for their
well-being. The best interests of the child shall be a primary consideration
in all actions concerning children, whether undertaken by public authorities
or by private institutions.

```yaml
id: 31
slug: persons-with-disabilities-and-elderly
title: Rights of persons with disabilities and the elderly
part: III — Social, Economic, and Cultural Rights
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

The State shall promote the autonomy, social participation, and inclusion of
persons with disabilities and the elderly, and shall ensure conditions
appropriate to their dignity.

```yaml
id: 32
slug: environment
title: Environmental protection and sustainability
part: III — Social, Economic, and Cultural Rights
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

The State shall protect the natural environment, biodiversity, and the
cultural heritage for present and future generations. Every person has the
right to a healthy environment and shares responsibility for its protection.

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
title: Civic duties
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

Every person in Hungary owes loyalty to this Constitution and to the laws of
Hungary. Citizens have the duty to contribute to public burdens according to
their ability and to defend Hungary under conditions set by law.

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
    article: 46-48
    why: classic treatment of immunity and prohibition of impedance
  - country: IT
    article: 67-69
    why: free mandate plus immunity plus remuneration
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Members enjoy immunity from legal proceedings for opinions expressed and
votes cast in the exercise of their mandate. Criminal proceedings against a
member require the consent of the National Assembly, except in cases of
flagrant offence. The National Assembly may lift a member's immunity only by
a majority of five-sixths of those voting, so that a bare majority cannot
expose an opponent to prosecution.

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
cross_refs_out: [43]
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
cross_refs_out: [43]
cross_refs_in: [43]
```

The National Assembly may establish standing and ad hoc committees, with seats
reflecting the proportions of the political groups. It may
appoint committees of inquiry, which have the right to demand information,
documents, and testimony as set out in a cardinal Act (Article 43). A committee of inquiry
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
hungarian_baseline: yes
length: long
cross_refs_out: [43, 68, 78]
cross_refs_in: [50, 96]
```

Legislation may be initiated by the Government, any member, a committee, or
citizens under Article 78. Adoption uses the ordinary or Article 43 cardinal-Act
majority. Within five days the Speaker signs, publishes and transmits the adopted
text; publication and transmission occur together. The initial presidential
period is fifteen days from transmission, with one reasoned return or referral
to the Constitutional Court under Article 68. One-third of all members has five
days after each publication, including readoption, to refer the text; no early
promulgation. The Court decides and publishes within thirty days of each filing;
pending review bars return and promulgation, without deemed approval on expiry.
An unconstitutional text cannot be promulgated and may be abandoned or corrected.
A returned law awaits the filing interval and any review, then may be readopted
by the applicable original majority. Readoption repeats public transmission and
the minority window; no second political return, with presidential referral
limited to changes or the readoption procedure. The President promulgates within
five days after the readoption filing interval or Court clearance, as applicable;
Court clearance does not bypass an already required readoption. The Speaker
completes promulgation within five days of any missed presidential deadline.
Budget and treaty references remain Articles 44 and 45; presidential power is
linked to Article 50.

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
cross_refs_in: [38, 40, 41, 42, 96]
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
cross_refs_out: []
cross_refs_in: []
```

The National Assembly adopts the state budget annually on the proposal of
the Government. If the budget is not adopted by the start of the financial
year, expenditures continue under the previous budget, scaled monthly, until
a new budget is adopted.

```yaml
id: 45
slug: ratification-of-treaties
title: Ratification of international treaties
part: V — The National Assembly
topics: [the-legislature, eu-integration-and-international-law]
primary_sources:
  - country: DE
    article: 59
    why: explicit roles for executive negotiation and legislative consent
  - country: ES
    article: 93-96
    why: treaty hierarchy and procedure clearly set out
hungarian_baseline: yes
length: medium
cross_refs_out: [94]
cross_refs_in: [50]
```

The President of the Republic represents Hungary in international relations
and concludes international treaties. Treaties affecting fundamental rights,
state finances, or matters reserved to legislation require ratification by
the National Assembly. A treaty transferring competences to the European Union
is subject to Article 94.

```yaml
id: 46
slug: oversight-of-executive
title: Oversight and accountability of the executive
part: V — The National Assembly
topics: [the-legislature, the-executive, structure-of-government-separation-of-powers]
primary_sources:
  - country: DE
    article: 43, 67, 68
    why: questioning, no-confidence, confidence vote
  - country: ES
    article: 108-114
    why: well-organized accountability mechanisms
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

The Government is collectively responsible to the National Assembly. Members
of the Government may be questioned by members of the National Assembly and
must respond. Further oversight, including the vote of no confidence, is set
out in Article 57; the Government exercises its powers under Article 58 subject
to this accountability.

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
cross_refs_out: [57, 91]
cross_refs_in: [50, 54, 57]
```

The outgoing Assembly's term ends when its successor first sits. Dissolution
is allowed only on constitutional grounds, never during a state of exception,
and subject to Article 57's bounded pending-motion protection. The National
Election Commission sets the date within five days of dissolution; polling is
45–60 days after dissolution, subject to Article 91. Dissolution cannot extend
an already fixed Article 91 timetable.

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

The indirectly elected President represents civic unity and guards the
Constitution. Five-year term; two-thirds of all MPs in the first two ballots,
then a majority of all, repeated within seven days. Begin the election 60–30
days before expiry; first vacancy ballot within fifteen days. The President-elect
takes the oath before Parliament before normal succession or within seven days
after a vacancy/delayed election. A withheld ceremony cannot nullify an election:
the Constitutional Court provides an opportunity to receive the oath within
seven additional days. Taking office cannot precede the oath. Failure
to use an available oath opportunity voids the election; a new first ballot
follows within fifteen days. Article 49 governs expiry and replacement.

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
cross_refs_out: [42, 45, 47, 51, 88]
cross_refs_in: []
```

The President promulgates laws; concludes treaties (subject to Article 45);
accredits and receives diplomatic representatives; awards state honours;
exercises the power of pardon under conditions set by law; convenes the
National Assembly in extraordinary session; and exercises further powers set
out in this Constitution.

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
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [50]
```

Presidential acts require the Prime Minister's or responsible Minister's
countersignature, except proposing a Prime Minister, dissolution, signing and
promulgating laws or constitutional amendments, returning laws or referring laws
or amendments to the Constitutional Court, extraordinary sessions, and addresses
to the National Assembly. Countersigning ministers answer for the act to the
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

The Government conducts the executive functions of the State. The Government
consists of the Prime Minister and Ministers.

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

Formation begins at the first sitting, another prime-ministerial vacancy or
refused confidence under Article 57. Nomination and voting have seven-day
limits. After failure or presidential default, one-fifth of all MPs may nominate.
Provide at least three voting opportunities by days 14/28/42 with 48 hours'
notice. Election requires a majority of all MPs and immediately confers office.
The outer period is sixty days; pre-existing law may shorten it no further than
forty-five. Nomination/vote failures do not restart the clock. During emergencies
only actual inability to meet pauses formation; dissolution stays barred
throughout. Dissolve within five days of a matured deadline/bar ending unless a
PM has been elected. Caretaker administration and ministers continue until
successors; law predesignates an acting caretaker PM.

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
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

The Prime Minister directs the work of the Government and bears political
responsibility for its policy. The Prime Minister appoints and dismisses
Ministers and may propose changes in the structure of ministries.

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
cross_refs_out: [47, 54]
cross_refs_in: [47, 54]
```

Constructive no confidence immediately elects the successor and ends the
incumbent's mandate, by a majority of all MPs. One-fifth may file; vote after
48 hours and within seven days. A PM-requested confidence vote also has a
seven-day deadline/48-hour notice and requires all-member majority. Refusal
starts Article 54 formation and caretaker status. Allow fourteen days for a
successor, then seven days of presidential dissolution discretion, subject to
Article 47; the discretion then expires and formation continues. A pending
motion bars dissolution for at most seven days from coexistence with a valid
ground; later motions cannot reset it. Further confidence refusals during an
existing formation period cannot restart/extend that period or reopen the
discretionary dissolution window.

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

The Government directs domestic and foreign policy, civil administration, and
the armed forces (subject to Articles 87 and 88). It issues regulations
within the limits set by law.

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
cross_refs_out: []
cross_refs_in: []
```

The administration of the judiciary is conducted by a National Council of
the Judiciary, composed of judges elected by their peers and additional
members elected by the National Assembly by a qualified majority. The Council
appoints judges and decides on their assignment, discipline, and promotion.
Members' terms are fixed by law before election and cannot subsequently be
extended. After term expiry, parliamentary members continue until their
successors take office unless they resign or are lawfully removed. The
three-fifths election threshold applies one year after term expiry or an
earlier vacancy, regardless of continued service, until a successor takes
office. Nominations precede term expiry or follow an earlier vacancy within
thirty days; votes follow within thirty days and recur after unsuccessful
votes. There is no further threshold reduction.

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

The legal profession is independent. Lawyers and bar associations operate
on the basis of self-regulation under conditions set by law.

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
cross_refs_out: []
cross_refs_in: [101]
```

Justices are elected by the National Assembly by a two-thirds majority, from
candidates put forward by a nominating body in which judges elected by their
peers form the majority, for a non-renewable term of nine years. One-third of
the Court is renewed every three years. Justices must be jurists of high
standing. The regular nine-year term attaches to the seat, with replacements
serving only the unexpired portion; neither delay nor continued service moves
the three-year renewal dates. After term expiry, a justice continues until the
successor takes office unless the justice resigns or is lawfully removed.
The three-fifths threshold applies one year after term expiry or an earlier
vacancy, regardless of continued service, until a successor takes office.
Nominations precede term expiry or follow an earlier vacancy within thirty
days; votes follow within thirty days and recur after unsuccessful votes.
There is no further threshold reduction.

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
hungarian_baseline: yes
length: long
cross_refs_out: [69]
cross_refs_in: [42]
```

The Constitutional Court rules on the conformity of laws and other legal
acts with this Constitution; on individual constitutional complaints; on
disputes between state organs over their constitutional powers; on the
constitutionality of political parties; and on other matters expressly
conferred upon it by this Constitution.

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
    article: 28(2)
    why: municipal self-government as constitutional guarantee
  - country: ES
    article: 137, 140
    why: territorial self-government plus autonomy
  - country: IT
    article: 118
    why: subsidiarity as the principle of competence assignment
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Local communities have the right of self-government. They administer their
affairs through elected councils within the framework of law. Public
responsibilities are exercised, so far as practicable, by the level of
government closest to the citizen at which they can be discharged effectively.

```yaml
id: 72
slug: local-authorities-and-organs
title: Local authorities and their organs
part: X — Local Self-Government
topics: [local-government]
primary_sources:
  - country: PL
    article: 164-165
    why: tiered local government with elected councils
  - country: PT
    article: 235-243
    why: detailed but flexible local structure
  - country: AT
    article: 108
    why: capital with combined municipal and county-tier functions (Vienna model)
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

Hungary is divided into municipalities and counties. Each local community
has a representative body elected by universal, equal, direct, and secret
suffrage for a term of five years, and a mayor or president of the council
elected as set out in law.
The capital, Budapest, is a municipality that also performs the functions of
a county; its division into districts is set out in law.

```yaml
id: 73
slug: local-powers
title: Powers and competences of local government
part: X — Local Self-Government
topics: [local-government]
primary_sources:
  - country: DE
    article: 28(2)
    why: open competence within law plus enumerated tasks
  - country: PT
    article: 235-243
    why: comprehensive local competences
  - country: JP
    article: 95
    why: a law aimed at a single community requires that community's consent (anti-targeting)
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [101]
```

Local governments manage local public affairs within their territory,
including local services, planning, local taxes within the limits of law,
and other matters conferred on them by law. The boundaries of a local
community may not be altered without consulting the community concerned. A
law directed at a single named local community has no effect without that
community's consent.

```yaml
id: 74
slug: local-finances-and-supervision
title: Local finances and supervision
part: X — Local Self-Government
topics: [local-government, public-finances-and-fiscal-rules]
primary_sources:
  - country: PL
    article: 167-168
    why: adequate revenues and equalization
  - country: PT
    article: 238-242
    why: local resources plus state supervision limited to legality
  - country: GR
    article: 102
    why: supervision consists exclusively in review of legality and may not impede initiative
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Local governments dispose of their own revenues and receive transfers from
the central budget sufficient, as determined under criteria set out in law,
to perform their tasks. State supervision of local governments is limited to
verification of legality.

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
    why: "statutory independent constituency recommendations adapted into a separate constitutional boundary body"
    url: https://revisedacts.lawreform.ie/eli/2022/act/30/revised/en/html
hungarian_baseline: partial
length: medium
cross_refs_out: [38]
cross_refs_in: [43]
```

Independent National Election and Boundary Commissions administer votes and draw population-equal, territorially coherent constituencies. Cardinal law secures their independence. Changes to the Article 38 electoral system, including boundaries, apply only at elections at least one year after promulgation; an earlier poll uses prior rules. The same applies to local electoral-law changes. Only a published Constitutional Court decision may authorize earlier application strictly necessary to remedy an established constitutional violation while preserving free and fair elections.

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
    article: 109
    why: principles of budgetary autonomy plus stability obligations
  - country: PT
    article: 105-107
    why: principles of taxation and budget
  - country: IT
    article: 81
    why: a law creating new expenditure shall identify the resources to cover it
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

Public revenues and expenditures rest on principles of legality, equity,
transparency, and sustainability. Every body managing public funds or public
property shall account publicly for its management. The principles of taxation
are set by law, under which every person contributes according to ability. A
law that creates or increases a public expenditure shall identify the resources
to meet it, as verified under the procedure set out in law.

```yaml
id: 80
slug: state-budget-rules
title: The state budget
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules]
primary_sources:
  - country: DE
    article: 110, 114
    why: detailed but flexible budget framework
  - country: PL
    article: 219-225
    why: clear annual budget cycle
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: []
```

The Government prepares the draft state budget and the final accounts.
The National Assembly adopts the state budget and approves the final accounts
by law. Detailed rules are set out in law.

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

The National Bank of Hungary is the central bank, independent in performing its statutory mandate consistently with EU law. Public-sector credit, direct public-debt purchases and other monetary financing prohibited by EU law are barred, respecting its exceptions. Realized profit distribution remains possible only under law and EU law while preserving financial independence.

```yaml
id: 83
slug: state-audit-office
title: The State Audit Office
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules, ombudsman-and-oversight-bodies]
primary_sources:
  - country: AT
    article: 122
    why: Rechnungshof — parliamentary election of a non-renewable presidency
  - country: RO
    article: 140
    why: nine-year non-renewable terms with judge-equivalent independence
  - country: DE
    article: 114
    why: independent audit of federal finances; members enjoy judicial independence
  - country: PL
    article: 202-207
    why: Supreme Audit Office with clear mandate
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
```

The State Audit Office is the supreme financial and audit body of the
National Assembly. Its president is elected by a two-thirds majority of the
members of the National Assembly for a non-renewable term of nine years.
After term expiry, the president continues until the successor takes office
unless the president resigns or is lawfully removed. The three-fifths threshold
applies one year after term expiry or an earlier vacancy, regardless of
continued service, until a successor takes office. Law provides timely
nominations and independent continuity during absence or vacancy; the
Assembly votes within thirty days of nomination and every thirty days after
an unsuccessful vote. There is no further threshold reduction.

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
cross_refs_out: []
cross_refs_in: []
```

The Commissioner for Fundamental Rights protects the fundamental rights of
persons and investigates complaints against public authorities; any person
may apply to the Commissioner. The Commissioner is elected by the National
Assembly by a two-thirds majority for a non-renewable term of six years, is
independent in the exercise of the mandate, reports annually, and may apply
to the Constitutional Court (the law may not impose prior conditions). The
Commissioner continues after term expiry until the successor takes office,
unless the Commissioner resigns or is lawfully removed. The three-fifths
threshold applies one year after term expiry or an earlier vacancy, regardless
of continued service, until a successor takes office. Law provides timely
nominations and independent continuity during absence or vacancy; the
Assembly votes within thirty days of nomination and every thirty days after
an unsuccessful vote. There is no further threshold reduction.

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
title: Independent regulatory authorities
part: XIII — Independent Oversight Bodies
topics: [ombudsman-and-oversight-bodies, misc-provisions]
primary_sources:
  - country: PT
    article: "39"
    why: "independent media-regulation model; extension to other regulatory fields and the draft composition rule are adaptations"
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43]
```

Independent regulatory authorities may be established by cardinal Act for
sectors requiring expertise and insulation from short-term political
pressures, including media, competition, electronic communications, and
financial supervision. Their independence is guaranteed by law. The cardinal
Act guarantees, through composition, terms, and staggered renewal, that no
single political force can determine an authority's decisions.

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
cross_refs_in: [24, 43, 50, 58, 89, 91, 96, 101]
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

An exception ends on declared expiry, Assembly decision or disappearance of its
grounds; only the Assembly may prolong it under Article 88(2). A declaration
alone does not postpone voting. For an Assembly-declared or confirmed exception,
two-thirds of all members may postpone only elections that cannot be free and
fair, seeking the Election Commission's public assessment and explaining why
adaptations would not suffice. Local postponement is territorial; national
postponement requires impossibility of the vote as a whole. Once the grounds
cease, the postponement ends; a ninety-day preparation period follows, with
polling by day 120 and the Election Commission fixing the date within five days.
Only affected mandates extend until successors take office. During a temporary
declaration the Election Commission may defer unsafe polling to a specified
date no later than fifteen days after the original polling date, without
repetition on substantially identical grounds or an automatic ninety-day period.
Only the affected mandates extend until successors take office. The Constitutional Court reviews both kinds of postponement within five
days and may suspend or order protective measures. On annulment it orders an
adequate timetable with voting within sixty days and continuity only of the
affected mandates until successors take office; a fresh postponement needs new
grounds and an Assembly decision. Exceptional measures lapse on termination
unless a law, subject to ordinary constitutional limits, continues them.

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

This Constitution may be amended on the initiative of the President, the
Government, or one-fifth of the members of the National Assembly. An
amendment requires adoption by a two-thirds majority of all members of the
National Assembly in two successive readings separated by at least sixty
days. Where an amendment affects the provisions enumerated in Article 97
(other than to extend their protection), or alters this Article 96, or alters
Article 38 (electoral system), or extends the matters reserved to a cardinal
Act under Article 43, it shall in addition be submitted to a national
referendum and is adopted only if approved by a majority of the valid votes
and by at least one-third of all registered voters. No amendment may be
initiated or adopted during a state of exception. An adopted amendment is transmitted and promulgated under Article 42. The
transmission period begins after the second reading, or, where a referendum is
required, publication of the final approving referendum result. The President
cannot return an amendment. Article 42's referral rights, filing periods,
promulgation deadlines and Speaker backstop apply; review concerns constitutional
amendment procedure and Article 97. A defective amendment cannot be promulgated;
any corrected proposal repeats Article 96, including a required referendum.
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

Laws and other legal acts in force on the date this Constitution enters
into force remain in force to the extent that they are not contrary to it.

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
Assembly (Article 38), and the bridging of laws in force that are directed at
a single named local community (Article 73). It shall also provide for the
review, for conformity with this Constitution, of the cardinal Acts in force
on that day; the cardinal Acts that Articles 81 and 88 require are confirmed
or replaced before entry into force, and any Act not confirmed within the
period it fixes ceases to have effect.
