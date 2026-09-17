import { defineCollection } from 'astro:content';
import { z } from 'astro/zod';
import { glob } from 'astro/loaders';

// One source citation in an article's `primary_sources` frontmatter.
const source = z.object({
  country: z.string(),
  article: z.union([z.string(), z.number()]).optional(),
  why: z.string().optional(),
  url: z.url({ protocol: /^https$/ }).optional(),
});

const baseSchema = {
  article: z.union([z.string(), z.number()]),
  title: z.string(),
  part: z.string(),
  primary_sources: z.array(source).optional(),
  hungarian_baseline_used: z.union([z.boolean(), z.string()]).optional(),
  durability: z.string().optional(),
  references_articles: z.array(z.number()).optional(),
  referenced_by_articles: z.array(z.number()).optional(),
  status: z.string(),
};

// English drafting master.
const en = defineCollection({
  loader: glob({ pattern: '[0-9]*.md', base: '../articles' }),
  schema: z.object(baseSchema),
});

// Hungarian equal text (the public deliverable). Mirrors filenames + frontmatter,
// plus the sync fields the repo's checker relies on.
const hu = defineCollection({
  loader: glob({ pattern: '[0-9]*.md', base: '../translation' }),
  schema: z.object({
    ...baseSchema,
    translated_from: z.string().optional(),
    translation_status: z.string().optional(),
  }),
});

// Companion documents from the repo root, rendered as standalone pages
// (kozertheto-kiadas.md has no frontmatter; keep the schema open).
const docs = defineCollection({
  loader: glob({ pattern: 'kozertheto-kiadas.md', base: '..' }),
  schema: z.looseObject({}),
});

export const collections = { en, hu, docs };
