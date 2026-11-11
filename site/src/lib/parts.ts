// Hungarian names for each Part, keyed by Roman numeral. Transcribed from the
// assembled Hungarian master (alkotmany.md) so the site never invents
// terminology that could drift from the translation.
export const PART_HU: Record<string, string> = {
  I: 'Alapvető rendelkezések',
  II: 'Alapvető jogok és szabadságok',
  III: 'Szociális, gazdasági és kulturális jogok és államcélok',
  IV: 'Kötelességek és állampolgárság',
  V: 'Az Országgyűlés',
  VI: 'A köztársasági elnök',
  VII: 'A Kormány',
  VIII: 'Az igazságszolgáltatás',
  IX: 'Az Alkotmánybíróság',
  X: 'A helyi önkormányzatok',
  XI: 'Választások és közvetlen demokrácia',
  XII: 'A közpénzügyek',
  XIII: 'A független ellenőrző szervek',
  XIV: 'Honvédelem és különleges jogrend',
  XV: 'Nemzetközi kapcsolatok és európai uniós tagság',
  XVI: 'Az Alkotmány módosítása',
  XVII: 'Záró és átmeneti rendelkezések',
};

export interface ParsedPart {
  roman: string;
  en: string;
  hu: string;
}

/** Split a `part:` value like "I — Foundational Provisions" into roman + names. */
export function parsePart(part: string): ParsedPart {
  const trimmed = part.trim();
  if (trimmed === 'Preamble') return { roman: '', en: 'Preamble', hu: 'Preambulum' };
  const [romanRaw, ...rest] = trimmed.split('—');
  const roman = romanRaw.trim();
  const en = rest.join('—').trim();
  return { roman, en, hu: PART_HU[roman] ?? en };
}
