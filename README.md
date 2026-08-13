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
      statline.md
      twitter-live-sentiment.md
      nfl-scores-lines.md
      cowboys-salary-cap.md
      genie-ai-studio.md
  templates/
    base.html                   # shell: <head>, top nav, footer
    pages/
      index.html                # /
      project_index.html        # /projects
      project_detail.html       # /projects/{slug}
      about.html                # /about
      404.html
  static/
    css/styles.css
    favicon.svg
    resume.pdf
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
   homepage: https://example.com
   order: 3
   ---
   ```

2. Write the markdown body. Suggested section skeleton: Problem / Approach / Architecture / Tradeoffs / Result.
3. Reload the page. YAML and markdown are read on every request (uvicorn `--reload` only watches `.py` files). Lower `order` = higher in the list.

## Editing the hero / footer

`app/content/site.yaml` is the single source of truth for name, positioning sentence, "currently" line, and footer links.
