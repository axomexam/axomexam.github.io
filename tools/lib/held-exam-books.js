"use strict";

// Only the study books are on hold. Their independent exam-wise mocks stay live.
// On release remove the approved ID here, add it to EXAM_BOOKS_READY, then
// restore its sitemap pairs and run tools/add-adsense-en.js for English pages.
const fs = require("fs");
const path = require("path");
const { stripAdsense } = require("./strip-adsense");
const HELD = new Set(["assam-police-si", "dhs-dme", "dhs-dme-grade-4"]);

function isHeldBook(route) {
  const match = /^\/?(?:as\/)?exams\/([^/?#]+)/.exec(route);
  return !!match && HELD.has(match[1]);
}

function filterSitemap(xml) {
  return xml.replace(/^[ \t]*<url>[\s\S]*?<\/url>[ \t]*\r?\n?/gm, block => {
    const loc = /<loc>\s*([^<]+?)\s*<\/loc>/.exec(block);
    if (!loc) throw new Error("Sitemap entry without loc");
    return isHeldBook(new URL(loc[1]).pathname) ? "" : block;
  });
}

function enforce(root, check) {
  const changes = new Map();
  const sitemap = path.join(root, "sitemap.xml");
  const before = fs.readFileSync(sitemap, "utf8");
  const after = filterSitemap(before);
  for (const [, route] of after.matchAll(/https:\/\/axomexam\.in(\/[^"<\s]+)/g)) {
    if (isHeldBook(route)) throw new Error("Held URL left in sitemap: " + route);
  }
  if (after !== before) changes.set(sitemap, after);

  function clean(folder) {
    for (const entry of fs.readdirSync(folder, { withFileTypes: true })) {
      const file = path.join(folder, entry.name);
      if (entry.isDirectory()) clean(file);
      if (!entry.isFile() || !entry.name.endsWith(".html")) continue;
      const html = fs.readFileSync(file, "utf8");
      const stripped = stripAdsense(html);
      if (/adsbygoogle|googlesyndication\.com|google-adsense-account|google-auto-placed/i.test(stripped)) {
        throw new Error("Unrecognised ad markup on held book: " + file);
      }
      if (stripped !== html) changes.set(file, stripped);
    }
  }

  for (const id of HELD) {
    for (const prefix of ["", "as"]) clean(path.join(root, prefix, "exams", id));
  }
  if (changes.size && check) throw new Error("Held book pages require a refresh: " + changes.size);
  for (const [file, content] of changes) fs.writeFileSync(file, content);
  console.log("Held exam books: %d files updated", changes.size);
}

if (require.main === module) {
  enforce(path.resolve(__dirname, "../.."), process.argv.includes("--check"));
}

module.exports = { isHeldBook, filterSitemap };
