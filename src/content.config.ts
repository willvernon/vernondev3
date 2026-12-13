import { defineCollection } from "astro:content";
import { z } from "astro/zod";
import { glob } from "astro/loaders";

// Each .md file in src/content/projects is one case study.
// The filename doesn't matter; `slug` sets the URL (/projects/<slug>).
const projects = defineCollection({
  loader: glob({
    pattern: "*.md",
    base: "./src/content/projects",
    generateId: ({ data }) => String(data.slug),
  }),
  schema: z.object({
    title: z.string(),
    slug: z.string(),
    year: z.number(),
    summary: z.string(),
    github: z.string().optional(),
    homepage: z.string().optional(),
    order: z.number().default(999),
  }),
});

export const collections = { projects };
