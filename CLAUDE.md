# CLAUDE.md

This file provides guidance to Claude Code (claude.ai/code) when working with code in this repository.

## Dev Server

```fish
source .venv/bin/activate.fish
uvicorn app.main:app --reload
```

If the venv doesn't exist: `python3 -m venv .venv && source .venv/bin/activate.fish && pip install -r requirements.txt`.

## Architecture

Personal site (vernondev.com). FastAPI serves Jinja2-rendered HTML; content lives in markdown files. No JS, no CSS framework — visual target is minimal, text-forward, single-column (~640px), modeled after karpathy.ai and mitchellh.com.

**Content pipeline (the load-bearing detail):**
- `app/main.py` reads `app/content/site.yaml` and every `*.md` in `app/content/projects/` **once at module import**. Frontmatter populates a `Project` dataclass; markdown body is rendered to HTML via `markdown-it-py` and cached on the dataclass as `body_html`.
- Projects are keyed by `slug` in a module-level `PROJECTS` dict and sorted by frontmatter `order`. `/projects/{slug}` does a dict lookup; missing slug → 404.
- Because loading happens at import, `uvicorn --reload` reloads everything on any `.md`, `.yaml`, or `.py` change. There's no separate hot-reload for content.

**Routes:**
- `GET /` — landing (`pages/index.html`): name, positioning, currently, project list
- `GET /projects` — full index (`pages/project_index.html`)
- `GET /projects/{slug}` — rendered case study (`pages/project_detail.html`)
- `GET /about` — about page (`pages/about.html`)

**Templates:** All pages extend `templates/base.html`, which renders the top nav, content block, and footer. The active nav link is set by an `active` string passed in each route's context (`"home"`, `"projects"`, or `"about"`).

## Adding or editing content

- New project: drop a new `.md` in `app/content/projects/` with frontmatter (`title`, `slug`, `year`, `summary`, `github`, `order`). No code change needed.
- Edit hero / positioning / footer links: `app/content/site.yaml` is the single source. Templates only read `site.*`.
- The two placeholder `.md` files (twitter-live-sentiment, genie-ai-studio) ship with a bracketed section skeleton; Will fills the prose.

## What's intentionally NOT here

- No Tailwind, no Basecoat, no HTMX. The reference aesthetic (karpathy.ai, mitchellh.com) is hostile to frameworks; ~150 lines of hand-rolled CSS in `app/static/css/styles.css` does the job.
- No client JS. Don't add any without a load-bearing reason.
- No build step. CSS is served as-is.
