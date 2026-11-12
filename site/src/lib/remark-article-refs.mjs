/**
 * Turn in-text article references into links, so the Markdown can stay plain.
 *
 * Hungarian: "43. cikk", "a 24. cikk (3) bekezdése", "88–91. cikk",
 *            "a 87. és a 88. cikk", "(63., 67., 83. és 84. cikk)".
 * English:   "Article 47", "Article 88(2)", "Articles 87 and 88",
 *            "Articles 88, 89, 90, and 91".
 *
 * Each link carries the target's title (a native tooltip everywhere) and an
 * `interestfor` hook for the richer preview where the browser supports it.
 * Text inside links, code and headings is left alone: a foreign provision is
 * written as a link to that constitution, so it is never mistaken for ours.
 * Must run before remark-hu-typography (which swaps the joining space).
 */
import { readFileSync } from 'node:fs';

const here = (rel) => new URL(rel, import.meta.url);
const slugs = JSON.parse(readFileSync(here('./slugs-hu.json'), 'utf8'));

/** number -> { slug, hu, en } read once from the article files. */
const ARTICLES = {};
for (const [fileId, slug] of Object.entries(slugs)) {
  const n = parseInt(fileId, 10);
  const heading = (dir) => {
    const body = readFileSync(here(`../../../${dir}/${fileId}.md`), 'utf8');
    const m = body.match(/^## (?:Article \d+|\d+\. cikk) — (.+)$/m);
    return m ? m[1].trim() : '';
  };
  ARTICLES[n] = { slug, hu: heading('translation'), en: heading('articles') };
}

const HU = /((?:\d+\.?\s*(?:,|és|vagy|valamint|–|-)\s*(?:az?\s+)?)*)(\d+)\.[  ]cikk[\wáéíóöőúüű]*(?:[  ]\(\d+\)[  ]bekezdés[\wáéíóöőúüű]*)?/g;
const EN = /\bArticles?\s+\d+(?:\(\d+\))?(?:\([a-z]\))?(?:(?:\s*,\s*(?:and\s+|or\s+)?|\s+(?:and|or|to)\s+)\d+(?:\(\d+\))?(?:\([a-z]\))?)*/g;

function link(n, text, lang) {
  const target = ARTICLES[n];
  if (!target) return { type: 'text', value: text };
  const title = lang === 'hu' ? `${n}. cikk — ${target.hu}` : `Article ${n} — ${target.en}`;
  return {
    type: 'link',
    url: lang === 'hu' ? `/alkotmany/${target.slug}/` : `/en/constitution/${target.slug}/`,
    title,
    children: [{ type: 'text', value: text }],
    data: { hProperties: { class: 'cikk-ref', 'data-cikk': String(n), interestfor: 'cikk-elonezet' } },
  };
}

/** Split one matched phrase into text and link nodes, one link per article number. */
function pieces(phrase, lang) {
  const out = [];
  if (lang === 'hu') {
    const tail = phrase.match(/(\d+)\.[  ]cikk.*$/);
    const head = phrase.slice(0, tail.index);
    let last = 0;
    for (const m of head.matchAll(/\d+\.?/g)) {
      if (m.index > last) out.push({ type: 'text', value: head.slice(last, m.index) });
      out.push(link(parseInt(m[0], 10), m[0], lang));
      last = m.index + m[0].length;
    }
    if (last < head.length) out.push({ type: 'text', value: head.slice(last) });
    out.push(link(parseInt(tail[1], 10), tail[0], lang));
  } else {
    const first = phrase.match(/^Articles?\s+\d+(?:\(\d+\))?(?:\([a-z]\))?/);
    out.push(link(parseInt(first[0].match(/\d+/)[0], 10), first[0], lang));
    const rest = phrase.slice(first[0].length);
    let last = 0;
    for (const m of rest.matchAll(/\d+(?:\(\d+\))?(?:\([a-z]\))?/g)) {
      if (m.index > last) out.push({ type: 'text', value: rest.slice(last, m.index) });
      out.push(link(parseInt(m[0], 10), m[0], lang));
      last = m.index + m[0].length;
    }
    if (last < rest.length) out.push({ type: 'text', value: rest.slice(last) });
  }
  return out;
}

function transform(node, lang) {
  if (!node.children) return;
  const next = [];
  for (const child of node.children) {
    if (child.type === 'link' || child.type === 'code' || child.type === 'inlineCode' || child.type === 'heading') {
      next.push(child);
      continue;
    }
    if (child.type !== 'text') {
      transform(child, lang);
      next.push(child);
      continue;
    }
    const pattern = lang === 'hu' ? HU : EN;
    let last = 0;
    for (const m of child.value.matchAll(pattern)) {
      if (m.index > last) next.push({ type: 'text', value: child.value.slice(last, m.index) });
      next.push(...pieces(m[0], lang));
      last = m.index + m[0].length;
    }
    if (last === 0) next.push(child);
    else if (last < child.value.length) next.push({ type: 'text', value: child.value.slice(last) });
  }
  node.children = next;
}

export default function remarkArticleRefs() {
  return (tree, file) => {
    const path = String(file?.path ?? file?.history?.[0] ?? '');
    const lang = /\/articles\/|\/tartalom\/en\//.test(path) ? 'en' : 'hu';
    transform(tree, lang);
  };
}
