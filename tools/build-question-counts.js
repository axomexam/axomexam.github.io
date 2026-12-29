#!/usr/bin/env node
/* ============================================================
   axomexam — tools/build-question-counts.js

   Precomputes every question count used by the SPA and writes a small
   data/counts.json manifest:

     {
       "generatedAt": "...",
       "topicCounts":      { "<category>/<sub>/<section>/<topic>": n, ... },
       "examSectionCounts":{ "<exam>/<section>[/<subpath>]": n, ... },
       "examsTotal": N,
       "mockTotal": N,
       "questionsTotal": N,
       "pdfsTotal": N,
       "topicsTotal": N
     }

   Before this manifest existed the SPA downloaded every topic JSON
   (~24 MB) and every exam question file (~15 MB) on each page load just
   to display counts. With counts.json the browser fetches one small file
   instead, while the actual study content still loads on demand when a
   topic / exam page is opened.

   Re-run this script whenever questions are added, changed or removed:

     node tools/build-question-counts.js
   ============================================================ */

const fs = require("fs");
const path = require("path");
const { mockQuestionsNotInCore } = require("./lib/question-bank.js");

const ROOT = path.resolve(__dirname, "..");
const SAMPLE = path.join(ROOT, "data");
const CONTENT_DIR = path.join(SAMPLE, "content");
const EXAMS_DIR = path.join(ROOT, "data", "exams");
const OUT_FILE = path.join(ROOT, "data", "counts.json");

function readJSON(file) {
  try {
    return JSON.parse(fs.readFileSync(file, "utf8"));
  } catch (e) {
    return null;
  }
}

/* A content file is either an array of question objects or an object
   with a "questions" array. Anything else counts as zero. */
function countQuestions(data) {
  if (Array.isArray(data)) return data.length;
  if (data && Array.isArray(data.questions)) return data.questions.length;
  return 0;
}

function countQuestionsFile(file) {
  return countQuestions(readJSON(file));
}

/* A question bank is a list of objects carrying a stem plus options/key.
   Metadata lists (index.json, category manifests) do not match. */
function questionBankLength(data) {
  if (Array.isArray(data)) {
    const first = data[0];
    if (!first || typeof first !== "object" || Array.isArray(first)) return 0;
    const hasStem = "q" in first || "question" in first ||
      "question_en" in first || "question_as" in first;
    const hasAnswer = "options" in first || "options_en" in first ||
      "correct" in first || "a" in first ||
      "answer_en" in first || "answer_as" in first;
    return hasStem && hasAnswer ? data.length : 0;
  }
  if (data && Array.isArray(data.questions)) return data.questions.length;
  return 0;
}

/* Raw entry count for the hero: every question-answer entry under data/,
   including questions that mock sets reuse from the core banks. The
   deduplicated mockTotal stays in the manifest for other consumers. */
/* Distinct PDF documents under data/. The same note can be served from
   both data/pdfs and data/download, so count each filename once. */
function countUniquePdfs() {
  const names = new Set();
  const walk = (dir) => {
    let entries = [];
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch (e) {
      return;
    }
    for (const entry of entries) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) walk(full);
      else if (/\.pdf$/i.test(entry.name)) names.add(entry.name.toLowerCase());
    }
  };
  walk(SAMPLE);
  return names.size;
}

function countAllQuestionEntries() {
  let total = 0;
  const walk = (dir) => {
    let entries = [];
    try {
      entries = fs.readdirSync(dir, { withFileTypes: true });
    } catch (e) {
      return;
    }
    for (const entry of entries) {
      const full = path.join(dir, entry.name);
      if (entry.isDirectory()) {
        walk(full);
      } else if (/\.json$/i.test(entry.name) && !/^index\.json$/i.test(entry.name)) {
        total += questionBankLength(readJSON(full));
      }
    }
  };
  walk(SAMPLE);
  return total;
}

/* ------------------------------------------------------------------
   Practice categories → topicCounts
   Mirrors API.getTopic() resolution in js/api.js so the precomputed
   value is exactly what the old runtime loader produced.
   ------------------------------------------------------------------ */
const categoriesData = readJSON(path.join(SAMPLE, "categories.json")) || { categories: [] };
const topicCounts = {};

function resolveTopicFile(cat, sub, topicId) {
  const layout = cat.contentLayout;
  const rels = [];
  if (layout === "flat") {
    rels.push(`${cat.id}/${topicId}.json`);
  } else {
    if (sub && sub.id) {
      if (sub.id === topicId) rels.push(`${cat.id}/${sub.id}.json`);
      rels.push(`${cat.id}/${sub.id}/${topicId}.json`);
    }
    rels.push(`${cat.id}/${topicId}.json`);
  }
  for (const rel of rels) {
    const file = path.join(CONTENT_DIR, rel);
    if (fs.existsSync(file)) return file;
  }
  return null;
}

function addTopic(cat, sub, section, topic) {
  const key = [cat.id, sub ? sub.id : "", section ? section.id : ""]
    .filter(Boolean)
    .concat([topic.id])
    .join("/");
  const file = resolveTopicFile(cat, sub, topic.id);
  topicCounts[key] = file ? countQuestionsFile(file) : 0;
}

function walkCategory(cat) {
  const subs = cat.subcategories || [];
  if (subs.length) {
    subs.forEach((sub) => {
      const sections = sub.sections || [];
      if (sections.length) {
        sections.forEach((sec) => (sec.topics || []).forEach((tp) => addTopic(cat, sub, sec, tp)));
      } else if ((sub.topics || []).length) {
        (sub.topics || []).forEach((tp) => addTopic(cat, sub, null, tp));
      } else {
        const key = [cat.id, sub.id].join("/");
        const file = resolveTopicFile(cat, sub, sub.id);
        topicCounts[key] = file ? countQuestionsFile(file) : 0;
      }
    });
  } else {
    const sections = cat.sections || [];
    if (sections.length) {
      sections.forEach((sec) => (sec.topics || []).forEach((tp) => addTopic(cat, null, sec, tp)));
    } else {
      (cat.topics || []).forEach((tp) => addTopic(cat, null, null, tp));
    }
  }
}

(categoriesData.categories || []).forEach(walkCategory);

/* ------------------------------------------------------------------
   "Your Exams" library → examSectionCounts + examsTotal
   Mirrors examSectionQuestionCount() / examSubtreeQuestionCount() in
   js/app.js. Every exam with question files is counted, including a book
   whose listing still says "coming-soon" but whose topic pages are live
   (the Assam Police Combo book is the current example). Syllabus sections
   are ignored, exactly like the runtime hero counter.
   ------------------------------------------------------------------ */
const examsIndexData = readJSON(path.join(EXAMS_DIR, "index.json")) || { exams: [] };
const exams = Array.isArray(examsIndexData) ? examsIndexData : (examsIndexData.exams || []);
const examSectionCounts = {};

function countLeafQuestions(examId, sectionId, subPath) {
  const dir = path.join(EXAMS_DIR, examId, sectionId, ...subPath);
  let entries = [];
  try {
    entries = fs.readdirSync(dir);
  } catch (e) {
    return 0;
  }
  let total = 0;
  for (const name of entries) {
    if (!/\.json$/i.test(name)) continue;
    if (/^index\.json$/i.test(name)) continue;
    total += countQuestionsFile(path.join(dir, name));
  }
  return total;
}

function countSubtree(examId, sectionId, subPath, node) {
  const children = (node && Array.isArray(node.subcategories)) ? node.subcategories : [];
  let total = 0;
  if (children.length) {
    for (const child of children) {
      total += countSubtree(examId, sectionId, subPath.concat(child.id), child);
    }
    /* A hub page can opt in to carrying its own question bank by putting
       "countOwnQuestions": true in its index.json. Without the flag the hub
       stays a pure folder, so older books keep their old counts. */
    let ownQuestions = false;
    try {
      const meta = JSON.parse(fs.readFileSync(
        path.join(EXAMS_DIR, examId, sectionId, ...subPath, "index.json"), "utf8"));
      ownQuestions = meta.countOwnQuestions === true;
    } catch (e) {}
    if (ownQuestions) {
      total += countLeafQuestions(examId, sectionId, subPath);
    }
  } else {
    total = countLeafQuestions(examId, sectionId, subPath);
  }
  examSectionCounts[`${examId}/${sectionId}/${subPath.join("/")}`] = total;
  return total;
}

let examsTotal = 0;
for (const exam of exams) {
  if (!exam) continue;
  const sections = Array.isArray(exam.sections) ? exam.sections : [];
  for (const sec of sections) {
    if (!sec || sec.type === "syllabus") continue;
    const subs = Array.isArray(sec.subcategories) ? sec.subcategories : [];
    let n = 0;
    if (subs.length) {
      for (const sub of subs) {
        n += countSubtree(exam.id, sec.id, [sub.id], sub);
      }
    } else {
      n = countQuestionsFile(path.join(EXAMS_DIR, exam.id, `${sec.id}.json`));
    }
    examSectionCounts[`${exam.id}/${sec.id}`] = n;
    examsTotal += n;
  }
}

/* ------------------------------------------------------------------
   Homepage "Topics" total.

   The hero counter used to be just the practice-library topic index, so
   adding a whole exam book (or a Current Affairs category) never moved it.
   Sum every topic the site actually serves instead:

     practice topics + exam-book topics + current-affairs topics
       + trending topics
   ------------------------------------------------------------------ */
const practiceTopicCount = Object.keys(topicCounts).length;

/* Exam-book topics are the deepest nodes in the section tree — the ones
   that actually carry a question bank. */
const examTopicCount = (() => {
  const keys = Object.keys(examSectionCounts);
  return keys.filter((k) => !keys.some((o) => o !== k && o.startsWith(k + "/"))).length;
})();

const caIndex = readJSON(path.join(SAMPLE, "current-affairs", "index.json")) || {};
const caTopicCount = Array.isArray(caIndex.categories) ? caIndex.categories.length : 0;

let trendingTopicCount = 0;
try {
  trendingTopicCount = fs
    .readdirSync(path.join(SAMPLE, "trending-topics"))
    .filter((n) => /\.json$/i.test(n)).length;
} catch (e) {}

const topicsTotal = practiceTopicCount + examTopicCount + caTopicCount + trendingTopicCount;

/* ------------------------------------------------------------------
   Mock-test questions that add to the homepage total.

   The mock banks (data/mock-test, data/exam-mock-sets) are built from the
   practice and exam-book banks, so most of their questions are already
   counted in topicCounts + examsTotal. Counting the new ones only keeps the
   homepage total from double-counting ~2/3 of every mock set.
   ------------------------------------------------------------------ */
const mockTotal = mockQuestionsNotInCore(ROOT);
const questionsTotal = countAllQuestionEntries();
const pdfsTotal = countUniquePdfs();

/* ------------------------------------------------------------------ */
const output = {
  generatedAt: new Date().toISOString(),
  topicCounts,
  examSectionCounts,
  examsTotal,
  mockTotal,
  questionsTotal,
  pdfsTotal,
  topicsTotal,
};

// Do not generate a timestamp-only change when syncing an edited question.
const previous = process.argv.includes("--if-changed") && readJSON(OUT_FILE);
if (previous && JSON.stringify({ ...output, generatedAt: previous.generatedAt }) === JSON.stringify(previous)) {
  console.log("Question counts unchanged");
} else {
  fs.writeFileSync(OUT_FILE, JSON.stringify(output, null, 2) + "\n");
}
console.log(
  `${path.relative(ROOT, OUT_FILE)} — ` +
  `${Object.keys(topicCounts).length} topics, ` +
  `${Object.keys(examSectionCounts).length} exam sections, ` +
  `examsTotal=${examsTotal}, topicsTotal=${topicsTotal}` +
  ` (practice ${practiceTopicCount} + exam ${examTopicCount} + ` +
  `current-affairs ${caTopicCount} + trending ${trendingTopicCount}), ` +
  `mockTotal=${mockTotal} new mock-test questions, ` +
  `questionsTotal=${questionsTotal} entries, pdfsTotal=${pdfsTotal} PDFs`
);
