# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Dev Server

```sh
npm install      # first time only
npm run dev      # http://localhost:4321
npm test         # astro build, then node:test against dist/
```

## Architecture

Personal site (vernondev.com). Static [Astro](https://astro.build) site: content lives in markdown + yaml, Astro renders every page to plain HTML at build time. Deployed on Vercel (`vercel.json` pins the framework and clean URLs). No client JS, no CSS framework — bear-blog aesthetic: dark background, navy-blue accent (`--accent` in the CSS, also hardcoded in `favicon.svg`), uppercase bold headings, single column (~720px).

**Content pipeline:**
- `src/data/site.yaml` holds bio, positioning, education, certifications, experience timeline, plugins, and social links. Loaded by `src/lib/site.ts` (typed `Site`).
- `src/content/projects/*.md` are case studies with YAML frontmatter (`title`, `slug`, `year`, `summary`, `github`, `homepage`, `order`). The schema is in `src/content.config.ts`; `slug` is the URL, not the filename.
- `getProjects()` in `src/lib/site.ts` returns projects sorted by `year` (newest first), then `order` within a year. Lists show the year, so keep them chronological.
- Markdown uses Astro's built-in renderer with `smartypants` and syntax highlighting off, so text and code blocks render as written and code uses the site CSS.

**Routes** (`src/pages/`):
- `/` — `index.astro`: hero, resume button, top five projects
- `/projects` — `projects/index.astro`: all projects, then the Plugins section (from `site.plugins`, external GitHub links)
- `/projects/{slug}` — `projects/[slug].astro`: rendered case study
- `/about` — `about.astro`: fuller bio, education, certifications, experience
- `/robots.txt`, `/sitemap.xml` — `.ts` endpoints
- `404.astro` — served by Vercel for unknown paths

**Layout:** every page wraps `src/layouts/Base.astro` (head with meta description + OG/Twitter tags from `title`/`description` props, nav, footer). Active nav link comes from the `active` prop. Canonical URLs are clean paths (`/about`); the build uses `build.format: "file"` + `trailingSlash: "never"`.

**Static files:** `public/static/` (served at `/static/...`): `css/styles.css`, `favicon.svg`, `resume.pdf`. Replace the PDF in place when updating.

**Fonts:** self-hosted in `public/static/fonts/` (SIL OFL, license alongside). All text is iA Writer Quattro S (regular, bold, italics); code and `pre` use iA Writer Mono S so ASCII diagrams stay aligned. iA asks for credit when the fonts are used outside a text editor, so the footer says "Set in iA Writer Quattro". Quattro S only ships 400 and 700, so heavier weights in the CSS render as 700.

## Tests

`tests/public-email.test.mjs` guards the public contact alias: the private address must not appear in `src/`, `public/`, `dist/`, or inside the résumé PDF's compressed streams.

## What's intentionally NOT here

- No Tailwind, no client JS, no UI framework islands. The aesthetic doesn't need them.
- No CMS, database, or server: it's a static site.
- No analytics or tracking.
