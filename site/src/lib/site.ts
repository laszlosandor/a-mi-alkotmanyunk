// Site-wide constants. One place for the repo coordinates so the landing CTA,
// the footer, the edit links and the issue-form deep links can never drift.
export const REPO = 'laszlosandor/a-mi-alkotmanyunk';
export const REPO_URL = `https://github.com/${REPO}`;

/** Pre-filled "Szövegjavaslat egy cikkhez" issue form (ARCHITECTURE §7). */
export function javaslatUrl(numLabel: string, titleHu: string): string {
  const params = new URLSearchParams({
    template: 'javaslat.yml',
    title: `Javaslat: ${numLabel}. cikk — ${titleHu}`,
    cikk: numLabel,
  });
  return `${REPO_URL}/issues/new?${params}`;
}

/** GitHub web editor for a repo file (forks automatically for non-members). */
export function editUrl(path: string): string {
  return `${REPO_URL}/edit/main/${path}`;
}

/**
 * Where a "see also" country code links: that constitution on the Constitute
 * Project, or the official text for treaty-type sources. Ids are the in-force
 * versions in Constitute's index (checked 2026-11-09 with
 * scripts/peer_corpus.py). HU defaults to the Fundamental Law. Citations to
 * the earlier Hungarian Constitution carry their own official source URL.
 */
const CONSTITUTE = (slug: string) =>
  `https://www.constituteproject.org/constitution/${slug}?lang=en`;

export const SOURCE_URLS: Record<string, string> = {
  IS: 'https://www.government.is/library/01-Ministries/Prime-Ministrers-Office/constitution_of_iceland.pdf',
  ZA: 'https://www.justice.gov.za/constitution/SAConstitution-web-eng.pdf',
  AT: CONSTITUTE('Austria_2013'),
  BE: CONSTITUTE('Belgium_2025'),
  BG: CONSTITUTE('Bulgaria_2015'),
  CH: CONSTITUTE('Switzerland_2014'),
  CY: CONSTITUTE('Cyprus_2013'),
  CZ: CONSTITUTE('Czech_Republic_2013'),
  DE: CONSTITUTE('German_Federal_Republic_2014'),
  DK: CONSTITUTE('Denmark_1953'),
  EE: CONSTITUTE('Estonia_2015'),
  ES: CONSTITUTE('Spain_2011'),
  FI: CONSTITUTE('Finland_2018'),
  FR: CONSTITUTE('France_2024'),
  GR: CONSTITUTE('Greece_2019'),
  HR: CONSTITUTE('Croatia_2013'),
  HU: CONSTITUTE('Hungary_2016'),
  IE: CONSTITUTE('Ireland_2019'),
  IT: CONSTITUTE('Italy_2020'),
  JP: CONSTITUTE('Japan_1946'),
  LT: CONSTITUTE('Lithuania_2022'),
  // Constitute still carries the 2009 text; the 2023 constitution renumbered every article.
  LU: 'https://legilux.public.lu/eli/etat/leg/constitution/1868/10/17/n1/consolide/20230701',
  LV: CONSTITUTE('Latvia_2018'),
  MT: CONSTITUTE('Malta_2016'),
  NL: CONSTITUTE('Netherlands_2008'),
  NO: CONSTITUTE('Norway_2016'),
  PL: CONSTITUTE('Poland_2009'),
  PT: CONSTITUTE('Portugal_2005'),
  RO: CONSTITUTE('Romania_2003'),
  SE: CONSTITUTE('Sweden_2012'),
  SI: CONSTITUTE('Slovenia_2021'),
  SK: CONSTITUTE('Slovakia_2017'),
  ECHR: 'https://www.echr.coe.int/european-convention-on-human-rights',
  'EU CFR': 'https://eur-lex.europa.eu/legal-content/HU/TXT/?uri=CELEX:12012P/TXT',
  'EU GDPR': 'https://eur-lex.europa.eu/eli/reg/2016/679/oj/hun',
  'EU TFEU': 'https://eur-lex.europa.eu/legal-content/HU/TXT/?uri=CELEX:12016E/TXT',
  ICCPR: 'https://www.ohchr.org/en/instruments-mechanisms/instruments/international-covenant-civil-and-political-rights',
};

/** Reader-facing names for the source codes used in article frontmatter. */
export const SOURCE_NAMES: Record<string, { hu: string; en: string }> = {
  CA: { hu: 'Kanada', en: 'Canada' }, IS: { hu: 'Izland', en: 'Iceland' },
  SG: { hu: 'Szingapúr', en: 'Singapore' }, ZA: { hu: 'Dél-afrikai Köztársaság', en: 'South Africa' },
  AT: { hu: 'Ausztria', en: 'Austria' }, BE: { hu: 'Belgium', en: 'Belgium' },
  BG: { hu: 'Bulgária', en: 'Bulgaria' }, CY: { hu: 'Ciprus', en: 'Cyprus' },
  DK: { hu: 'Dánia', en: 'Denmark' }, LU: { hu: 'Luxemburg', en: 'Luxembourg' },
  LV: { hu: 'Lettország', en: 'Latvia' }, MT: { hu: 'Málta', en: 'Malta' },
  MU: { hu: 'Mauritius', en: 'Mauritius' },
  CH: { hu: 'Svájc', en: 'Switzerland' }, CZ: { hu: 'Csehország', en: 'Czech Republic' },
  DE: { hu: 'Németország', en: 'Germany' }, EE: { hu: 'Észtország', en: 'Estonia' },
  ES: { hu: 'Spanyolország', en: 'Spain' }, FI: { hu: 'Finnország', en: 'Finland' },
  FR: { hu: 'Franciaország', en: 'France' }, GR: { hu: 'Görögország', en: 'Greece' },
  HR: { hu: 'Horvátország', en: 'Croatia' }, HU: { hu: 'Magyarország', en: 'Hungary' },
  IE: { hu: 'Írország', en: 'Ireland' }, IT: { hu: 'Olaszország', en: 'Italy' },
  JP: { hu: 'Japán', en: 'Japan' }, LT: { hu: 'Litvánia', en: 'Lithuania' },
  NL: { hu: 'Hollandia', en: 'Netherlands' }, NO: { hu: 'Norvégia', en: 'Norway' },
  PL: { hu: 'Lengyelország', en: 'Poland' }, PT: { hu: 'Portugália', en: 'Portugal' },
  RO: { hu: 'Románia', en: 'Romania' }, SE: { hu: 'Svédország', en: 'Sweden' },
  SI: { hu: 'Szlovénia', en: 'Slovenia' }, SK: { hu: 'Szlovákia', en: 'Slovakia' },
  ECLSG: { hu: 'Helyi Önkormányzatok Európai Chartája', en: 'European Charter of Local Self-Government' },
  ECHR: { hu: 'Emberi Jogok Európai Egyezménye', en: 'European Convention on Human Rights' },
  ICCPR: { hu: 'Polgári és Politikai Jogok Nemzetközi Egyezségokmánya', en: 'ICCPR' },
  'EU CFR': { hu: 'az Európai Unió Alapjogi Chartája', en: 'EU Charter of Fundamental Rights' },
  'EU GDPR': { hu: 'az Európai Unió adatvédelmi rendelete', en: 'EU GDPR' },
  'EU TFEU': { hu: 'az Európai Unió működéséről szóló szerződés', en: 'Treaty on the Functioning of the EU' },
};
