// @ts-check
import { defineConfig } from 'astro/config';
import remarkStripFirstHeading from './src/lib/remark-strip-first-heading.mjs';
import remarkHuTypography from './src/lib/remark-hu-typography.mjs';

// The public site for "A Mi Alkotmányunk". Static output on Cloudflare Pages.
// Content is loaded straight from the repo's ../articles and ../translation
// via the content-layer glob loader (see src/content.config.ts) — no copy step.
export default defineConfig({
  site: 'https://amialkotmanyunk.hu',
  markdown: {
    // Article bodies begin with a `## N. cikk — Title` heading that we render
    // ourselves from the parsed title; strip it from the body so it doesn't double.
    remarkPlugins: [remarkStripFirstHeading, remarkHuTypography],
  },
});
