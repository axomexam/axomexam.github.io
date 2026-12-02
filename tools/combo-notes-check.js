#!/usr/bin/env node
"use strict";

/* Word-count and duplicate guard for tools/combo-articles.
 *
 * - every topic must carry >= 1300 words in both English and Assamese
 *   (h2 + body blocks + FAQ, the text a reader actually sees);
 * - no two articles may share more than 5% of their 8-word shingles in the
 *   same language.
 *
 * Usage: node tools/combo-notes-check.js [--min 1300]
 */

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const ARTICLES = path.join(__dirname, "combo-articles");
const MIN = Number((() => {
  const i = process.argv.indexOf("--min");
  return i >= 0 ? process.argv[i + 1] : 1300;
})());

function loadArticles() {
  const out = {};
  const walk = (dir) => {
    for (const e of fs.readdirSync(dir, { withFileTypes: true })) {
      const p = path.join(dir, e.name);
      if (e.isDirectory()) walk(p);
      else if (e.name.endsWith(".js")) {
        const key = path.relative(ARTICLES, p).replace(/\.js$/, "").split(path.sep).join("/");
        out[key] = require(p);
      }
    }
  };
  walk(ARTICLES);
  return out;
}

const words = (s) => String(s || "").trim().split(/\s+/).filter(Boolean).length;

function articleText(a, lang) {
  const parts = [a.h2[lang]];
  for (const b of a.blocks[lang]) {
    if (Array.isArray(b[1])) parts.push(...b[1]);
    else parts.push(b[1]);
  }
  for (const f of a.faqs || []) parts.push(f.q[lang], f.a[lang]);
  return parts.join(" ");
}

function shingles(text, n = 8) {
  const w = String(text).toLowerCase().replace(/[^\p{L}\p{N}\s]/gu, " ").split(/\s+/).filter(Boolean);
  const set = new Set();
  for (let i = 0; i + n <= w.length; i++) set.add(w.slice(i, i + n).join(" "));
  return set;
}

function overlap(a, b) {
  let inter = 0;
  const small = a.size < b.size ? a : b;
  const big = a.size < b.size ? b : a;
  for (const x of small) if (big.has(x)) inter++;
  return small.size ? inter / small.size : 0;
}

const articles = loadArticles();
const keys = Object.keys(articles).sort();
let bad = 0;
const counts = {};
for (const key of keys) {
  const a = articles[key];
  counts[key] = {};
  for (const lang of ["en", "as"]) {
    const w = words(articleText(a, lang));
    counts[key][lang] = w;
    if (w < MIN) {
      console.log(`SHORT ${key}/${lang}: ${w} words (need ${MIN})`);
      bad++;
    }
  }
  console.log(`${key}: en ${counts[key].en}, as ${counts[key].as}`);
}

for (const lang of ["en", "as"]) {
  const sh = {};
  for (const key of keys) sh[key] = shingles(articleText(articles[key], lang));
  for (let i = 0; i < keys.length; i++) {
    for (let j = i + 1; j < keys.length; j++) {
      const o = overlap(sh[keys[i]], sh[keys[j]]);
      if (o > 0.05) {
        console.log(`DUPLICATE ${lang}: ${keys[i]} <-> ${keys[j]} = ${(o * 100).toFixed(1)}%`);
        bad++;
      }
    }
  }
}

console.log(`topics: ${keys.length}, problems: ${bad}`);
process.exit(bad ? 1 : 0);
