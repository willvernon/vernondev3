# vernondev.com

My personal site. It's a static [Astro](https://astro.build) site: content lives in markdown and yaml, every page is built to plain HTML, and there's no client-side JavaScript. Deployed on Vercel.

## Quickstart

```sh
npm install
npm run dev       # http://localhost:4321, reloads on save
npm test          # builds the site, then checks it
```

## Structure

```
src/
  data/site.yaml            # bio, education, experience, plugins, social links
  content/projects/*.md     # one case study per file
  content.config.ts         # frontmatter schema for projects
  lib/site.ts               # loads site.yaml + sorted projects
  layouts/Base.astro        # <head>, nav, footer shared by every page
  components/               # ProjectRow, Timeline, ResumeButton
  pages/                    # one file per route
    index.astro             # /
    about.astro             # /about
    projects/index.astro    # /projects
    projects/[slug].astro   # /projects/<slug>
    404.astro
    robots.txt.ts, sitemap.xml.ts
public/static/              # served as-is: styles.css, fonts/, favicon.svg, resume.pdf
tests/                      # node:test checks against the built site
```

## Adding a project

Drop a new `.md` file in `src/content/projects/`:

```yaml
---
title: Project Name
slug: project-name
year: 2025
summary: One-line summary.
github: https://github.com/willvernon/repo
homepage: https://example.com
order: 3
---
```

Projects are listed newest year first; within the same year, lower `order` comes first. The top five appear on the home page. The build fails with a clear message if a required field is missing.

## Adding a plugin

Add an entry under `plugins:` in `src/data/site.yaml` (`title`, `year`, `summary`, `github`). Plugins are listed at the bottom of `/projects` and link straight to GitHub.

## Deploying

Push to GitHub. Vercel builds every branch: `main` goes to vernondev.com, other branches get a preview URL. `vercel.json` sets the framework and clean URLs (`/about`, not `/about.html`).
