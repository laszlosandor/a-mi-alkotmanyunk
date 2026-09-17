import { getCollection, type CollectionEntry } from 'astro:content';
import { parsePart } from './parts';
import huSlugs from './slugs-hu.json';

export interface SourceRef {
  country: string;
  article?: string | number;
  why?: string;
  url?: string;
}

export interface Unit {
  /** Hungarian URL slug (from the checked-in crosswalk, slugs-hu.json);
   *  the collection id (English filename) stays available as `fileId`. */
  slug: string;
  fileId: string;
  isPreamble: boolean;
  n: number | null;
  numLabel: string;
  titleHu: string;
  titleEn: string;
  roman: string;
  partHu: string;
  partEn: string;
  sources: SourceRef[];
  refsOut: number[];
  refsIn: number[];
  statusEn: string;
  statusHu?: string;
  baseline?: boolean | string;
  en: CollectionEntry<'en'>;
  hu: CollectionEntry<'hu'>;
}

/** First Markdown heading text of a raw body, or null. */
function firstHeading(body?: string): string | null {
  if (!body) return null;
  const m = body.match(/^\s{0,3}#{1,6}\s+(.+?)\s*$/m);
  return m ? m[1].trim() : null;
}

/** The Hungarian title lives in the body heading ("1. cikk — Az Állam…"); take the part after the dash. */
function huTitle(entry: CollectionEntry<'hu'> | undefined, fallback: string): string {
  const head = firstHeading(entry?.body);
  if (!head) return fallback;
  const parts = head.split('—');
  return (parts.length > 1 ? parts.slice(1).join('—') : parts[0]).trim();
}

/** Load both language layers, merge by filename, and return units ordered Preamble → 1 … 101. */
export async function getUnits(): Promise<Unit[]> {
  const [en, hu] = await Promise.all([getCollection('en'), getCollection('hu')]);
  const huById = new Map(hu.map((e) => [e.id, e]));
  const enIds = new Set(en.map((e) => e.id));
  const orphaned = hu.filter((e) => !enIds.has(e.id));
  if (orphaned.length) throw new Error(`Hungarian entries without English counterparts: ${orphaned.map((e) => e.id).join(', ')}`);

  const units: Unit[] = en.map((e) => {
    const h = huById.get(e.id);
    if (!h) throw new Error(`Missing Hungarian translation for "${e.id}"; refusing to label English text as Hungarian.`);
    const a = e.data.article;
    const isPreamble = String(a).toLowerCase() === 'preamble';
    const n = isPreamble ? null : Number(a);
    const p = parsePart(e.data.part);
    const huSlug = (huSlugs as Record<string, string>)[e.id];
    if (!isPreamble && !huSlug) {
      throw new Error(
        `No Hungarian slug for "${e.id}" — run scripts/generate-hu-slugs.py and commit slugs-hu.json`
      );
    }
    return {
      slug: isPreamble ? e.id : huSlug,
      fileId: e.id,
      isPreamble,
      n,
      numLabel: isPreamble ? '' : String(n),
      titleEn: e.data.title,
      titleHu: isPreamble ? 'Preambulum' : huTitle(h, e.data.title),
      roman: p.roman,
      partHu: p.hu,
      partEn: p.en,
      sources: e.data.primary_sources ?? [],
      refsOut: e.data.references_articles ?? [],
      refsIn: e.data.referenced_by_articles ?? [],
      statusEn: e.data.status,
      statusHu: h?.data.translation_status,
      baseline: e.data.hungarian_baseline_used,
      en: e,
      hu: h,
    };
  });

  units.sort((x, y) => (x.n ?? -1) - (y.n ?? -1));
  return units;
}
