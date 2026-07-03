// Site-wide constants. One place for the repo coordinates so the landing CTA,
// the footer, the edit links and the issue-form deep links can never drift.
export const REPO = 'laszlosandor/uj-magyar-alkotmany';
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
 * Where a colophon country code should link (ARCHITECTURE §5): the source
 * constitution's page on the Constitute Project, or the official text for
 * the treaty-type sources. Slugs verified against constituteproject.org
 * (HTTP 200) on 2026-07-03. HU is deliberately unlinked: the frontmatter
 * cites the 1949/1989 baseline, and Constitute only carries the 2011
 * Fundamental Law — linking it would misattribute the source.
 */
const CONSTITUTE = (slug: string) =>
  `https://www.constituteproject.org/constitution/${slug}`;

export const SOURCE_URLS: Record<string, string> = {
  DE: CONSTITUTE('German_Federal_Republic_2014'),
  ES: CONSTITUTE('Spain_2011'),
  PT: CONSTITUTE('Portugal_2005'),
  IT: CONSTITUTE('Italy_2020'),
  PL: CONSTITUTE('Poland_2009'),
  FI: CONSTITUTE('Finland_2011'),
  AT: CONSTITUTE('Austria_2013'),
  IE: CONSTITUTE('Ireland_2019'),
  NL: CONSTITUTE('Netherlands_2008'),
  CZ: CONSTITUTE('Czech_Republic_2013'),
  EE: CONSTITUTE('Estonia_2015'),
  FR: CONSTITUTE('France_2008'),
  GR: CONSTITUTE('Greece_2008'),
  SE: CONSTITUTE('Sweden_2012'),
  CH: CONSTITUTE('Switzerland_2014'),
  JP: CONSTITUTE('Japan_1946'),
  RO: CONSTITUTE('Romania_2003'),
  SK: CONSTITUTE('Slovakia_2017'),
  ECHR: 'https://www.echr.coe.int/european-convention-on-human-rights',
  'EU CFR': 'https://eur-lex.europa.eu/legal-content/HU/TXT/?uri=CELEX:12012P/TXT',
  'EU GDPR': 'https://eur-lex.europa.eu/eli/reg/2016/679/oj/hun',
};
