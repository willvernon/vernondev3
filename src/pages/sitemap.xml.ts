import type { APIRoute } from "astro";
import { site, getProjects } from "../lib/site";

export const GET: APIRoute = async () => {
  const paths = ["/", "/projects", "/about", ...(await getProjects()).map((p) => `/projects/${p.data.slug}`)];
  const urls = paths.map((path) => `  <url><loc>${site.url}${path}</loc></url>`);
  const body = [
    '<?xml version="1.0" encoding="UTF-8"?>',
    '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">',
    ...urls,
    "</urlset>",
    "",
  ].join("\n");
  return new Response(body, { headers: { "Content-Type": "application/xml" } });
};
