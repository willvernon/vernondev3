import { defineConfig } from "astro/config";

export default defineConfig({
  site: "https://www.vernondev.com",
  // Clean URLs with no trailing slash (/about, not /about/), matching the old site.
  // vercel.json has the matching cleanUrls/trailingSlash settings.
  trailingSlash: "never",
  build: { format: "file" },
  // Keep quotes in markdown exactly as written (no automatic curly quotes).
  // Code blocks use the site's own CSS rather than a highlighter theme.
  markdown: { smartypants: false, syntaxHighlight: false },
});
