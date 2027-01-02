"use strict";

/*
 * tools/add-adsense-en.js
 *
 * Makes sure every English content page carries the full AdSense footprint:
 *   1. <meta name="google-adsense-account">
 *   2. the googlesyndication dns-prefetch
 *   3. the <!-- Google AdSense Script --> marker
 *   4. the layout-reserve <style id="axo-layout-reserve"> block
 *   5. the ad-serving loader
 *
 * Assamese pages are never touched: Assamese is not a language AdSense
 * supports, so /as/ twins stay ad-free (see tools/lib/strip-adsense.js).
 * Pages with no real content of their own — the 404, the internal push test,
 * the search results page and the legal/utility pages — are skipped on
 * purpose; ads there add nothing for the reader and read as padding.
 *
 * Idempotent: `--check` exits 1 if any page is missing part of the footprint.
 */

const fs = require("fs");
const path = require("path");
const { isHeldBook } = require("./lib/held-exam-books");

const ROOT = path.resolve(__dirname, "..");
const CLIENT = "ca-pub-4574824794620382";

const META = `<meta name="google-adsense-account" content="${CLIENT}" />`;
const DNSPREF = `<link rel="dns-prefetch" href="https://pagead2.googlesyndication.com" />`;
const GTM_DNSPREF = `<link rel="dns-prefetch" href="https://www.googletagmanager.com" />`;
const COMMENT = `<!-- Google AdSense Script -->`;
const RESERVE_COMMENT =
  `<!-- Reserve space for Google Auto Ads and the JS-built desktop nav (prevents layout shift / CLS) -->`;
const RESERVE_BLOCK = `${RESERVE_COMMENT}
  <style id="axo-layout-reserve">
    ins.adsbygoogle:not(.adsbygoogle-noablate):not([data-anchor-status]),
    .google-auto-placed { min-height: 280px; }
    @media (min-width: 768px) {
      ins.adsbygoogle:not(.adsbygoogle-noablate):not([data-anchor-status]),
      .google-auto-placed { min-height: 250px; }
    }
    @media (min-width: 901px) and (max-width: 1240px) { .main-nav { min-height: 82px; } }
    @media (min-width: 1241px) { .main-nav { min-height: 95px; } }
  </style>`;
const LOADER =
  `<script async src="https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${CLIENT}" crossorigin="anonymous"></script>`;

/* Pages that keep no ads: nothing to monetise, or AdSense policy discourages it. */
const SKIP = new Set([
  "404.html",
  "push-check.html",
  "search/index.html",
  "about/index.html",
  "contact/index.html",
  "submit/index.html",
  "leaderboard/index.html",
  "privacy/index.html",
  "privacy-policy/index.html",
  "terms/index.html",
  "disclaimer/index.html",
  "editorial-policy/index.html",
  "editorial-team/index.html",
  "sources/index.html",
  "updates/index.html",
]);

const SKIP_DIRS = new Set([".git", "node_modules", "as", "internal", "dist", "android", "assets"]);

function walk(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith(".") && entry.name !== ".") continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (SKIP_DIRS.has(entry.name)) continue;
      walk(full, out);
    } else if (entry.name.endsWith(".html")) {
      out.push(full);
    }
  }
  return out;
}

function ensureFootprint(html) {
  const actions = [];
  let out = html;

  if (!out.includes(META)) {
    out = out.replace(/(<head[^>]*>\s*\n)/i, `$1  ${META}\n`);
    actions.push("meta");
  }

  if (!out.includes(DNSPREF)) {
    if (out.includes(GTM_DNSPREF)) {
      out = out.replace(GTM_DNSPREF, `${GTM_DNSPREF}\n  ${DNSPREF}`);
    } else if (/<\/head>/i.test(out)) {
      out = out.replace(/<\/head>/i, `  ${DNSPREF}\n</head>`);
    }
    actions.push("dns-prefetch");
  }

  if (!out.includes(COMMENT)) {
    out = out.replace(/<\/head>/i, `  ${COMMENT}\n</head>`);
    actions.push("comment");
  }

  const reserve = /<style id="axo-layout-reserve">[\s\S]*?<\/style>/.exec(out);
  if (!reserve) {
    out = out.replace(/<\/head>/i, `  ${RESERVE_BLOCK}\n\n</head>`);
    actions.push("reserve-block");
  } else if (!/ins\.adsbygoogle/.test(reserve[0])) {
    out = out.replace(reserve[0], RESERVE_BLOCK.replace(/^.*\n/, "").trimEnd());
    actions.push("reserve-upgrade");
  }

  if (!out.includes("adsbygoogle.js")) {
    out = out.replace(/<\/head>/i, `  ${LOADER}\n\n</head>`);
    actions.push("loader");
  }

  return { html: out, actions };
}

/* Redirect stubs and noindex pages keep no ads: a stub hands the visitor to
   another URL before an ad could render, and a page kept out of the index has
   nothing for AdSense to monetise. */
function isStubOrNoindex(html) {
  if (/http-equiv="refresh"/i.test(html)) return true;
  const robots = /<meta name="robots" content="([^"]*)"/i.exec(html);
  return Boolean(robots && /noindex/i.test(robots[1]));
}

function main() {
  const check = process.argv.includes("--check");
  const files = walk(ROOT).sort();
  let changed = 0;
  let skipped = 0;

  for (const file of files) {
    const rel = path.relative(ROOT, file).split(path.sep).join("/");
    const before = fs.readFileSync(file, "utf8");
    if (SKIP.has(rel) || isHeldBook(rel) || isStubOrNoindex(before)) {
      skipped += 1;
      continue;
    }
    const { html, actions } = ensureFootprint(before);
    if (!actions.length) continue;
    changed += 1;
    if (check) {
      console.log(`missing: ${rel} (${actions.join(", ")})`);
    } else {
      fs.writeFileSync(file, html);
      console.log(`fixed: ${rel} (${actions.join(", ")})`);
    }
  }

  console.log(
    `${check ? "Missing" : "Fixed"}: ${changed} page(s); ${skipped} skipped by design; ${files.length} scanned`
  );
  if (check && changed) process.exit(1);
}

main();
