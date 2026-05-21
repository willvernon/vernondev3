# vernondev.com

Personal site for Will Vernon — FastAPI + Jinja2, markdown-driven content, no JS, no framework. Inspired by [karpathy.ai](https://karpathy.ai) and [mitchellh.com](https://mitchellh.com).

## Quickstart

```fish
python3 -m venv .venv
source .venv/bin/activate.fish
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Open `http://127.0.0.1:8000`.

## Structure

```
app/
  main.py                       # FastAPI routes + markdown loader
  content/
    site.yaml                   # name, positioning, currently, social links
    projects/
      twitter-live-sentiment.md # case study (frontmatter + markdown body)
      genie-ai-studio.md
  templates/
    base.html                   # shell: <head>, top nav, footer
    pages/
      index.html                # /
      project_index.html        # /projects
      project_detail.html       # /projects/{slug}
      about.html                # /about
  static/
    css/styles.css              # ~150 lines, hand-rolled
```

## Adding a project

1. Drop a new `.md` file in `app/content/projects/` with frontmatter:

   ```yaml
   ---
   title: Project Name
   slug: project-name
   year: 2025
   summary: One-line summary.
   github: https://github.com/you/repo
   order: 3
   ---
   ```

2. Write the markdown body. Suggested section skeleton: Problem / Approach / Architecture / Tradeoffs / Result.
3. Restart uvicorn (or rely on `--reload`); the file is loaded at startup and indexed by `slug`. Lower `order` = higher in the list.

## Editing the hero / footer

`app/content/site.yaml` is the single source of truth for name, positioning sentence, "currently" line, and footer links.
