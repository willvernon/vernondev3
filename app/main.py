from dataclasses import dataclass
from pathlib import Path

import frontmatter
import yaml
from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse, PlainTextResponse, Response
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from markdown_it import MarkdownIt
from starlette.exceptions import HTTPException as StarletteHTTPException

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"

app = FastAPI(
    title="Will Vernon",
    docs_url=None,
    redoc_url=None,
    openapi_url=None,
)
app.mount("/static", StaticFiles(directory=ROOT / "static"), name="static")
templates = Jinja2Templates(directory=ROOT / "templates")
md = MarkdownIt("commonmark", options_update={"html": False})


@dataclass
class Project:
    title: str
    slug: str
    year: int
    summary: str
    github: str | None
    homepage: str | None
    order: int
    body_html: str


def load_site() -> dict:
    return yaml.safe_load((CONTENT / "site.yaml").read_text())


def load_projects() -> dict[str, Project]:
    out: dict[str, Project] = {}
    for path in sorted((CONTENT / "projects").glob("*.md")):
        post = frontmatter.load(path)
        meta = post.metadata
        slug = meta["slug"]
        out[slug] = Project(
            title=meta["title"],
            slug=slug,
            year=meta["year"],
            summary=meta["summary"],
            github=meta.get("github") or None,
            homepage=meta.get("homepage") or None,
            order=meta.get("order", 999),
            body_html=md.render(post.content),
        )
    return out


def projects_sorted() -> list[Project]:
    return sorted(load_projects().values(), key=lambda p: p.order)


@app.get("/", response_class=HTMLResponse)
async def index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "pages/index.html",
        {"request": request, "site": load_site(), "projects": projects_sorted(), "active": "home"},
    )


@app.get("/projects", response_class=HTMLResponse)
async def projects_index(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "pages/project_index.html",
        {"request": request, "site": load_site(), "projects": projects_sorted(), "active": "projects"},
    )


@app.get("/projects/{slug}", response_class=HTMLResponse)
async def project_detail(request: Request, slug: str) -> HTMLResponse:
    project = load_projects().get(slug)
    if project is None:
        raise HTTPException(status_code=404)
    return templates.TemplateResponse(
        "pages/project_detail.html",
        {"request": request, "site": load_site(), "project": project, "active": "projects"},
    )


@app.get("/about", response_class=HTMLResponse)
async def about(request: Request) -> HTMLResponse:
    return templates.TemplateResponse(
        "pages/about.html",
        {"request": request, "site": load_site(), "active": "about"},
    )


@app.get("/robots.txt", response_class=PlainTextResponse)
async def robots() -> str:
    site = load_site()
    lines = ["User-agent: *", "Allow: /"]
    url = (site.get("url") or "").rstrip("/")
    if url:
        lines.append(f"Sitemap: {url}/sitemap.xml")
    return "\n".join(lines) + "\n"


@app.get("/sitemap.xml")
async def sitemap() -> Response:
    site = load_site()
    base = (site.get("url") or "").rstrip("/")
    if not base:
        raise HTTPException(status_code=404)
    paths = ["/", "/projects", "/about"]
    paths.extend(f"/projects/{p.slug}" for p in projects_sorted())
    body = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ]
    body.extend(f"  <url><loc>{base}{path}</loc></url>" for path in paths)
    body.append("</urlset>")
    return Response("\n".join(body) + "\n", media_type="application/xml")


@app.exception_handler(StarletteHTTPException)
async def http_exception_handler(request: Request, exc: StarletteHTTPException):
    if exc.status_code == 404:
        return templates.TemplateResponse(
            "pages/404.html",
            {"request": request, "site": load_site(), "active": None},
            status_code=404,
        )
    return PlainTextResponse(exc.detail or "", status_code=exc.status_code)
