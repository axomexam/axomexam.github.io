#!/usr/bin/env node
"use strict";

/*
 * tools/normalize-digits.js
 *
 * Owner rule: every figure on the site is written with ASCII digits 0-9.
 * That holds for Assamese text as well — 3500 becomes 3500, not the other way
 * round. This tool rewrites Assamese/Bengali and Devanagari digits to ASCII in
 * the committed HTML, JSON, JS, XML, TXT and MD files, so a page written before
 * the rule (or a note typed with a native keyboard) comes back in line.
 *
 * Only prose is affected: no attribute value and no JSON key on the site
 * carries an Indic digit, so nothing structural can move.
 *
 * Idempotent: `--check` reports the count and exits 1 while anything is left.
 */

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const EXT = new Set([".html", ".json", ".js", ".xml", ".txt", ".md"]);
const SKIP_DIRS = new Set([".git", "node_modules", "dist", "internal", "android", "backups"]);

/* Built from code points so this file carries no literal Indic digits itself. */
const AS = Array.from({ length: 10 }, (_, i) => String.fromCharCode(0x09e6 + i));
const DEVA = Array.from({ length: 10 }, (_, i) => String.fromCharCode(0x0966 + i));
const MAP = new Map();
AS.forEach((d, i) => MAP.set(d, String(i)));
DEVA.forEach((d, i) => MAP.set(d, String(i)));
const PATTERN = new RegExp(`[${AS.join("")}${DEVA.join("")}]`, "g");

function walk(dir, out = []) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    if (entry.name.startsWith(".")) continue;
    const full = path.join(dir, entry.name);
    if (entry.isDirectory()) {
      if (!SKIP_DIRS.has(entry.name)) walk(full, out);
    } else if (EXT.has(path.extname(entry.name))) {
      out.push(full);
    }
  }
  return out;
}

function convert(text) {
  return text.replace(PATTERN, (d) => MAP.get(d));
}

function main() {
  const check = process.argv.includes("--check");
  const files = walk(ROOT).sort();
  let touched = 0;
  let digits = 0;

  for (const file of files) {
    const before = fs.readFileSync(file, "utf8");
    const found = (before.match(PATTERN) || []).length;
    if (!found) continue;
    touched += 1;
    digits += found;
    if (!check) {
      fs.writeFileSync(file, convert(before));
      console.log(`fixed: ${path.relative(ROOT, file)} (${found})`);
    }
  }

  console.log(
    `${check ? "Remaining" : "Converted"}: ${digits} Indic digit(s) in ${touched} file(s); ${files.length} scanned`
  );
  if (check && digits) process.exit(1);
}

main();
