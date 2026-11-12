import type { Unit } from './constitution';

/** Number -> title and opening words, for the reference previews. */
export function previews(units: Unit[], lang: 'hu' | 'en') {
  const out: Record<string, { t: string; x: string }> = {};
  for (const u of units) {
    if (u.n == null) continue;
    const body = (lang === 'hu' ? u.hu.body : u.en.body) ?? '';
    const text = body.replace(/^\s*#{1,6}.*$/m, '').replace(/\s+/g, ' ').trim();
    const cut = text.length > 260 ? text.slice(0, text.lastIndexOf(' ', 260)) + ' …' : text;
    out[String(u.n)] = { t: lang === 'hu' ? u.titleHu : u.titleEn, x: cut };
  }
  return out;
}
