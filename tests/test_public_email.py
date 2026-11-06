"""Public contact alias must be the only published address.

The private Proton address must not appear in rendered HTML or in the
downloadable résumé (extracted text, annotations, metadata, or raw bytes).
"""

import io
import unittest
from pathlib import Path

import yaml
from fastapi.testclient import TestClient
from pypdf import PdfReader

from app.main import app

ROOT = Path(__file__).resolve().parents[1]
APP = ROOT / "app"
RESUME = APP / "static" / "resume.pdf"

OLD = "wmvernon@proton.me"
NEW = "wvern@protonmail.com"
PRIVATE_DOMAIN = "proton.me"

HTML_PATHS = [
    "/",
    "/about",
    "/projects",
    "/projects/statline",
    "/projects/nfl-scores-lines",
    "/projects/cowboys-salary-cap",
    "/projects/twitter-live-sentiment",
    "/projects/genie-ai-studio",
    "/not-a-page",
]


def _pdf_metadata_text(reader: PdfReader) -> str:
    parts: list[str] = []
    if reader.metadata:
        parts.extend(f"{key}={value}" for key, value in reader.metadata.items())
    xmp = reader.xmp_metadata
    if xmp is not None:
        parts.append(xmp.stream.get_data().decode("utf-8", errors="replace"))
    return "\n".join(parts)


class PublicEmailTests(unittest.TestCase):
    def test_site_source_uses_public_alias(self) -> None:
        site = yaml.safe_load((APP / "content" / "site.yaml").read_text())
        self.assertEqual(site["email"], NEW)
        self.assertEqual(site["url"], "https://vernondev.com")
        self.assertEqual(site["linkedin_url"], "https://www.linkedin.com/in/wmvernon")
        self.assertEqual(site["resume_url"], "/static/resume.pdf")

    def test_app_tree_has_no_private_address_bytes(self) -> None:
        needles = [
            OLD.encode(),
            PRIVATE_DOMAIN.encode(),
            b"wmvernon@",
            OLD.encode("utf-16-be"),
            PRIVATE_DOMAIN.encode("utf-16-be"),
        ]
        for path in APP.rglob("*"):
            if not path.is_file():
                continue
            data = path.read_bytes()
            for needle in needles:
                self.assertNotIn(needle, data, f"{needle!r} in {path.relative_to(ROOT)}")

    def test_rendered_pages_use_public_mailto(self) -> None:
        client = TestClient(app)
        for path in HTML_PATHS:
            response = client.get(path)
            self.assertNotIn(OLD, response.text, path)
            self.assertNotIn(PRIVATE_DOMAIN, response.text, path)
            self.assertIn(f'href="mailto:{NEW}"', response.text, path)
        about = client.get("/about")
        self.assertIn(f">{NEW}</a>", about.text)
        home = client.get("/")
        self.assertIn('rel="canonical" href="https://vernondev.com/"', home.text)
        self.assertIn("https://www.linkedin.com/in/wmvernon", home.text)
        self.assertIn('href="/static/resume.pdf"', home.text)
        robots = client.get("/robots.txt")
        self.assertNotIn(PRIVATE_DOMAIN, robots.text)
        self.assertIn("Sitemap: https://vernondev.com/sitemap.xml", robots.text)
        sitemap = client.get("/sitemap.xml")
        self.assertNotIn("proton", sitemap.text)
        self.assertIn("https://vernondev.com/", sitemap.text)

    def test_resume_pdf_text_metadata_and_links(self) -> None:
        data = RESUME.read_bytes()
        client = TestClient(app)
        served = client.get("/static/resume.pdf")
        self.assertEqual(served.status_code, 200)
        self.assertEqual(served.content, data)

        reader = PdfReader(io.BytesIO(data))
        self.assertGreaterEqual(len(reader.pages), 1)
        meta = _pdf_metadata_text(reader)
        self.assertNotIn(OLD, meta)
        self.assertNotIn(PRIVATE_DOMAIN, meta)
        self.assertNotIn("mailto:", meta.lower())

        texts: list[str] = []
        for page in reader.pages:
            texts.append(page.extract_text() or "")
            annots = page.get("/Annots") or []
            for annot in annots:
                obj = annot.get_object()
                rendered = str(obj)
                self.assertNotIn(OLD, rendered)
                self.assertNotIn(PRIVATE_DOMAIN, rendered)
                action = obj.get("/A")
                if action is not None:
                    self.assertNotIn(PRIVATE_DOMAIN, str(action))
                    self.assertNotIn(OLD, str(action))
        text = "\n".join(texts)
        self.assertIn(NEW, text)
        self.assertNotIn(OLD, text)
        self.assertNotIn(PRIVATE_DOMAIN, text)
        self.assertIn("linkedin.com/in/wmvernon", text)
        self.assertIn("github.com/willvernon", text)
        self.assertIn("vernondev.com", text)


if __name__ == "__main__":
    unittest.main()
