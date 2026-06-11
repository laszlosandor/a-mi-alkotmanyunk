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
cross_refs_out: [2, 3]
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
    why: "all state authority emanates from the people"
  - country: PL
    article: 4
    why: supreme power vested in the Nation; exercised directly or through representatives
hungarian_baseline: yes
length: short
cross_refs_out: [77]
cross_refs_in: [1]
```

Sovereignty belongs to the People, who exercise it directly through
referendum and indirectly through their elected representatives. No body or
person may appropriate the exercise of sovereign authority.

```yaml
id: 3
slug: rule-of-law-and-constitutional-supremacy
title: Rule of law and constitutional supremacy
part: I — Foundational Provisions
topics: [structure-of-government-separation-of-powers, the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 20(3)
    why: "legislature bound by constitutional order; executive and judiciary by law and justice"
  - country: PL
    article: 8
    why: "the Constitution is the supreme law of the Republic"
hungarian_baseline: partial
length: short
cross_refs_out: [66, 68]
cross_refs_in: [1]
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
    article: 2
    why: consolidated single-article model for symbols, capital, and motto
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
cross_refs_out: [8]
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
    article: 16
    why: protection against arbitrary deprivation; extradition limits
  - country: PL
    article: 34-36
    why: citizenship by descent, naturalization, protection abroad
hungarian_baseline: yes
length: short
cross_refs_out: [33]
cross_refs_in: [33]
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
cross_refs_out: [24]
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
cross_refs_out: [24]
cross_refs_in: [5, 31]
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
    why: right to life and to physical integrity, free development
  - country: PT
    article: 24-25
    why: explicit prohibition of torture and inhuman treatment
hungarian_baseline: yes
length: short
cross_refs_out: [24]
cross_refs_in: [24, 35]
```

Every person has the right to life and to the integrity of person and mind.
No person may be subjected to torture or to inhuman or degrading treatment or
punishment. The death penalty is prohibited.

```yaml
id: 10
slug: personal-liberty
title: Personal liberty and security
part: II — Fundamental Rights and Freedoms
topics: [fundamental-rights-and-freedoms]
primary_sources:
  - country: DE
    article: "2(2), 104"
    why: deprivation only on legal basis and with judicial control
  - country: FI
    article: 7
    why: clear procedural protections
hungarian_baseline: yes
length: medium
cross_refs_out: [20, 24]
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
    article: "10, 13"
    why: secrecy of correspondence; inviolability of the home
  - country: FI
    article: 10
    why: integrated treatment of privacy, communications, and the home
hungarian_baseline: yes
length: medium
cross_refs_out: [12, 24]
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
cross_refs_out: [85]
cross_refs_in: [11]
```

Every person has the right to the protection of personal data concerning
them. Personal data shall be processed only on the basis of consent or another
lawful basis provided by law, and subject to supervision by an independent
authority.

```yaml
id: 13
slug: freedom-of-conscience-and-religion
title: Freedom of conscience, religion, and belief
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

Every person has the right to freedom of thought, conscience, religion, and
belief, including the right to change conviction and to manifest it in worship,
teaching, practice, and observance. The State is neutral in matters of
religion and belief and does not establish any of them. Religious communities
operate freely under law. The right of conscientious objection is recognized
under conditions set by law.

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
    article: "Freedom of Press Act / Fundamental Law on Freedom of Expression"
    why: gold standard for media pluralism and protection of sources
hungarian_baseline: partial
length: medium
cross_refs_out: [24]
cross_refs_in: []
```

Every person has the right to freely express opinions in speech, writing,
image, or any other form. The freedom and pluralism of the press are
guaranteed. There shall be no prior censorship. The protection of journalistic
sources is guaranteed by law. Public broadcasting shall serve the public
interest and operate independently of political control. Every person has the
right of access to data of public interest held by public authorities,
subject to limits set by law.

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
cross_refs_out: [24]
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
cross_refs_out: [24]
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
    why: movement, residence, and entry/exit
  - country: PL
    article: 52
    why: freedom of movement plus right to leave and return
hungarian_baseline: yes
length: short
cross_refs_out: [24]
cross_refs_in: []
```

Every person lawfully present in Hungary has the right to move freely and
choose residence. Every Hungarian citizen has the right to leave the country
and to return.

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
cross_refs_out: [24]
cross_refs_in: []
```

The right to property is guaranteed. Property entails social obligations.
Expropriation is permitted only in the public interest, on the basis of law,
and with prompt and fair compensation. The right of inheritance is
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
cross_refs_out: [24, 27]
cross_refs_in: [27]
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
    article: "19(4), 103"
    why: effective remedy plus procedural guarantees
  - country: ECHR
    article: "6, 13"
    why: convention-aligned wording for predictable interpretation
hungarian_baseline: yes
length: long
cross_refs_out: [24, 60, 61]
cross_refs_in: [10]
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
cross_refs_out: [24]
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
    article: "33, 38"
    why: equal access to public office; universal suffrage
  - country: PT
    article: 48-50
    why: comprehensive treatment of political participation
hungarian_baseline: yes
length: medium
cross_refs_out: [75, 77]
cross_refs_in: [75]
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
cross_refs_out: [84]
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
    why: non-derogable rights floor
hungarian_baseline: partial
length: medium
cross_refs_out: [7, 9, 13, 21, 88, 89]
cross_refs_in: [7, 8, 9, 10, 11, 13, 14, 15, 16, 17, 18, 19, 20, 21, 89]
```

Fundamental rights may be limited only by law, in pursuit of a legitimate aim
recognized by this Constitution, where the limitation is necessary and
proportionate. A law limiting a fundamental right applies generally and not to
a single case. The essential content of a fundamental right may not be
restricted. Notwithstanding any state of exception declared under Article 88,
the rights set out in Article 7 (human dignity), Article 9 (life and integrity,
including the prohibition of torture), Article 13 (freedom of conscience and
religion), and Article 21 (legality in criminal matters) may not be suspended
or limited. Rights addressed to citizens are addressed to nationals of other
member states of the European Union and to other foreigners only as expressly
provided by this Constitution or by treaties binding on Hungary.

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
    article: "4, 35-40"
    why: comprehensive treatment with social-republican framing
  - country: ES
    article: 35
    why: right to work plus dignity and remuneration
hungarian_baseline: yes
length: medium
cross_refs_out: [19]
cross_refs_in: [19]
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
    article: 18
    why: protection of family without exclusive definition
hungarian_baseline: yes
length: short
cross_refs_out: [30]
cross_refs_in: [30]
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
cross_refs_out: [29]
cross_refs_in: [29]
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
cross_refs_out: [8]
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
    article: "Charter for the Environment"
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
cross_refs_out: [6]
cross_refs_in: [6]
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
    article: 16a
    why: clear rules on residence and protection
  - country: ES
    article: 13
    why: foreigners enjoy public freedoms under treaty and law
hungarian_baseline: partial
length: short
cross_refs_out: [35]
cross_refs_in: [35]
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
cross_refs_out: [9, 34]
cross_refs_in: [34]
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
cross_refs_out: [38, 39]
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
    article: "38, 39"
    why: universal suffrage; fixed term
  - country: ES
    article: 68
    why: detailed electoral framework reserved to ordinary law
hungarian_baseline: yes
length: medium
cross_refs_out: [43, 75]
cross_refs_in: [37, 43, 75, 76, 96, 101]
```

Members of the National Assembly are elected for a term of four years by
universal, equal, direct, and secret suffrage. The electoral system shall be
proportional or mixed, set out in a cardinal Act (Article 43). The participation of the
nationalities living in Hungary in the work of the National Assembly is
guaranteed, as set out in the cardinal Act.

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
cross_refs_in: [37]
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
    article: "39, 40"
    why: short, functional treatment
  - country: PL
    article: 109-112
    why: parallel articles on quorum, presiding, rules of procedure
hungarian_baseline: yes
length: medium
cross_refs_out: [43]
cross_refs_in: []
```

The National Assembly meets in ordinary session as set out in its rules of
procedure, and may be convened in extraordinary session; at the request of
one-fifth of the members the Speaker convenes an extraordinary session within
fifteen days. Its
sittings are public; a sitting may be closed only in the cases set out in the
rules of procedure, by a two-thirds majority of all the members. The rules of
procedure are adopted by the National Assembly itself. Decisions are taken by a
majority of votes cast, except where this Constitution or a cardinal Act (Article 43)
requires a higher majority.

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
cross_refs_out: [43, 44, 45, 50, 66, 78]
cross_refs_in: [50, 96]
```

Legislation may be initiated by the Government, any member, a committee, or
by citizens under the conditions set out in Article 78. Laws are adopted by
the National Assembly. The President of the Republic promulgates the law
within fifteen days, or — once per law — returns it to the National Assembly
with reasoned objections or refers it to the Constitutional Court. One-third
of the members may likewise refer an adopted law to the Constitutional Court
before promulgation, decided as a priority matter with promulgation suspended
meanwhile. Where the President
neither promulgates nor acts within the fifteen days, the Speaker signs and
promulgates the law.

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
    article: "T (2011 Fundamental Law)"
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
cross_refs_out: [80]
cross_refs_in: [42, 80]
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
cross_refs_out: [92, 93, 94]
cross_refs_in: [42, 50]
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
    article: "43, 67, 68"
    why: questioning, no-confidence, confidence vote
  - country: ES
    article: 108-114
    why: well-organized accountability mechanisms
hungarian_baseline: partial
length: medium
cross_refs_out: [57, 58]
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
    why: dissolution only on failed confidence vote
  - country: ES
    article: 115
    why: dissolution power balanced with cooling-off
hungarian_baseline: partial
length: short
cross_refs_out: [50, 57]
cross_refs_in: [50, 57]
```

The term of the National Assembly ends with the convening of the new
National Assembly after a general election. The President may dissolve the
National Assembly only in the cases set out in this Constitution.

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
    article: 54
    why: oath of office before parliament; status formulation
hungarian_baseline: yes
length: medium
cross_refs_out: [49, 50]
cross_refs_in: [101]
```

The President of the Republic is the head of state, represents the unity of
the nation, and stands guardian for this Constitution. The President is
elected by the National Assembly for a term of five years, by a majority of
two-thirds of all the members; from the third ballot a majority of all the
members suffices. Before assuming
office the President takes the oath of office before the National Assembly;
the text of the oath is set out in law.

```yaml
id: 49
slug: president-term-and-replacement
title: Term and replacement of the President
part: VI — The President of the Republic
topics: [the-executive]
primary_sources:
  - country: DE
    article: "54(2), 57"
    why: term limit and acting president
  - country: IT
    article: 86
    why: continuity through acting president
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [48]
```

The President may be re-elected once. In case of vacancy or incapacity, the
Speaker of the National Assembly exercises the President's functions until a
new President is elected or the incapacity ceases.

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
cross_refs_in: [42, 47, 48]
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

Acts of the President require the countersignature of the Prime Minister or
the responsible Minister, except for acts expressly enumerated in this
Constitution. Countersigned acts engage the responsibility of the
countersigning member of the Government.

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
cross_refs_out: [66, 68]
cross_refs_in: []
```

The President may be removed only by decision of the Constitutional Court on
the initiative of two-thirds of the members of the National Assembly, for
grave violation of this Constitution or commission of a serious offence.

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
    article: "62, 65"
    why: clear distinction between Chancellor and Ministers
  - country: ES
    article: 97-98
    why: government as executive of policy and administration
hungarian_baseline: yes
length: short
cross_refs_out: [55, 56]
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
cross_refs_out: [55, 57]
cross_refs_in: []
```

After parliamentary elections, the President proposes a candidate for Prime
Minister to the National Assembly. The candidate is elected on the absolute
majority of members. Failing election on three attempts within sixty days, the
National Assembly is dissolved. The sixty-day duration synthesises the German
14-day stages and the Spanish two-month outer envelope, and may be shortened
(only) by law. The period and the duty to dissolve are suspended during a
state of exception.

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
cross_refs_out: [56]
cross_refs_in: [53, 54]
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
    article: "65, 65a"
    why: minister responsibility within department; collective coordination
  - country: NL
    article: 44
    why: ministries established by Royal Decree
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [53, 55]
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
cross_refs_out: [47]
cross_refs_in: [46, 47, 54]
```

The National Assembly may express no confidence in the Prime Minister only
by electing a successor by an absolute majority of its members. On such
election, the Prime Minister submits the resignation of the Government, and
the successor takes office.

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
cross_refs_in: [46]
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
    article: "92, 97"
    why: judicial power vested in courts; judicial independence
  - country: IT
    article: 101-104
    why: judges subject only to the law; autonomous order
hungarian_baseline: yes
length: medium
cross_refs_out: [61, 62, 63]
cross_refs_in: [20]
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
    article: "117, 123"
    why: organization plus highest tribunal
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [20, 60]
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
cross_refs_out: [63]
cross_refs_in: [60, 64]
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
cross_refs_in: [60, 62, 64]
```

The administration of the judiciary is conducted by a National Council of
the Judiciary, composed of judges elected by their peers and additional
members elected by the National Assembly by a qualified majority. The Council
appoints judges and decides on their assignment, discipline, and promotion.
A member elected by the National Assembly remains in office until the
successor takes office; after a year's vacancy the election threshold falls
to three-fifths of all members.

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
cross_refs_out: [62, 63]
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
    article: "12 (in conjunction with case law)"
    why: independent profession constitutionally protected
  - country: PT
    article: 208
    why: lawyers as independent collaborators with the administration of justice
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
    article: "24 (2011 Fundamental Law)"
    why: 15-justice composition retained as the "kept" shell per hungarian-baseline §6e
  - country: DE
    article: 93-94
    why: two-thirds election majority; non-renewable single term
  - country: ES
    article: 159
    why: staggered renewal by thirds every three years
hungarian_baseline: yes
length: medium
cross_refs_out: [67, 68]
cross_refs_in: [3, 42, 52, 101]
```

The Constitutional Court is the body that interprets and protects this
Constitution. It consists of fifteen justices.

```yaml
id: 67
slug: constitutional-court-election
title: Election and term of justices
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 94
    why: split election between two chambers (adapted for unicameral)
  - country: ES
    article: 159
    why: qualified majority requirement
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: [66, 101]
```

Justices are elected by the National Assembly by a two-thirds majority, from
candidates put forward by a nominating body in which judges elected by their
peers form the majority, for a non-renewable term of nine years. One-third of
the Court is renewed every three years. Justices must be jurists of high
standing. A justice remains in office until the successor takes office; after
a year's vacancy the election threshold falls to three-fifths of all members.

```yaml
id: 68
slug: constitutional-court-jurisdiction
title: Jurisdiction of the Constitutional Court
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 93
    why: comprehensive enumerated jurisdiction
  - country: ES
    article: 161-162
    why: clear list of competences and standing
hungarian_baseline: yes
length: long
cross_refs_out: [69, 70]
cross_refs_in: [3, 52, 66]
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
    article: "93, 94"
    why: individual complaint as central feature
  - country: ES
    article: 162-163
    why: standing rules and referral by ordinary judges
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [43, 68]
```

Detailed rules of procedure are set out in a cardinal Act. Every person whose
fundamental right has been violated by a final judicial or administrative
decision may bring an individual constitutional complaint after exhausting
ordinary remedies. Abstract review of a law may be requested by one-fifth of
the members of the National Assembly, the President of the Republic, the
Government, or the Commissioner for Fundamental Rights; the cardinal Act may
widen but not narrow this standing.

```yaml
id: 70
slug: constitutional-court-decisions
title: Effects of decisions of the Constitutional Court
part: IX — The Constitutional Court
topics: [the-judiciary-and-constitutional-court]
primary_sources:
  - country: DE
    article: 94(2)
    why: binding effect on all authorities
  - country: ES
    article: 164
    why: clear distinction between general and inter partes effect
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [68]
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
    article: "137, 140"
    why: territorial self-government plus autonomy
hungarian_baseline: yes
length: short
cross_refs_out: [72, 73]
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
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [71]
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
hungarian_baseline: yes
length: medium
cross_refs_out: [74]
cross_refs_in: [71, 101]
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
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: [73]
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
    article: "96, 97"
    why: parallel treatment of universality and secrecy
hungarian_baseline: yes
length: short
cross_refs_out: [22, 38, 76]
cross_refs_in: [22, 38]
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
    article: 113
    why: independent electoral commission
  - country: PL
    article: "100, 101"
    why: independent administration plus electoral disputes
  - country: IE
    article: "Constituency Commission Act (statutory floor, constitutionalised)"
    why: independent boundary commission (PLAN §7 watchlist)
  - country: NL
    article: 53
    why: independent constituency design within parliamentary control
hungarian_baseline: partial
length: medium
cross_refs_out: [38]
cross_refs_in: [43, 75]
```

Elections and referenda are administered by an independent National Election
Commission. The Commission's composition guarantees its independence from
political authorities, as set out in a cardinal Act. The drawing of
constituency boundaries is conducted by an independent Boundary Commission
established under the same Act, on the basis of population and
territorial-coherence criteria fixed by this Constitution. Any cardinal Act
regulating the electoral system, including constituency boundaries, takes
effect no earlier than one year after its promulgation; it may not be amended
within twelve months before a general election. The same cycle lock applies
to a law regulating local elections, relative to a local election.

```yaml
id: 77
slug: referendum
title: Referendum
part: XI — Elections and Direct Democracy
topics: [elections-and-referenda]
primary_sources:
  - country: HU
    article: "8 (2011 Fundamental Law)"
    why: existing Hungarian quorum and exclusions retained (hungarian-baseline §6e)
  - country: IT
    article: 75
    why: abrogative referendum with quorum
  - country: IE
    article: 47
    why: cleanest referendum model in the peer pool
  - country: CH
    article: "various"
    why: mature direct democracy as inspiration, scaled down
hungarian_baseline: yes
length: medium
cross_refs_out: [97]
cross_refs_in: [2, 22]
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
hungarian_baseline: yes
length: short
cross_refs_out: [80, 81, 82, 83]
cross_refs_in: []
```

Public revenues and expenditures rest on principles of legality, equity,
transparency, and sustainability. The principles of taxation are set by law,
under which every person contributes according to ability. A law that creates
or increases a public expenditure shall identify the resources to meet it, as
verified under the procedure set out in law.

```yaml
id: 80
slug: state-budget-rules
title: The state budget
part: XII — Public Finances
topics: [public-finances-and-fiscal-rules]
primary_sources:
  - country: DE
    article: "110, 114"
    why: detailed but flexible budget framework
  - country: PL
    article: 219-225
    why: clear annual budget cycle
hungarian_baseline: yes
length: medium
cross_refs_out: [44]
cross_refs_in: [44, 79]
```

The Government prepares the draft state budget and the final accounts.
Their adoption by the National Assembly follows the procedure set out in
Article 44. Detailed rules are set out in law.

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
    article: "fiscal pact compatibility"
    why: EU-compatible fiscal discipline
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: [43, 79, 101]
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
    article: 149(1)(11)
    why: independence within EU framework
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [79]
```

The National Bank of Hungary is the central bank of the State. It is
independent in the performance of its mandate, which is set out in law in
conformity with the obligations of Hungary under European Union law. The Bank
may not finance public expenditure.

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
    why: independent audit of federal finances
  - country: PL
    article: 202-207
    why: Supreme Audit Office with clear mandate
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: [79]
```

The State Audit Office is the supreme financial and audit body of the
National Assembly. Its president is elected by a two-thirds majority of the
members of the National Assembly for a non-renewable term of nine years, and
remains in office until the successor takes office; after a year's vacancy
the election threshold falls to three-fifths of all members.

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
    why: comprehensive ombudsman with broad mandate
  - country: PT
    article: 23
    why: ombudsman as guarantor of fundamental rights
hungarian_baseline: yes
length: medium
cross_refs_out: []
cross_refs_in: [23]
```

The Commissioner for Fundamental Rights protects the fundamental rights of
persons and investigates complaints against public authorities; any person
may apply to the Commissioner. The Commissioner is elected by the National
Assembly by a two-thirds majority for a non-renewable term of six years, is
independent in the exercise of the mandate, reports annually, and may apply
to the Constitutional Court (the law may not impose prior conditions). The
Commissioner remains in office until the successor takes office; after a
year's vacancy the election threshold falls to three-fifths of all members.

```yaml
id: 85
slug: specialized-commissioners
title: Specialized commissioners
part: XIII — Independent Oversight Bodies
topics: [ombudsman-and-oversight-bodies, fundamental-rights-and-freedoms]
primary_sources:
  - country: PL
    article: "Commissioner for Children's Rights (Art. 72)"
    why: independent body with focused mandate
  - country: EU GDPR
    article: "51 et seq."
    why: structural independence for data protection
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [12, 43]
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
  - country: ES
    article: "103, 149"
    why: independent authorities under law
  - country: IT
    article: "various, as developed in practice"
    why: jurisprudential basis for independent agencies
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
    article: "87a, 65a"
    why: armed forces under civilian control
  - country: PT
    article: 273-276
    why: clear principles for national defence
hungarian_baseline: yes
length: short
cross_refs_out: [88, 89]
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
    why: three-tier model (alarm / exception / siege) — directly adopted
  - country: DE
    article: "80a, 115a, 115c-115k"
    why: graduated parliamentary controls; Joint Committee design as fall-back; non-derogable rights floor
hungarian_baseline: partial
length: long
cross_refs_out: [89, 90, 91]
cross_refs_in: [24, 43, 50, 58, 87, 89, 96, 101]
```

The National Assembly may declare a state of war, a state of emergency, or
a state of natural disaster, each defined by a cardinal Act. Declarations require a
two-thirds majority of the members of the National Assembly. Where the
Speaker certifies that the National Assembly cannot be convened in time, the
President may declare a temporary state of exception, which lapses unless
confirmed within fifteen days by the same two-thirds majority.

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
cross_refs_out: [24, 88, 90]
cross_refs_in: [24, 43, 87, 88]
```

During a state of exception, the Government may, on the basis of the cardinal
Act provided for in Article 88, take measures necessary to
address the emergency, including measures limiting fundamental rights as
permitted by Article 24. The non-derogable rights set out in Article 24 may
not be suspended. The National Assembly may not be dissolved during a state
of exception.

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
    why: limits on duration and content of a state of exception
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43, 88, 89]
```

The Constitutional Court continues to exercise its full jurisdiction during
a state of exception. Measures taken during a state of exception are subject
to judicial review on their conformity with this Constitution. The
Constitutional Court decides on the review of a declaration as a priority
matter.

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
    why: maximum duration and renewal limits
hungarian_baseline: partial
length: short
cross_refs_out: []
cross_refs_in: [43, 88]
```

A state of exception terminates upon expiry of its term, upon decision of
the National Assembly, or when the conditions justifying it cease. No general
election, local election, or referendum may be held during a state of exception or within
ninety days after its termination; an electoral term expiring in that period
is extended until the election is held. Measures taken during a state of
exception cease to have effect on its termination, unless specifically
continued by law.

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
cross_refs_out: [93]
cross_refs_in: [45]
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
cross_refs_out: []
cross_refs_in: [45, 92]
```

International treaties ratified by Hungary form part of its legal order and
have precedence over conflicting ordinary law, in accordance with their
terms.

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
hungarian_baseline: yes
length: long
cross_refs_out: []
cross_refs_in: [43, 45]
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
cross_refs_in: []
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
initiated or adopted during a state of exception. An adopted amendment is
promulgated under Article 42, after the referendum where one is required.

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
cross_refs_in: [77, 96]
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
    article: "Final Provisions"
    why: clear repeal of prior constitutional norms
  - country: PT
    article: "Final and Transitional Provisions"
    why: phased entry into force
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
  - country: ES
    article: "Transitional Provision 1"
    why: preservation of laws not contrary to new constitution
  - country: PT
    article: "Article 290"
    why: continuity subject to constitutional conformity
hungarian_baseline: yes
length: short
cross_refs_out: []
cross_refs_in: []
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
    article: "Transitional Provisions"
    why: orderly transition of incumbents
  - country: PT
    article: "Articles 295-296"
    why: phased renewal of officeholders
hungarian_baseline: partial
length: medium
cross_refs_out: []
cross_refs_in: []
```

Officeholders elected or appointed under prior law continue in office until
the expiry of their term or until their successors are designated under
this Constitution, whichever is sooner. The procedures of this Constitution
apply to all elections and appointments occurring after its entry into force.

```yaml
id: 101
slug: transitional-measures
title: Transitional measures
part: XVII — Final and Transitional Provisions
topics: [transitional-provisions]
primary_sources:
  - country: PT
    article: "Articles 292-299"
    why: detailed transitional regime
  - country: ES
    article: "Transitional Provision 9"
    why: staggered first appointments to the Constitutional Court
  - country: PL
    article: "236-243"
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
