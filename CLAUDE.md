# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Dev Server

```fish
source .venv/bin/activate.fish
uvicorn app.main:app --reload
```

If the venv doesn't exist: `python3 -m venv .venv && source .venv/bin/activate.fish && pip install -r requirements.txt`.

## Architecture

Personal site (vernondev.com). FastAPI serves Jinja2-rendered HTML; content lives in markdown + yaml files. No JS, no CSS framework — bear-blog aesthetic: dark background, red accent, uppercase bold headings, single column (~720px).

**Content pipeline:**
- `app/content/site.yaml` holds bio, positioning, education, certifications, experience timeline, and social links.
- `app/content/projects/*.md` are case studies with YAML frontmatter (`title`, `slug`, `year`, `summary`, `github`, `homepage`, `order`) and a markdown body.
- `app/main.py` calls `load_site()` and `load_projects()` **on every request** (not at import time). Edits to yaml or markdown show up on the next page load with no server restart — important because `uvicorn --reload` only watches `.py` files by default.
- Markdown is rendered via `markdown-it-py`. Frontmatter is parsed via `python-frontmatter`. Both yaml and markdown are tiny — sub-millisecond re-read on each request.

**Routes:**
- `GET /` — landing (`pages/index.html`): hero, education, certifications, projects, experience timeline
- `GET /projects` — full project index (`pages/project_index.html`)
- `GET /projects/{slug}` — rendered case study (`pages/project_detail.html`)
- `GET /about` — about page (`pages/about.html`) — fuller bio + same education/certifications/experience
- `GET /robots.txt` — allow-all
- 404s render `pages/404.html` via a custom exception handler

**Templates:** All pages extend `templates/base.html`, which renders `<head>` (with meta description + OG/Twitter cards derived from `{% block title %}` and `{% block description %}`), the top nav, content block, and footer. Active nav link is set by an `active` string in each route's context.

## Adding or editing content

- New project: drop a new `.md` in `app/content/projects/` with the standard frontmatter. No code change needed.
- Edit hero / education / experience / footer links: `app/content/site.yaml` is the single source.
- Resume PDF: `app/static/resume.pdf`. Replace this file in place when updating.

## What's intentionally NOT here

- No Tailwind, no Basecoat, no HTMX, no client JS. The aesthetic doesn't need them.
- No build step. CSS, SVG favicon, and PDF are served as-is.
- No analytics or tracking.
