#!/usr/bin/env node
"use strict";

/*
 * tools/combo-missing-notes.js
 *
 * Renders the 1300+ word bilingual study panel for Assam Police Combo topic
 * pages that do not carry one yet. The prose lives one module per topic under
 * tools/combo-articles/<section path>/<leaf>.js, each exporting:
 *
 *   { h2: { en, as }, blocks: { en: [["h3"|"p"|"ul"|"ol"|"tip", text|items]], as: [...] },
 *     faqs: [{ q: { en, as }, a: { en, as } }] }
 *
 * The panel is written into both the English page and its /as/ twin, the way
 * tools/insert-english-notes.js does, so each edition serves its own language.
 *
 * Usage:
 *   node tools/combo-missing-notes.js            # write
 *   node tools/combo-missing-notes.js --check    # report drift only
 *   node tools/combo-missing-notes.js --only <slug> [<slug> ...]
 */

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const CHECK = process.argv.includes("--check");
const ARTICLES = path.join(__dirname, "combo-articles");

const esc = (s) =>
  String(s == null ? "" : s)
    .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");

function loadArticles() {
  const out = {};
  if (!fs.existsSync(ARTICLES)) return out;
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

function renderBlocks(lang, blocks) {
  const out = [];
  for (const b of blocks) {
    const kind = b[0];
    if (kind === "h3") out.push(`<h3>${esc(b[1])}</h3>`);
    else if (kind === "p") out.push(`<p>${esc(b[1])}</p>`);
    else if (kind === "tip") out.push(`<p><strong>${lang === "en" ? "Exam tip:" : "পৰীক্ষাৰ টিপ:"}</strong> ${esc(b[1])}</p>`);
    else if (kind === "ul") out.push(`<ul>${b[1].map((x) => `<li>${esc(x)}</li>`).join("")}</ul>`);
    else if (kind === "ol") out.push(`<ol>${b[1].map((x) => `<li>${esc(x)}</li>`).join("")}</ol>`);
  }
  return out.join("\n");
}

function article(lang, a) {
  const faqHeading = lang === "en" ? "Frequently Asked Questions" : "সততে সোধা প্ৰশ্ন";
  const faqs = (a.faqs || [])
    .map(
      (f) =>
        `<details data-axo-faq="1"><summary>${esc(f.q[lang])}</summary><p class="qs12">${esc(f.a[lang])}</p></details>`
    )
    .join("\n");
  return `<article class="qs21" lang="${lang}" data-axo-lang="${lang}">
<h2>${esc(a.h2[lang])}</h2>
${renderBlocks(lang, a.blocks[lang])}
<h3>${faqHeading}</h3>
${faqs}
</article>`;
}

function sectionHTML(route, a) {
  return `<section class="section qs17 axo-extra-content" id="study-notes" data-axo-rich-notes="1" data-axo-extra="1" data-axo-path="${route}" style="scroll-margin-top:96px; box-sizing:border-box; width:calc(100% - 32px); max-width:860px; margin:0 auto; padding:18px !important; background:var(--card,#fff); border:1px solid var(--border,#e2e8f0); border-radius:16px; overflow-wrap:break-word;">
${article("en", a)}
${article("as", a)}
</section>`;
}

const SECTION_RE = /\n?<section class="section qs17 axo-extra-content" id="study-notes"[\s\S]*?<\/section>/;

function apply(key, a) {
  const route = `/exams/assam-police-combo/${key}/`;
  const block = "\n" + sectionHTML(route, a) + "\n";
  let written = 0, skipped = 0, missing = 0;
  for (const prefix of ["", "as/"]) {
    const file = path.join(ROOT, prefix, "exams", "assam-police-combo", key, "index.html");
    if (!fs.existsSync(file)) { missing++; continue; }
    const html = fs.readFileSync(file, "utf8");
    let out;
    if (SECTION_RE.test(html)) out = html.replace(SECTION_RE, block);
    else {
      const m = /<\/main>\n/.exec(html);
      if (!m) { missing++; continue; }
      out = html.slice(0, m.index + m[0].length) + block + html.slice(m.index + m[0].length);
    }
    if (out === html) { skipped++; continue; }
    if (!CHECK) fs.writeFileSync(file, out, "utf8");
    written++;
  }
  return { written, skipped, missing };
}

function main() {
  const only = (() => {
    const i = process.argv.indexOf("--only");
    return i >= 0 ? process.argv.slice(i + 1).filter((x) => !x.startsWith("--")) : null;
  })();
  const articles = loadArticles();
  let total = 0, done = 0, miss = 0;
  for (const [key, a] of Object.entries(articles)) {
    if (only && !only.includes(key.split("/").pop())) continue;
    total++;
    const r = apply(key, a);
    done += r.written;
    miss += r.missing;
    console.log(`${key}: ${r.written} file(s) ${CHECK ? "would change" : "written"}${r.missing ? `, ${r.missing} missing` : ""}`);
  }
  console.log(`topics: ${total}, files ${CHECK ? "drifted" : "changed"}: ${done}, missing: ${miss}`);
}

main();
