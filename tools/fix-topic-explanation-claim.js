#!/usr/bin/env node
"use strict";

/*
 * tools/fix-topic-explanation-claim.js
 *
 * Topic pages that carry no per-question explanation still told the reader
 * "each one is followed by the answer and a plain-language explanation".
 * A review reads that line, checks the page, and finds the claim is false -
 * the cheapest possible "low value content" signal.
 *
 * The claim is only rewritten where it is untrue (no "Explanation:" in the
 * page). Pages that do carry explanations keep the stronger sentence. The
 * replacement points at the notes panel, which every real topic page has.
 *
 * Idempotent. `--check` reports without writing.
 *
 * Usage:
 *   node tools/fix-topic-explanation-claim.js
 *   node tools/fix-topic-explanation-claim.js --check
 */

const fs = require("fs");
const path = require("path");

const EN_OLD =
  "and each one is followed by the answer and a plain-language explanation.";
const EN_NEW =
  "and each one is followed by the answer, while the notes above explain the concepts the questions test.";
const AS_OLD =
  "প্ৰতিটো প্ৰশ্ন দ্বিভাষিক আৰু প্ৰতিটো উত্তৰ চমুকৈ ব্যাখ্যা কৰা হৈছে।";
const AS_NEW =
  "প্ৰতিটো প্ৰশ্ন দ্বিভাষিক আৰু প্ৰতিটো প্ৰশ্নৰ উত্তৰ দিয়া হৈছে; ওপৰৰ টোকাত প্ৰশ্নই পৰীক্ষা কৰা ধাৰণাসমূহ ব্যাখ্যা কৰা হৈছে।";

const CHECK = process.argv.includes("--check");
const ROOT = process.cwd();

function walk(dir, files) {
  for (const entry of fs.readdirSync(dir, { withFileTypes: true })) {
    const p = path.join(dir, entry.name);
    if (entry.isDirectory()) walk(p, files);
    else if (entry.name === "index.html") files.push(p);
  }
  return files;
}

function write(file, html) {
  if (!CHECK) fs.writeFileSync(file, html, "utf8");
}

const counts = { en: 0, as: 0, "kept-explanation": 0, missing: 0, "as-missing": 0 };
const touched = [];

for (const file of walk(path.join(ROOT, "topic"), [])) {
  const rel = path.relative(ROOT, file);
  let html = fs.readFileSync(file, "utf8");
  if (html.includes("Explanation:")) {
    counts["kept-explanation"] += 1;
    continue;
  }
  if (!html.includes(EN_OLD)) {
    counts.missing += 1;
    continue;
  }
  html = html.split(EN_OLD).join(EN_NEW);
  write(file, html);
  counts.en += 1;
  touched.push(rel);

  const asFile = path.join(ROOT, "as", rel);
  if (!fs.existsSync(asFile)) {
    counts["as-missing"] += 1;
    continue;
  }
  const asHtml = fs.readFileSync(asFile, "utf8");
  if (!asHtml.includes(AS_OLD)) {
    counts["as-missing"] += 1;
    continue;
  }
  write(asFile, asHtml.split(AS_OLD).join(AS_NEW));
  counts.as += 1;
}

console.log(`Topic explanation claim${CHECK ? " (check)" : ""}`);
console.log(`  English pages rewritten : ${counts.en}`);
console.log(`  Assamese twins rewritten: ${counts.as}`);
console.log(`  kept (has explanation)  : ${counts["kept-explanation"]}`);
console.log(`  no claim found          : ${counts.missing}`);
console.log(`  twin without claim      : ${counts["as-missing"]}`);
if (CHECK && touched.length) {
  console.log("  would rewrite:");
  for (const t of touched) console.log(`    - ${t}`);
}
