// The public contact alias must be the only published address.
// The private Proton address must not appear in source, in the built pages,
// or in the downloadable résumé. Run with `npm test` (builds first).

import { test } from "node:test";
import assert from "node:assert/strict";
import { readFileSync, readdirSync, statSync } from "node:fs";
import { join } from "node:path";
import { inflateSync } from "node:zlib";
import { parse } from "yaml";

const OLD = "wmvernon@proton.me";
const NEW = "wvern@protonmail.com";
const PRIVATE_DOMAIN = "proton.me";

const HTML_PAGES = [
  "index.html",
  "about.html",
  "projects.html",
  "projects/agent-context.html",
  "projects/statline.html",
  "projects/nfl-scores-lines.html",
  "projects/cowboys-salary-cap.html",
  "projects/twitter-live-sentiment.html",
  "projects/genie-ai-studio.html",
  "404.html",
];

const dist = (path) => readFileSync(join("dist", path), "utf8");

function* walk(dir) {
  for (const name of readdirSync(dir)) {
    const path = join(dir, name);
    if (statSync(path).isDirectory()) yield* walk(path);
    else yield path;
  }
}

test("site.yaml uses the public alias", () => {
  const site = parse(readFileSync("src/data/site.yaml", "utf8"));
  assert.equal(site.email, NEW);
  assert.equal(site.url, "https://www.vernondev.com");
  assert.equal(site.linkedin_url, "https://www.linkedin.com/in/wmvernon");
  assert.equal(site.resume_url, "/static/resume.pdf");
});

test("no private address bytes in src/, public/ or dist/", () => {
  const needles = [OLD, PRIVATE_DOMAIN, "wmvernon@"].flatMap((s) => [
    Buffer.from(s),
    Buffer.from(s, "utf16le").swap16(), // UTF-16 big-endian, as PDFs store it
  ]);
  for (const root of ["src", "public", "dist"]) {
    for (const path of walk(root)) {
      const data = readFileSync(path);
      for (const needle of needles) assert.ok(!data.includes(needle), `${needle} in ${path}`);
    }
  }
});

test("built pages use the public mailto", () => {
  for (const page of HTML_PAGES) {
    const html = dist(page);
    assert.ok(!html.includes(OLD), page);
    assert.ok(!html.includes(PRIVATE_DOMAIN), page);
    assert.ok(html.includes(`href="mailto:${NEW}"`), page);
  }
  assert.ok(dist("about.html").includes(`>${NEW}</a>`));
  const home = dist("index.html");
  assert.ok(home.includes('rel="canonical" href="https://www.vernondev.com/"'));
  assert.ok(home.includes("https://www.linkedin.com/in/wmvernon"));
  assert.ok(home.includes('href="/static/resume.pdf"'));

  const robots = dist("robots.txt");
  assert.ok(!robots.includes(PRIVATE_DOMAIN));
  assert.ok(robots.includes("Sitemap: https://www.vernondev.com/sitemap.xml"));
  const sitemap = dist("sitemap.xml");
  assert.ok(!sitemap.includes("proton"));
  assert.ok(sitemap.includes("https://www.vernondev.com/"));
});

test("résumé ships unchanged and its compressed streams hold no private address", () => {
  const pdf = readFileSync("public/static/resume.pdf");
  assert.deepEqual(readFileSync("dist/static/resume.pdf"), pdf);

  // Inflate every Flate stream so text, links and metadata hidden by compression are checked too.
  const raw = pdf.toString("latin1");
  const streams = raw.matchAll(/stream\r?\n([\s\S]*?)endstream/g);
  for (const [, body] of streams) {
    let text;
    try {
      text = inflateSync(Buffer.from(body, "latin1")).toString("latin1");
    } catch {
      continue; // not a Flate stream (images, fonts in other encodings)
    }
    assert.ok(!text.includes(OLD));
    assert.ok(!text.includes(PRIVATE_DOMAIN));
  }
});
