#!/usr/bin/env node
"use strict";

/*
 * Inject the cookie-consent bootstrap into every page.
 *
 * Two pieces go in, immediately before the GA4 tag:
 *
 *   1. an inline Consent Mode v2 "default = denied" snippet, which has to run
 *      before gtag.js so GA4 and AdSense open in cookieless / non-personalised
 *      mode instead of writing cookies on the first hit;
 *   2. /js/consent.js, the banner that collects the choice and flips the
 *      consent state (see js/consent.src.js).
 *
 * Pages without the GA4 tag carry no tracking, so they are left alone and
 * reported at the end.
 *
 * Idempotent: a page already carrying the marker is skipped, so running this
 * after every content build is safe and reports `Injected: 0`.
 *
 * Usage, run from the repository root:
 *   node scripts/inject-consent.js
 */

const fs = require("fs");
const path = require("path");

const MARKER = "/js/consent.js";
const SKIP_DIRS = new Set([".git", "node_modules", ".github", "_preview", "dist"]);

const GA_RE = /^([ \t]*)(?:<!-- Google tag \(gtag\.js\) -->[ \t]*\r?\n[ \t]*)?<script async src="https:\/\/www\.googletagmanager\.com\/gtag\/js[^"]*"><\/script>[ \t]*\r?\n/m;

/* Google's Consent Mode guidance for EEA traffic: with ad_storage denied the
   ad-click identifiers are redacted instead of being sent, and url_passthrough
   keeps conversion attribution working without a cookie. */
const SNIPPET =
  '<script>window.dataLayer=window.dataLayer||[];function gtag(){dataLayer.push(arguments);}gtag("consent","default",{ad_storage:"denied",ad_user_data:"denied",ad_personalization:"denied",analytics_storage:"denied",wait_for_update:500});gtag("set","ads_data_redaction",true);gtag("set","url_passthrough",true);</script>';

const BLOCK = [
  '<!-- Cookie consent (DPDP Act 2023 / GDPR): GA4 and AdSense stay cookieless',
  '     until the visitor chooses. Logic lives in js/consent.src.js. -->',
  SNIPPET,
  '<script src="/js/consent.js?v=00000000" defer></script>',
].join("\n");

function walk(dir, files) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.isDirectory()) {
      if (SKIP_DIRS.has(entry.name)) continue;
      walk(path.join(dir, entry.name), files);
    } else if (entry.isFile() && entry.name.toLowerCase().endsWith(".html")) {
      files.push(path.join(dir, entry.name));
    }
  }
  return files;
}

function indentBlock(block, indent) {
  return block
    .split("\n")
    .map((line) => (line.trim() ? indent + line : line))
    .join("\n");
}

/* Pages written before ads_data_redaction/url_passthrough were added carry
   the old inline snippet. Append the two gtag('set') calls in place so the
   rest of the block, including its indentation, is left untouched. */
const OLD_TAIL_RE = /(gtag\("consent","default",\{[^}]*\}\);)(?!gtag\("set","ads_data_redaction")/;

function refresh(html) {
  if (html.includes("ads_data_redaction")) return null;
  if (!OLD_TAIL_RE.test(html)) return null;
  return html.replace(
    OLD_TAIL_RE,
    '$1gtag("set","ads_data_redaction",true);gtag("set","url_passthrough",true);'
  );
}

function inject(file, root) {
  const html = fs.readFileSync(file, "utf8");
  if (html.includes(MARKER)) {
    const next = refresh(html);
    if (next === null) return "already";
    fs.writeFileSync(file, next, "utf8");
    return "refreshed";
  }

  const match = html.match(GA_RE);
  if (!match) return "no-ga";

  const indent = match[1] || "";
  const at = match.index;
  const updated =
    html.slice(0, at) + indentBlock(BLOCK, indent) + "\n" + html.slice(at);

  fs.writeFileSync(file, updated, "utf8");
  return "injected";
}

function main() {
  const root = process.argv[2] ? path.resolve(process.argv[2]) : process.cwd();
  const files = walk(root, []);

  let injected = 0;
  let refreshed = 0;
  let already = 0;
  const noGa = [];

  for (const file of files) {
    const result = inject(file, root);
    if (result === "injected") injected++;
    else if (result === "refreshed") refreshed++;
    else if (result === "already") already++;
    else if (result === "no-ga") noGa.push(file);
  }

  console.log(`Scanned: ${files.length} HTML file(s)`);
  console.log(`Injected: ${injected}`);
  console.log(`Refreshed (old snippet updated): ${refreshed}`);
  console.log(`Already present: ${already}`);
  if (noGa.length) {
    console.log(`Skipped (no GA4 tag, nothing to gate): ${noGa.length}`);
    for (const f of noGa) console.log(`  - ${path.relative(root, f)}`);
  }
}

main();
