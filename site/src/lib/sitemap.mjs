/**
 * Astro integration: write dist/sitemap.xml from the routes this very build
 * produced, so the sitemap can never drift from the site. Plain <url><loc>
 * entries per https://www.sitemaps.org/protocol.html, in the canonical
 * trailing-slash form that Base.astro puts in <link rel="canonical">.
 * public/robots.txt points crawlers here.
 */
import { writeFile } from 'node:fs/promises';

export default function sitemap() {
  let site;
  return {
    name: 'sitemap',
    hooks: {
      'astro:config:done'({ config }) {
        site = config.site;
      },
      async 'astro:build:done'({ pages, dir, logger }) {
        const esc = (s) =>
          s.replaceAll('&', '&amp;').replaceAll('<', '&lt;').replaceAll('>', '&gt;');
        const locs = pages
          .map(({ pathname }) => pathname.replace(/^\/+|\/+$/g, ''))
          // the 404 route is built, but is not a page to crawl
          .filter((p) => p !== '404' && !p.endsWith('.html'))
          .map((p) => new URL(p === '' ? '/' : `/${p}/`, site).href)
          .sort();
        const xml = [
          '<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
          ...locs.map((loc) => `  <url><loc>${esc(loc)}</loc></url>`),
          '</urlset>',
          '',
        ].join('\n');
        await writeFile(new URL('sitemap.xml', dir), xml);
        logger.info(`sitemap.xml — ${locs.length} URLs`);
      },
    },
  };
}
