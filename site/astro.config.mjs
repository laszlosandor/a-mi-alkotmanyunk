// @ts-check
import { defineConfig } from 'astro/config';
import { unified } from '@astrojs/markdown-remark';
import remarkStripFirstHeading from './src/lib/remark-strip-first-heading.mjs';
import remarkArticleRefs from './src/lib/remark-article-refs.mjs';
import remarkHuTypography from './src/lib/remark-hu-typography.mjs';
import sitemap from './src/lib/sitemap.mjs';

// The public site for "A Mi Alkotmányunk". Cloudflare Workers Static Assets.
// Content is loaded straight from the repo's ../articles and ../translation
// via the content-layer glob loader (see src/content.config.ts) — no copy step.
export default defineConfig({
  site: 'https://amialkotmanyunk.hu',
  trailingSlash: 'always',
  // Preserve spaces around inline links in prose across the Astro 7 migration.
  compressHTML: true,
  integrations: [sitemap()],
  vite: { build: { assetsInlineLimit: 0 } },
  build: {
    // Readers moving between articles reuse the same fingerprinted stylesheet.
    inlineStylesheets: 'never',
  },
  markdown: {
    // Article bodies begin with a `## N. cikk — Title` heading that we render
    // ourselves from the parsed title; strip it from the body so it doesn't double.
    // Order matters: references are linked before the typography plugin swaps
    // the joining space for a non-breaking one.
    processor: unified({ remarkPlugins: [remarkStripFirstHeading, remarkArticleRefs, remarkHuTypography] }),
  },
});
