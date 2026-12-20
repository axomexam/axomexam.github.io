#!/usr/bin/env node
/* ============================================================
   axomexam — tools/sync-home-hero-count.js

   Keeps the question count in the committed homepage hero block in
   step with the data the site actually ships.

   The homepage number is rendered by js/app.js at runtime, but crawlers
   and no-JS visitors only ever see the value written into the committed
   index.html. That static value used to be edited by hand, so it went
   stale every time questions were added. This tool recomputes it from
   the same sources the runtime uses and rewrites the block:

     topicCounts (data/counts.json) + examsTotal (data/counts.json)
       + mockTotal (data/counts.json, deduped mock-test questions)
       + current-affairs questions + trending questions

   Run after any content change (see AGENTS.md build pipeline):

     node tools/sync-home-hero-count.js            # apply
     node tools/sync-home-hero-count.js --check    # report drift only
   ============================================================ */

const fs = require("fs");
const path = require("path");

const ROOT = path.resolve(__dirname, "..");
const HOME = path.join(ROOT, "index.html");
const HOME_AS = path.join(ROOT, "as", "index.html");
const CHECK = process.argv.includes("--check");
const HOMES = [
  { file: HOME, lang: "en" },
  { file: HOME_AS, lang: "as" },
];

/* Same constant as tools/prerender.js and js/app.src.js. */
const PDF_NOTE_COUNT = 21;

function readJSON(file) {
  try {
    return JSON.parse(fs.readFileSync(file, "utf8"));
  } catch (e) {
    return null;
  }
}

function countQuestionsFile(file) {
  const d = readJSON(file);
  if (Array.isArray(d)) return d.length;
  if (d && Array.isArray(d.questions)) return d.questions.length;
  return 0;
}

/* Every question file in a directory, ignoring the index.json manifest. */
function sumQuestionDir(dir) {
  let total = 0;
  let entries;
  try {
    entries = fs.readdirSync(dir, { withFileTypes: true });
  } catch (e) {
    return 0;
  }
  for (const e of entries) {
    if (!e.isFile()) continue;
    if (!/\.json$/i.test(e.name) || /^index\.json$/i.test(e.name)) continue;
    total += countQuestionsFile(path.join(dir, e.name));
  }
  return total;
}

/* Mirrors homepageQuestionTotal() in tools/prerender.js. */
function homepageTotals() {
  const counts = readJSON(path.join(ROOT, "data", "counts.json")) || {};

  /* The manifest's raw entry count is authoritative: it includes every
     question-answer entry under data/, including mock-set questions that
     reuse a core bank question. Fall back to the old deduplicated sum only
     when an older manifest has no questionsTotal. */
  if (typeof counts.questionsTotal === "number") {
    const topics = typeof counts.topicsTotal === "number"
      ? counts.topicsTotal
      : Object.keys(counts.topicCounts || {}).length;
    const pdfs = typeof counts.pdfsTotal === "number" ? counts.pdfsTotal : PDF_NOTE_COUNT;
    return { questions: counts.questionsTotal, topics, pdfs };
  }

  let questions = 0;
  const topicCounts = counts.topicCounts || {};
  for (const k of Object.keys(topicCounts)) questions += Number(topicCounts[k]) || 0;
  questions += Number(counts.examsTotal) || 0;

  /* Mock-test questions that are not already in the practice / exam banks.
     The manifest stores only the new ones (build-question-counts.js dedupes),
     so this adds them without double-counting the questions the mock sets
     reuse from data/content and data/exams. */
  questions += Number(counts.mockTotal) || 0;

  const caDir = path.join(ROOT, "data", "current-affairs");
  try {
    for (const e of fs.readdirSync(caDir, { withFileTypes: true })) {
      if (e.isDirectory()) questions += sumQuestionDir(path.join(caDir, e.name));
    }
  } catch (e) {}

  const trendingDir = path.join(ROOT, "data", "trending-topics");
  let trendingFiles = [];
  try {
    trendingFiles = fs.readdirSync(trendingDir).filter((n) => /\.json$/i.test(n));
  } catch (e) {}
  for (const f of trendingFiles) questions += countQuestionsFile(path.join(trendingDir, f));

  /* The topic total spans every library the site serves — practice topics,
     exam-book topics, current-affairs categories and trending topics — so
     adding a new book or category moves the counter. build-question-counts.js
     computes and stores it; fall back to the practice-library length if an
     older manifest is present. */
  const topics =
    typeof counts.topicsTotal === "number"
      ? counts.topicsTotal
      : Object.keys(topicCounts).length + trendingFiles.length;

  const pdfs = typeof counts.pdfsTotal === "number" ? counts.pdfsTotal : PDF_NOTE_COUNT;
  return { questions, topics, pdfs };
}

function fmt(n) {
  return n.toLocaleString("en-US");
}

/* Rebuild the block with the indentation it already has, so the edit is a
   pure number swap and never shifts the surrounding markup. */
function buildBlock(t, indent, lang) {
  const i = indent;
  const labels = lang === "as"
    ? { questions: "প্ৰশ্ন", topics: "বিষয়", pdfs: "PDF" }
    : { questions: "Questions", topics: "Topics", pdfs: "PDFs" };
  return `${i}<div class="hero-stats">
${i}  <div class="stat"><b>${fmt(t.questions)}+</b><span>${labels.questions}</span></div>
${i}  <div class="stat"><b>${fmt(t.topics)}+</b><span>${labels.topics}</span></div>
${i}  <div class="stat"><b>${fmt(t.pdfs)}+</b><span>${labels.pdfs}</span></div>
${i}</div>`;
}

function main() {
  const totals = homepageTotals();
  const summary =
    `${fmt(totals.questions)} questions, ${fmt(totals.topics)} topics, ` +
    `${fmt(totals.pdfs)} PDFs`;
  let drift = false;

  for (const { file, lang } of HOMES) {
    let html;
    try {
      html = fs.readFileSync(file, "utf8");
    } catch (e) {
      console.error(`sync-home-hero-count: cannot read ${file}`);
      process.exit(1);
    }

    const re = /(^[ \t]*)<div class="hero-stats">[\s\S]*?<\/div>\s*<\/div>/m;
    const match = html.match(re);
    if (!match) {
      console.error(`sync-home-hero-count: hero-stats block not found in ${file}`);
      process.exit(1);
    }

    const current = match[0];
    const desired = buildBlock(totals, match[1], lang);

    if (current === desired) {
      console.log(`sync-home-hero-count: ${file} up to date (${summary})`);
      continue;
    }

    if (CHECK) {
      console.error(`sync-home-hero-count: DRIFT in ${file}`);
      console.error("  current:\n" + current);
      console.error("  desired:\n" + desired);
      drift = true;
      continue;
    }

    fs.writeFileSync(file, html.replace(re, desired), "utf8");
    console.log(`sync-home-hero-count: updated ${file} to ${summary}`);
  }

  if (CHECK && drift) process.exit(1);
}

main();
