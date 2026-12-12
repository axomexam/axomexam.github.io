#!/usr/bin/env node
"use strict";

/*
 * tools/build-short-notes.js
 *
 * Renders the Short Notes feature from data/short-notes/ into static pages:
 *
 *   /short-notes/                  hub (English)
 *   /short-notes/<category>/       one page per category that has notes
 *   /as/short-notes/...            the same pages in Assamese
 *
 * The pages are plain static HTML, so Googlebot and a reader with JavaScript
 * off both get the full note text. The site's SPA router leaves these routes
 * alone (see the `short-notes` branch in js/app.src.js).
 *
 * Data contract
 * -------------
 *   data/short-notes/categories.json   ordered subject list (en + as names)
 *   data/short-notes/notes/<slug>.json one file per note, bilingual
 *
 * A category page is written only when that category has at least one note,
 * so the site never ships an empty "coming soon" page. Categories without
 * notes still appear in the chip bar, marked as coming soon.
 *
 * Usage:
 *   node tools/build-short-notes.js            # write pages + sitemap entries
 *   node tools/build-short-notes.js --check    # report drift, write nothing
 */

const fs = require("fs");
const path = require("path");

const ROOT = process.cwd();
const BASE = "https://axomexam.in";
const DATA_DIR = path.join(ROOT, "data", "short-notes");
const NOTES_DIR = path.join(DATA_DIR, "notes");
const CHECK = process.argv.includes("--check");

const readJSON = (p) => JSON.parse(fs.readFileSync(p, "utf8"));

const esc = (s) =>
  String(s == null ? "" : s)
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;")
    .replace(/"/g, "&quot;")
    .replace(/'/g, "&#39;");

/* Search engines cut a description at the first sentence that does not fit,
   so an ellipsis only advertises truncation. End on a sentence where one fits,
   otherwise on a word, and always close with a full stop. */
/* Owner rule: every figure stays in ASCII digits, Assamese text included.
   The helper survives so call sites do not change, but it no longer converts. */
const num = (lang, v) => String(v);

const clamp = (s, n) => {
  s = String(s || "").replace(/\s+/g, " ").trim();
  if (s.length <= n) return s;
  const cut = s.slice(0, n);
  const sentence = Math.max(
    cut.lastIndexOf(". "),
    cut.lastIndexOf("? "),
    cut.lastIndexOf("! "),
    cut.lastIndexOf("। ")
  );
  if (sentence > n * 0.45) return cut.slice(0, sentence + 1);
  return cut.slice(0, cut.lastIndexOf(" ")).replace(/[,;:.\-–—]$/, "") + ".";
};

/* ------------------------------------------------------------------ */
/* data                                                                */
/* ------------------------------------------------------------------ */

const CATEGORY_FILE = readJSON(path.join(DATA_DIR, "categories.json"));
const CATEGORIES = CATEGORY_FILE.categories;
const GROUPS = CATEGORY_FILE.groups || [];

const NOTES = fs
  .readdirSync(NOTES_DIR)
  .filter((f) => f.endsWith(".json"))
  .map((f) => ({ file: path.join(NOTES_DIR, f), ...readJSON(path.join(NOTES_DIR, f)) }));

const byCategory = new Map();
for (const note of NOTES) {
  if (!byCategory.has(note.category)) byCategory.set(note.category, []);
  byCategory.get(note.category).push(note);
}
for (const list of byCategory.values()) {
  list.sort((a, b) => (a.order || 100) - (b.order || 100) || a.slug.localeCompare(b.slug));
}

const known = new Set(CATEGORIES.map((c) => c.slug));
const orphan = NOTES.filter((n) => !known.has(n.category));
if (orphan.length) {
  console.error(`Unknown category on: ${orphan.map((n) => n.slug).join(", ")}`);
  process.exit(1);
}

const catsWithNotes = CATEGORIES.filter((c) => byCategory.has(c.slug));

/* ------------------------------------------------------------------ */
/* icons                                                               */
/* ------------------------------------------------------------------ */

const ICONS = {
  landmark: '<path d="M3 21h18"/><path d="M5 21V10"/><path d="M9 21V10"/><path d="M15 21V10"/><path d="M19 21V10"/><path d="m12 3 8 5H4z"/>',
  book: '<path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20V2H6.5A2.5 2.5 0 0 0 4 4.5z"/><path d="M4 19.5A2.5 2.5 0 0 0 6.5 22H20v-5"/>',
  globe: '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3a14 14 0 0 1 0 18 14 14 0 0 1 0-18z"/>',
  river: '<path d="M4 20c4 0 4-4 8-4s4 4 8 4"/><path d="M4 13c4 0 4-4 8-4s4 4 8 4"/><path d="M4 6c4 0 4-4 8-4s4 4 8 4"/>',
  mountain: '<path d="m3 20 6-11 4 6 2-3 6 8z"/>',
  coins: '<ellipse cx="12" cy="6" rx="7" ry="3"/><path d="M5 6v6c0 1.7 3.1 3 7 3s7-1.3 7-3V6"/><path d="M5 12v6c0 1.7 3.1 3 7 3s7-1.3 7-3v-6"/>',
  leaf: '<path d="M11 20A7 7 0 0 1 9.8 6.1C15.5 5 17 4.5 19 2c1 2 2 4.2 2 8 0 5.5-4.8 10-10 10z"/><path d="M2 21c0-3 1.9-5.4 5.1-6"/>',
  crown: '<path d="m3 8 4 3 5-7 5 7 4-3-2 11H5z"/>',
  scale: '<path d="M12 3v18"/><path d="M7 21h10"/><path d="M5 7h14"/><path d="m5 7-3 6h6z"/><path d="m19 7-3 6h6z"/>',
  music: '<path d="M9 18V5l10-2v13"/><circle cx="6" cy="18" r="3"/><circle cx="16" cy="16" r="3"/>',
  calendar: '<rect x="3" y="4" width="18" height="17" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/>',
  flag: '<path d="M5 22V2"/><path d="M5 3c4 0 4 3 8 3s4-3 8-3v10c-4 0-4-3-8-3s-4 3-8 3"/>',
  map: '<path d="m9 4 6 2 6-2v14l-6 2-6-2-6 2V6z"/><path d="M9 4v14M15 6v14"/>',
  users: '<circle cx="9" cy="8" r="3.5"/><path d="M2.5 20c0-3.5 3-5.5 6.5-5.5s6.5 2 6.5 5.5"/><path d="M16 4.5a3.5 3.5 0 0 1 0 7"/><path d="M17.5 14.6c2.4.5 4 2.1 4 4.4"/>',
  bridge: '<path d="M2 8v13"/><path d="M22 8v13"/><path d="M2 15c6 0 10-7 10-7s4 7 10 7"/><path d="M2 21h20"/>',
  droplet: '<path d="M12 2.5s6 6.6 6 11a6 6 0 0 1-12 0c0-4.4 6-11 6-11z"/>',
  sun: '<circle cx="12" cy="12" r="4"/><path d="M12 2v2M12 20v2M4.9 4.9l1.4 1.4M17.7 17.7l1.4 1.4M2 12h2M20 12h2M4.9 19.1l1.4-1.4M17.7 6.3l1.4-1.4"/>',
  award: '<circle cx="12" cy="9" r="5"/><path d="m8.5 13.5-1.5 8 5-3 5 3-1.5-8"/>',
  flask: '<path d="M9 3h6"/><path d="M10 3v5.5L5.2 17a2 2 0 0 0 1.8 3h10a2 2 0 0 0 1.8-3L14 8.5V3"/>',
  plane: '<path d="M2 12l20-8-8 20-2-8z"/>',
  paw: '<circle cx="7" cy="8" r="2"/><circle cx="12" cy="6" r="2"/><circle cx="17" cy="8" r="2"/><path d="M12 11c3 0 5 2.2 5 4.5S15 20 12 20s-5-2.2-5-4.5S9 11 12 11z"/>',
  lotus: '<path d="M12 21c-4 0-7-2.5-7-6 0 0 3 .5 7 4 4-3.5 7-4 7-4 0 3.5-3 6-7 6z"/><path d="M12 19c0-5 2-8 5-10-1 4-2 7-5 10z"/><path d="M12 19c0-5-2-8-5-10 1 4 2 7 5 10z"/>',
};

const icon = (key) =>
  `<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">${ICONS[key] || ICONS.book}</svg>`;

/* ------------------------------------------------------------------ */
/* chrome (head, header, footer) borrowed from a live page             */
/* ------------------------------------------------------------------ */

const LEAF = { en: "exam-wise-mock-test/index.html", as: "as/exam-wise-mock-test/index.html" };

function chromeFor(lang) {
  const leaf = fs.readFileSync(path.join(ROOT, LEAF[lang]), "utf8");
  return {
    head: leaf.slice(leaf.indexOf("<head>"), leaf.indexOf("</head>") + "</head>".length),
    bodyOpen: leaf.slice(leaf.indexOf("<body"), leaf.indexOf('<main id="app"')),
    footer: leaf.slice(leaf.indexOf('<footer class="site-footer">')),
  };
}

const CHROME = { en: chromeFor("en"), as: chromeFor("as") };

function headFor({ lang, title, desc, urlEn, urlAs, jsonld }) {
  let head = CHROME[lang].head;
  const set = (re, val) => {
    head = head.replace(re, val);
  };

  head = head.replace(
    /<link rel="alternate" hreflang="(en|as|x-default)" href="[^"]*" \/>\s*/g,
    ""
  );

  set(/<title>[\s\S]*?<\/title>/, `<title>${esc(title)}</title>`);
  set(/<meta name="description"[^>]*>/, `<meta name="description" content="${esc(desc)}" />`);
  set(/<link rel="canonical"[^>]*>/, `<link rel="canonical" href="${lang === "as" ? urlAs : urlEn}" />`);
  set(/<meta property="og:title"[^>]*>/, `<meta property="og:title" content="${esc(title)}" />`);
  set(/<meta property="og:description"[^>]*>/, `<meta property="og:description" content="${esc(desc)}" />`);
  set(/<meta property="og:url"[^>]*>/, `<meta property="og:url" content="${lang === "as" ? urlAs : urlEn}" />`);
  set(/<meta property="og:locale"[^>]*>/, `<meta property="og:locale" content="${lang === "as" ? "as_IN" : "en_IN"}" />`);
  set(/<meta property="og:locale:alternate"[^>]*>/, `<meta property="og:locale:alternate" content="${lang === "as" ? "en_IN" : "as_IN"}" />`);
  set(/<meta name="twitter:title"[^>]*>/, `<meta name="twitter:title" content="${esc(title)}" />`);
  set(/<meta name="twitter:description"[^>]*>/, `<meta name="twitter:description" content="${esc(desc)}" />`);

  const alts =
    `  <link rel="alternate" hreflang="en" href="${urlEn}" />\n` +
    `  <link rel="alternate" hreflang="as" href="${urlAs}" />\n` +
    `  <link rel="alternate" hreflang="x-default" href="${urlEn}" />\n`;

  const canonicalLine = new RegExp(`<link rel="canonical"[^>]*>`);
  head = head.replace(canonicalLine, (m) => m + "\n" + alts.trimEnd());

  const ldStart = head.indexOf('<script type="application/ld+json">');
  if (ldStart >= 0) {
    const ldEnd = head.indexOf("</script>", ldStart) + "</script>".length;
    head =
      head.slice(0, ldStart) +
      `<script type="application/ld+json">${JSON.stringify(jsonld)}</script>` +
      head.slice(ldEnd);
  }
  return head;
}

function bodyOpenFor(lang, urlEn, urlAs) {
  let body = CHROME[lang].bodyOpen;
  const prefix = lang === "as" ? "/as" : "";
  body = body.replace(
    /(<li><a class="nav-link" href="(\/as)?\/exam-wise-mock-test\/">Exam-wise Mock Test<\/a><\/li>)/,
    `$1<li><a class="nav-link" href="${prefix}/short-notes/">Short Notes</a></li>`
  );
  const toggle =
    lang === "as"
      ? `<div class="desktop-lang-toggle" data-lang-switch="1"><a class="lang-link" href="${urlEn}" hreflang="en" lang="en" title="Read in English">EN</a><span class="lang-link is-active" lang="as">অসমীয়া</span></div>`
      : `<div class="desktop-lang-toggle" data-lang-switch="1"><span class="lang-link is-active" lang="en">EN</span><a class="lang-link" href="${urlAs}" hreflang="as" lang="as" title="অসমীয়াত পঢ়ক">অসমীয়া</a></div>`;
  body = body.replace(/<div class="desktop-lang-toggle"[\s\S]*?<\/div>/, toggle);
  return body;
}

/* ------------------------------------------------------------------ */
/* shared bits                                                         */
/* ------------------------------------------------------------------ */

const UI = {
  en: {
    home: "Home",
    hub: "Short Notes",
    readIn: "Read in",
    english: "English",
    assamese: "অসমীয়া",
    all: "All subjects",
    filterAll: "All",
    filterLabel: "Filter subjects",
    soon: "Notes coming soon",
    soonShort: "Soon",
    newBadge: "NEW",
    sources: "Source",
    updated: "Last updated",
    next: "Next subject",
    related: "Related short notes",
    published: "Published",
    author: "Author",
    reviewer: "Reviewed by",
    howWeReview: "How we review",
    tip: "Exam tip",
    hubTitle: "Short Notes for Assam Competitive Exams",
    hubDesc:
      "Free bilingual short notes for ADRE, Assam Police, APSC, SSC and Railway exams — one-page revision of Assam and world history, geography, polity and science.",
    hubIntro:
      "Short Notes are one-page revision sheets, not full chapters. Each note keeps only what an objective paper asks: the dates, names, articles, units and one-line reasons you need in the last week before the exam.",
    credit:
      "Every note on this page is written from standard reference works, checked by the editorial team before publication, and dated so you can see how current it is.",
    hubHow: "How to use Short Notes",
    hubHowPoints: [
      "Filter by section, then pick a subject card. Every subject page holds one or more notes, shortest first.",
      "Read the fact box, then cover the right-hand column and recall it. That is the whole revision.",
      "Switch to অসমীয়া with the language button above the notes if you read faster in Assamese.",
      "Use the exam tip at the end of each note to see how the fact is turned into a question."
    ],
    faqTitle: "Frequently asked questions",
    faq: [
      [
        "What are Short Notes on axomexam?",
        "Short Notes are compact revision sheets for objective exams. Each one collects the facts of a single topic — dates, names, articles, units and one-line reasons — in a form you can revise in a few minutes."
      ],
      [
        "Are the Short Notes available in Assamese?",
        "Yes. Every note is written in both English and Assamese, and the language button above the notes switches between the two pages."
      ],
      [
        "Which exams are the Short Notes useful for?",
        "They cover the general-studies portion of ADRE, Assam Police, APSC, DHS and DME, SSC and Railway papers, so the same note works for more than one exam."
      ]
    ],
    catIntro: (name) =>
      `Free ${name} short notes for ADRE, APSC and Assam Police, written in English and Assamese, each one keeping only what an objective paper asks and linked to its source.`,
    catHow: "How to revise this subject",
    catHowPoints: [
      "Read the fact box first — those are the values a question is most likely to test.",
      "Say the table or list aloud once, then hide it and repeat from memory.",
      "Come back after a day and read only the exam tip; if it feels obvious, the note is learnt."
    ]
  },
  as: {
    home: "মুখ্য পৃষ্ঠা",
    hub: "চমু টোকা",
    readIn: "পঢ়াৰ ভাষা",
    english: "English",
    assamese: "অসমীয়া",
    all: "সকলো বিষয়",
    filterAll: "সকলো",
    filterLabel: "বিষয় বাছনি কৰক",
    soon: "টোকা সোনকালে আহিব",
    soonShort: "শীঘ্ৰে",
    newBadge: "নতুন",
    sources: "উৎস",
    updated: "শেহতীয়া আপডেট",
    next: "পৰৱৰ্তী বিষয়",
    related: "সম্পৰ্কীয় চমু টোকা",
    published: "প্ৰকাশ",
    author: "লেখক",
    reviewer: "পৰ্যালোচনা",
    howWeReview: "আমি কেনেকৈ পৰ্যালোচনা কৰো",
    tip: "পৰীক্ষাৰ টিপছ",
    hubTitle: "অসম প্ৰতিযোগিতামূলক পৰীক্ষাৰ বাবে চমু টোকা",
    hubDesc:
      "ADRE, অসম আৰক্ষী, APSC, SSC আৰু ৰে’লৱে পৰীক্ষাৰ বাবে বিনামূলীয়া দ্বিভাষিক চমু টোকা — অসম আৰু বিশ্ব ইতিহাস, ভূগোল, ৰাজনীতি আৰু বিজ্ঞানৰ এক-পৃষ্ঠাৰ পুনৰালোচনা।",
    hubIntro:
      "চমু টোকা সম্পূৰ্ণ অধ্যায় নহয় — এক-পৃষ্ঠাৰ পুনৰালোচনা পত্ৰ। প্ৰতিটো টোকাত বস্তুনিষ্ঠ প্ৰশ্নপত্ৰই সোধা কথাখিনিহে ৰখা হয়: তাৰিখ, নাম, অনুচ্ছেদ, একক আৰু এশাৰী কাৰণ — পৰীক্ষাৰ আগৰ শেষ সপ্তাহত যিখিনি প্ৰয়োজন।",
    credit:
      "এই পৃষ্ঠাৰ প্ৰতিটো টোকা প্ৰামাণ্য গ্ৰন্থৰ পৰা লিখা, প্ৰকাশৰ আগতে সম্পাদকীয় দলে পৰীক্ষা কৰা, আৰু তাৰিখ দিয়া থাকে যাতে আপুনি ই কিমান শেহতীয়া দেখিব পাৰে।",
    hubHow: "চমু টোকা কেনেকৈ ব্যৱহাৰ কৰিব",
    hubHowPoints: [
      "শাখা অনুসৰি ফিল্টাৰ কৰি এটা বিষয়ৰ কাৰ্ড বাছক। প্ৰতিটো বিষয়ৰ পৃষ্ঠাত এখন বা ততোধিক টোকা আছে।",
      "তথ্য-বাকচটো পঢ়ি সোঁফালৰ স্তম্ভ ঢাকি মনত পেলাওক। এইটোৱেই গোটেই পুনৰালোচনা।",
      "অসমীয়াত বেগী পঢ়িলে টোকাৰ ওপৰৰ ভাষা বুটামেৰে অসমীয়ালৈ সলনি কৰক।",
      "প্ৰতিটো টোকাৰ শেষত থকা পৰীক্ষাৰ টিপছত তথ্যটো কেনেকৈ প্ৰশ্ন হয় চাওক।"
    ],
    faqTitle: "সততে সোধা প্ৰশ্ন",
    faq: [
      [
        "axomexam ৰ চমু টোকা কি?",
        "চমু টোকা হৈছে বস্তুনিষ্ঠ পৰীক্ষাৰ বাবে চমু পুনৰালোচনা পত্ৰ। প্ৰতিখনত এটা বিষয়ৰ তথ্য — তাৰিখ, নাম, অনুচ্ছেদ, একক আৰু এশাৰী কাৰণ — কেইমিনিটত পুনৰালোচনা কৰিব পৰাকৈ সজোৱা থাকে।"
      ],
      [
        "চমু টোকা অসমীয়াত উপলব্ধ নেকি?",
        "হয়। প্ৰতিটো টোকা ইংৰাজী আৰু অসমীয়া দুয়ো ভাষাতে লেখা, আৰু টোকাৰ ওপৰৰ ভাষা বুটামেৰে দুয়ো পৃষ্ঠাৰ মাজত সলনি কৰিব পাৰি।"
      ],
      [
        "চমু টোকা কোন কোন পৰীক্ষাৰ বাবে উপযোগী?",
        "এইবোৰে ADRE, অসম আৰক্ষী, APSC, DHS আৰু DME, SSC আৰু ৰে’লৱে পৰীক্ষাৰ সাধাৰণ জ্ঞান অংশ সামৰি লয়, গতিকে এখনেই টোকা একাধিক পৰীক্ষাৰ বাবে কামত আহে।"
      ]
    ],
    catIntro: (name) =>
      `${name}ৰ বাবে ADRE, APSC আৰু অসম আৰক্ষীৰ বিনামূলীয়া চমু টোকা — ইংৰাজী আৰু অসমীয়া দুয়ো ভাষাত, প্ৰতিটো টোকাত কেৱল বস্তুনিষ্ঠ প্ৰশ্নপত্ৰই সোধা কথাখিনি আৰু শেষত উৎসৰ লিংক।`,
    catHow: "এই বিষয় কেনেকৈ পুনৰালোচনা কৰিব",
    catHowPoints: [
      "প্ৰথমে তথ্য-বাকচটো পঢ়ক — প্ৰশ্নত সোধাৰ সম্ভাৱনা তাতেই সৰ্বাধিক।",
      "তালিকা বা তালিকাখন এবাৰ মাতি পঢ়ক, তাৰ পিছত ঢাকি মনৰ পৰা পুনৰ কওক।",
      "এদিনৰ পিছত ঘূৰি আহি কেৱল পৰীক্ষাৰ টিপছটো পঢ়ক; সহজ লাগিলে টোকাটো শিকা হ’ল।"
    ]
  }
};

const MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September", "October", "November", "December"];

function dateLabel(iso, lang) {
  const m = /^(\d{4})-(\d{2})-(\d{2})$/.exec(iso || "");
  if (!m) return iso || "";
  if (lang === "as") return `${Number(m[3])} ${MONTHS[Number(m[2]) - 1]} ${m[1]}`;
  return `${Number(m[3])} ${MONTHS[Number(m[2]) - 1]} ${m[1]}`;
}

function langPath(lang, slug) {
  const base = lang === "as" ? "/as/short-notes" : "/short-notes";
  return slug ? `${base}/${slug}/` : `${base}/`;
}

function abs(p) {
  return BASE + p;
}

/* ------------------------------------------------------------------ */
/* page pieces                                                         */
/* ------------------------------------------------------------------ */

function editorialMeta(lang, updated) {
  const u = UI[lang];
  const team = lang === "as" ? "/as/editorial-team/" : "/editorial-team/";
  const policy = lang === "as" ? "/as/editorial-policy/" : "/editorial-policy/";
  return `<div class="editorial-meta"><span class="editorial-meta-item"><strong>${u.author}:</strong> <a href="${team}#axomexam-team">axomexam team</a></span><span class="editorial-meta-item"><strong>${u.reviewer}:</strong> <a href="${team}">Axomexam Editorial Team</a></span><span class="editorial-meta-item"><strong>${u.updated}:</strong> ${esc(dateLabel(updated, lang))}</span><span class="editorial-meta-item"><a href="${policy}">${u.howWeReview}</a></span></div>`;
}

const BOOK_ICON = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M4 19.5A2.5 2.5 0 0 1 6.5 17H20"/><path d="M6.5 2H20v20H6.5A2.5 2.5 0 0 1 4 19.5v-15A2.5 2.5 0 0 1 6.5 2z"/></svg>';

/* Small label above the title. It says where the reader is: the section on the
   hub, the section name on a subject page. */
function eyebrow(text) {
  return `<span class="sn-eyebrow">${BOOK_ICON}${esc(text)}</span>`;
}

function groupName(lang, slug) {
  const g = GROUPS.find((x) => x.slug === slug);
  return g ? g[lang].name : "";
}

function creditBlock(lang, updated) {
  return `<section class="section sn-credit" data-axo-editorial-credit="1">
      <div class="info-panel">
        <p>${esc(UI[lang].credit)}</p>
        ${editorialMeta(lang, updated)}
      </div>
    </section>`;
}

function langBar(lang, slug) {
  const u = UI[lang];
  const en = langPath("en", slug);
  const as = langPath("as", slug);
  return `<div class="sn-toolbar">
      <div class="lang-switch sn-lang-switch" role="group" aria-label="${u.readIn}">
        ${
          lang === "en"
            ? `<span class="lang-btn active" lang="en" aria-current="true">English</span><a class="lang-btn" href="${as}" hreflang="as" lang="as">অসমীয়া</a>`
            : `<a class="lang-btn" href="${en}" hreflang="en" lang="en">English</a><span class="lang-btn active" lang="as" aria-current="true">অসমীয়া</span>`
        }
      </div>
    </div>`;
}

/* Filters sit above the flat card grid: pick a section to narrow the list.
   Without JavaScript every card stays visible, so nothing is hidden from a
   crawler or from a reader with scripts off. */
function filterBar(lang) {
  const u = UI[lang];
  const chip = (g) => {
    const label = esc(g[lang].name);
    const has = CATEGORIES.some((c) => c.group === g.slug);
    if (!has) return `<span class="sn-filter is-empty" title="${u.soon}">${label}</span>`;
    return `<button type="button" class="sn-filter" data-sn-filter="${g.slug}" aria-pressed="false">${label}</button>`;
  };
  const chips = [
    `<button type="button" class="sn-filter is-active" data-sn-filter="all" aria-pressed="true">${u.filterAll}</button>`,
    ...GROUPS.map(chip),
  ];
  return `<div class="sn-filters" role="group" aria-label="${u.filterLabel}">${chips.join("")}</div>`;
}

const FILTER_SCRIPT = `<script>(function(){var bar=document.querySelector(".sn-filters");if(!bar)return;var btns=bar.querySelectorAll(".sn-filter"),cards=document.querySelectorAll(".sn-subject");bar.addEventListener("click",function(e){var b=e.target.closest(".sn-filter");if(!b)return;var f=b.getAttribute("data-sn-filter");btns.forEach(function(x){var on=x===b;x.classList.toggle("is-active",on);x.setAttribute("aria-pressed",on?"true":"false");});cards.forEach(function(c){c.hidden=f!=="all"&&c.getAttribute("data-sn-group")!==f;});});})();</script>`;

/* The subject list is flat by design: one card per name, no sub-category
   level. A card opens its content directly. */
function subjectCards(lang, activeSlug) {
  const u = UI[lang];
  const card = (cat, isLink, on) => {
    const name = esc(cat[lang].name);
    const count = byCategory.get(cat.slug);
    const meta = count ? "" : u.soonShort;
    const cls = `sn-subject${on ? " is-active" : ""}${isLink ? " has-notes" : " is-soon"}`;
    const inner =
      (cat.new ? `<span class="sn-subject-new">${esc(u.newBadge)}</span>` : "") +
      `<span class="sn-subject-ico">${icon(cat.icon)}</span>` +
      `<span class="sn-subject-text"><span class="sn-subject-name">${name}</span>` +
      (meta ? `<span class="sn-subject-meta">${esc(meta)}</span>` : "") +
      `</span>`;
    if (!isLink) {
      return `<span class="${cls}" data-sn-group="${cat.group || "others"}" title="${name}" style="--c:${cat.color}">${inner}</span>`;
    }
    return `<a class="${cls}" data-sn-group="${cat.group || "others"}" href="${langPath(lang, cat.slug)}"${on ? ' aria-current="page"' : ""} style="--c:${cat.color}">${inner}</a>`;
  };

  const items = CATEGORIES.map((cat) => card(cat, byCategory.has(cat.slug), cat.slug === activeSlug));
  return `<nav class="sn-subjects" aria-label="${u.hub}">${items.join("")}</nav>`;
}

/* Each subject linked only to the next one, so the note pages formed a single
   ring. Four siblings from the same section give crawlers and readers a real
   cluster, and the section name is the anchor text. */
function relatedBlock(lang, cat) {
  const u = UI[lang];
  const pool = CATEGORIES.filter((c) => c.slug !== cat.slug && byCategory.has(c.slug));
  const pick = [
    ...pool.filter((c) => c.group === cat.group),
    ...pool.filter((c) => c.group !== cat.group),
  ].slice(0, 4);
  if (!pick.length) return "";
  const items = pick
    .map(
      (c) =>
        `<a class="sn-subject has-notes" href="${langPath(lang, c.slug)}" style="--c:${c.color}">` +
        `<span class="sn-subject-ico">${icon(c.icon)}</span>` +
        `<span class="sn-subject-text"><span class="sn-subject-name">${esc(c[lang].name)}</span></span></a>`
    )
    .join("");
  return `<section class="sn-related"><h2 class="sn-sub">${esc(u.related)}</h2><nav class="sn-subjects" aria-label="${esc(u.related)}">${items}</nav></section>`;
}

function faqBlock(lang, faq) {
  return faq
    .map(
      ([q, a]) =>
        `<details data-axo-faq="1" class="sn-faq"><summary>${esc(q)}</summary><p>${esc(a)}</p></details>`
    )
    .join("");
}

function tableHTML(t) {
  if (!t || !t.rows || !t.rows.length) return "";
  const nowrap = t.nowrap || [];
  const cell = (i) => (nowrap.includes(i) ? " sn-nw" : "");
  return `<div class="sn-table-wrap"><table class="sn-table${t.serial ? " sn-table-serial" : ""}${t.kv ? " sn-table-kv" : ""}">${t.caption ? `<caption>${esc(t.caption)}</caption>` : ""}<thead><tr>${t.head
    .map((h, i) => `<th scope="col"${cell(i) ? ` class="${cell(i).trim()}"` : ""}>${esc(h)}</th>`)
    .join("")}</tr></thead><tbody>${t.rows
    .map(
      (row) =>
        `<tr>${row
          .map((c, i) => `<td data-label="${esc(t.head[i] || "")}"${cell(i) ? ` class="${cell(i).trim()}"` : ""}>${esc(c)}</td>`)
          .join("")}</tr>`
    )
    .join("")}</tbody></table></div>`;
}

function noteHTML(note, lang, cat) {
  const u = UI[lang];
  const n = note[lang];
  const facts = (n.facts || [])
    .map(([k, v]) => `<div class="sn-fact"><dt>${esc(k)}</dt><dd>${esc(v)}</dd></div>`)
    .join("");

  const sections = (n.sections || [])
    .map(
      (s) =>
        `<h3 class="sn-sub">${esc(s.h)}</h3>${tableHTML(s.table)}${
          s.points
            ? `<ul class="sn-list">${s.points.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>`
            : ""
        }`
    )
    .join("");

  const chart = n.chart
    ? `<figure class="sn-chart">
        <figcaption>${esc(n.chart.title)}</figcaption>
        ${n.chart.bars
          .map((b) => {
            const pct = Math.max(3, Math.round((b.value / n.chart.max) * 100));
            return `<div class="sn-chart-row"><span class="sn-chart-label">${esc(b.label)}</span><span class="sn-chart-track"><span class="sn-chart-bar" style="width:${pct}%"></span></span><span class="sn-chart-val">${esc(b.text)}</span></div>`;
          })
          .join("")}
      </figure>`
    : "";

  const table = tableHTML(n.table);

  const tip = n.tip ? `<p class="sn-tip"><strong>${u.tip}:</strong> ${esc(n.tip)}</p>` : "";

  const sources = (note.sources || [])
    .map((s) => `<a href="${esc(s.url)}" rel="noopener" target="_blank">${esc(s.title)}</a>`)
    .join(", ");

  return `<article class="sn-note" id="note-${note.slug}" style="--c:${cat.color}">
      <h2>${esc(n.title)}</h2>
      <p class="sn-intro">${esc(n.intro)}</p>
      ${facts ? `<dl class="sn-facts">${facts}</dl>` : ""}
      ${chart}
      ${note.tableFirst ? `${table}${sections}` : `${sections}${table}`}
      ${tip}
      ${sources ? `<p class="sn-src">${u.sources}: ${sources}</p>` : ""}
      <p class="sn-src">${u.updated}: ${esc(dateLabel(note.updated, lang))}</p>
    </article>`;
}

/* ------------------------------------------------------------------ */
/* JSON-LD                                                             */
/* ------------------------------------------------------------------ */

function jsonldFor({ lang, title, desc, urlEn, urlAs, crumbs, faq, items, article }) {
  const url = lang === "as" ? urlAs : urlEn;
  const graph = [
    {
      "@type": "WebPage",
      "@id": `${url}#webpage`,
      url,
      name: title,
      description: desc,
      inLanguage: ["en", "as"],
      isPartOf: { "@id": `${BASE}/#website` },
      publisher: { "@id": `${BASE}/#organization` },
      breadcrumb: { "@id": `${url}#breadcrumb` },
    },
    {
      "@type": "BreadcrumbList",
      "@id": `${url}#breadcrumb`,
      itemListElement: crumbs.map((c, i) => ({
        "@type": "ListItem",
        position: i + 1,
        name: c.name,
        item: c.url,
      })),
    },
    {
      "@type": "FAQPage",
      "@id": `${url}#faq`,
      url,
      mainEntity: faq.map(([q, a]) => ({
        "@type": "Question",
        name: q,
        acceptedAnswer: { "@type": "Answer", text: a },
      })),
    },
  ];
  if (article) {
    graph.push({
      "@type": ["Article", "LearningResource"],
      "@id": `${url}#article`,
      headline: article.headline,
      name: article.headline,
      description: desc,
      url,
      mainEntityOfPage: { "@id": `${url}#webpage` },
      inLanguage: lang === "as" ? "as-IN" : "en-IN",
      dateModified: article.updated,
      datePublished: article.updated,
      learningResourceType: "Exam preparation notes",
      educationalUse: "self study",
      audience: {
        "@type": "EducationalAudience",
        educationalRole: "student",
      },
      about: article.about.map((a) => ({ "@type": "Thing", name: a })),
      isPartOf: { "@id": `${url}#webpage` },
      author: { "@id": `${BASE}/#organization` },
      publisher: { "@id": `${BASE}/#organization` },
      isAccessibleForFree: true,
    });
  }
  if (items && items.length) {
    graph.push({
      "@type": "ItemList",
      "@id": `${url}#notes`,
      itemListElement: items.map((it, i) => ({
        "@type": "ListItem",
        position: i + 1,
        name: it.name,
        url: it.url,
      })),
    });
  }
  return { "@context": "https://schema.org", "@graph": graph };
}

/* ------------------------------------------------------------------ */
/* pages                                                               */
/* ------------------------------------------------------------------ */

const out = new Map(); // rel path -> html

/* The SPA router intercepts internal links. Short Notes pages are
   pre-rendered, so their links must do a real page load. */
const markFullLoad = (html) =>
  html.replace(/href="(\/(?:as\/)?short-notes\/[^"]*)"/g, 'data-axo-full-load href="$1"');

function page({ lang, slug, title, desc, h1, body, jsonld }) {
  const urlEn = abs(langPath("en", slug));
  const urlAs = abs(langPath("as", slug));
  const head = headFor({ lang, title, desc, urlEn, urlAs, jsonld });
  const bodyOpen = bodyOpenFor(lang, langPath("en", slug), langPath("as", slug));
  return `<!DOCTYPE html>
<html lang="${lang}">
${head}
${bodyOpen}<main id="app" class="container main" data-sn-page="1">
${markFullLoad(body)}
    </main>
${CHROME[lang].footer}`;
}

/* hub */
function hubPage(lang) {
  const u = UI[lang];
  const latest = NOTES.map((n) => n.updated).sort().pop() || "2026-12-11";
  const body = `<div class="sn-page">
    <div class="page-head sn-head">
      <nav class="breadcrumb"><a href="${lang === "as" ? "/as/" : "/"}">${u.home}</a><span class="bc-sep">/</span><span>${u.hub}</span></nav>
      ${eyebrow(u.hub)}
      <h1>${esc(u.hubTitle)}</h1>
      <p class="page-desc">${esc(u.hubDesc)}</p>
    </div>
    ${filterBar(lang)}
    ${subjectCards(lang, null)}
    ${FILTER_SCRIPT}
    <section class="section sn-about">
      <div class="info-panel">
        <h2>${u.hubTitle}</h2>
        <p>${esc(u.hubIntro)}</p>
        <h3>${u.hubHow}</h3>
        <ul class="sn-list">${u.hubHowPoints.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
        <h3>${u.faqTitle}</h3>
        <div class="sn-faq-wrap">${faqBlock(lang, u.faq)}</div>
      </div>
    </section>
    ${creditBlock(lang, latest)}
  </div>`;

  return page({
    lang,
    slug: null,
    title: u.hubTitle,
    desc: clamp(u.hubDesc, 158),
    body,
    jsonld: jsonldFor({
      lang,
      title: u.hubTitle,
      desc: clamp(u.hubDesc, 158),
      urlEn: abs(langPath("en", null)),
      urlAs: abs(langPath("as", null)),
      crumbs: [
        { name: lang === "as" ? "মুখ্য পৃষ্ঠা" : "Home", url: abs(lang === "as" ? "/as/" : "/") },
        { name: u.hub, url: abs(langPath(lang, null)) },
      ],
      faq: u.faq,
    }),
  });
}

/* category */
function categoryPage(lang, cat) {
  const u = UI[lang];
  const list = byCategory.get(cat.slug);
  const name = cat[lang].name;
  const first = list[0];
  const blurb = (first && first[lang].intro) || cat[lang].blurb || u.catIntro(name);
  const title =
    lang === "as" ? `${name} — চমু টোকা আৰু মূল তথ্য` : `${name} Short Notes for Assam Exams`;
  const tail =
    lang === "as"
      ? "ইংৰাজী আৰু অসমীয়া দুয়ো ভাষাত বিনামূলীয়া চমু টোকা।"
      : "Free bilingual revision notes in English and Assamese.";
  let desc = clamp(blurb, 158);
  if (desc.length + tail.length + 1 <= 158) desc = `${desc} ${tail}`;
  const latest = list.map((n) => n.updated).sort().pop() || "2026-12-11";

  const idx = catsWithNotes.findIndex((c) => c.slug === cat.slug);
  const next = catsWithNotes[(idx + 1) % catsWithNotes.length];
  const nextBlock =
    next && next.slug !== cat.slug
      ? `<a class="sn-next" href="${langPath(lang, next.slug)}" style="--c:${next.color}"><span><small>${u.next}</small><b>${esc(next[lang].name)}</b></span>${icon(next.icon)}</a>`
      : "";

  /* The about panel and the FAQ used to be the same text on all 55 subjects
     with only the name changed. Both now carry something the subject owns:
     its own section headings and its own count of entries. */
  const coverage = [...new Set(list.flatMap((n) => n[lang].sections.map((s) => s.h)))];
  const srcNames = [...new Set(list.flatMap((n) => (n.sources || []).map((x) => x.title)))].slice(0, 4).join(", ");
  const srcCount = list.reduce((a, n) => a + (n.sources || []).length, 0);
  const rowCount = list.reduce(
    (a, n) => a + n[lang].sections.reduce((b, s) => b + ((s.table && s.table.rows.length) || 0), 0),
    0
  );
  const pointCount = list.reduce(
    (a, n) => a + n[lang].sections.reduce((b, s) => b + ((s.points && s.points.length) || 0), 0),
    0
  );

  /* Generic revision advice was the same three bullets on every subject.
     These point at the note's own sections instead. */
  const secInfo = list.flatMap((n) =>
    n[lang].sections.map((s) => ({
      h: s.h,
      n: (s.table && s.table.rows.length) || (s.points && s.points.length) || 0,
      trap: /Trap|সতৰ্কতা/.test(s.h),
    }))
  );
  const plain = secInfo.filter((x) => !x.trap);
  /* A two-row opener is a poor "read this first", so take the first section
     that actually carries a block of facts. */
  const firstBig = plain.find((x) => x.n >= 4) || plain[0];
  const biggest = [...plain].sort((a, b) => b.n - a.n).find((x) => x !== firstBig) || plain[1];
  const trapSec = secInfo.find((x) => x.trap);
  const howTo = [
    plain[0]
      ? lang === "as"
        ? `প্ৰথমে “${firstBig.h}” পঢ়ক — ${num(lang, firstBig.n)} টা তথ্য, আৰু পৰীক্ষাত সোধাৰ সম্ভাৱনা আটাইতকৈ বেছি।`
        : `Read “${firstBig.h}” first: ${num(lang, firstBig.n)} entries, and the ones a paper is most likely to test.`
      : null,
    biggest && biggest !== plain[0]
      ? lang === "as"
        ? `তাৰ পিছত “${biggest.h}” — পৰৱৰ্তী ডাঙৰ অংশ, ${num(lang, biggest.n)} টা তথ্য।`
        : `Then “${biggest.h}”, the next big block at ${num(lang, biggest.n)} entries.`
      : null,
    trapSec
      ? lang === "as"
        ? `শেষত “${trapSec.h}” — ${num(lang, trapSec.n)} টা সতৰ্কতা, যিয়ে আধা নম্বৰ আৰু সম্পূৰ্ণ নম্বৰৰ পাৰ্থক্য ৰাখে।`
        : `Close with “${trapSec.h}”: ${num(lang, trapSec.n)} points that separate a half mark from a full one.`
      : null,
  ].filter(Boolean);

  const faq = [
    [
      lang === "as" ? `${name} টোকাত কি কি সোমাইছে?` : `What does the ${name} note cover?`,
      lang === "as"
        ? `${name} টোকাত ${coverage.slice(0, 6).join("; ")} আদি সোমাইছে।`
        : `It covers ${coverage.slice(0, 6).join("; ")} and the exam traps that follow from them.`,
    ],
    [
      lang === "as" ? `${name} টোকাত কিমানটা তথ্য আছে?` : `How many facts are in the ${name} note?`,
      lang === "as"
        ? `${num(lang, rowCount)} টা শাৰী আৰু ${num(lang, pointCount)} টা বিন্দু — মুঠ ${num(lang, rowCount + pointCount)} টা তথ্য।`
        : `${num(lang, rowCount)} table rows and ${num(lang, pointCount)} bullet points, ${num(lang, rowCount + pointCount)} entries in all.`,
    ],
    [
      lang === "as" ? "এই টোকাবোৰ ক’ৰ পৰা সংকলিত?" : `Where do the ${name} notes come from?`,
      lang === "as"
        ? `প্ৰতিটো টোকা প্ৰামাণ্য উৎসৰ পৰা সংকলিত। এই বিষয়ত ${num(lang, srcCount)} টা উৎস ব্যৱহাৰ কৰা হৈছে — ${srcNames} — আৰু টোকাৰ শেষত লিংক দিয়া থাকে।`
        : `Each note is compiled from a cited reference. This subject draws on ${num(lang, srcCount)} sources — ${srcNames} — linked at the end of each note.`,
    ],
  ];

  const body = `<div class="sn-page">
    <div class="page-head sn-head">
      <nav class="breadcrumb"><a href="${lang === "as" ? "/as/" : "/"}">${u.home}</a><span class="bc-sep">/</span><a href="${langPath(lang, null)}">${u.hub}</a><span class="bc-sep">/</span><span>${esc(name)}</span></nav>
      ${eyebrow(groupName(lang, cat.group) || u.hub)}
      <h1>${esc(name)} — ${lang === "as" ? "চমু টোকা" : "Short Notes"}</h1>
      <p class="page-desc">${esc(desc)}</p>
    </div>
    ${langBar(lang, cat.slug)}
    <section class="sn-notes" aria-label="${esc(name)}">
      ${list.map((n) => noteHTML(n, lang, cat)).join("\n")}
    </section>
    ${relatedBlock(lang, cat)}
    ${nextBlock}
    <section class="section sn-about">
      <div class="info-panel">
        <h2>${esc(name)}</h2>
        <h3>${lang === "as" ? "এই পৃষ্ঠাই কি সামৰে" : "What this page covers"}</h3>
        <ul>${coverage.slice(0, 8).map((h) => `<li>${esc(h)}</li>`).join("")}</ul>
        <h3>${u.catHow}</h3>
        <ul>${howTo.map((p) => `<li>${esc(p)}</li>`).join("")}</ul>
        <h3>${u.faqTitle}</h3>
        <div class="sn-faq-wrap">${faqBlock(lang, faq)}</div>
      </div>
    </section>
    ${creditBlock(lang, latest)}
  </div>`;

  return page({
    lang,
    slug: cat.slug,
    title,
    desc,
    body,
    jsonld: jsonldFor({
      lang,
      title,
      desc,
      urlEn: abs(langPath("en", cat.slug)),
      urlAs: abs(langPath("as", cat.slug)),
      crumbs: [
        { name: lang === "as" ? "মুখ্য পৃষ্ঠা" : "Home", url: abs(lang === "as" ? "/as/" : "/") },
        { name: u.hub, url: abs(langPath(lang, null)) },
        { name, url: abs(langPath(lang, cat.slug)) },
      ],
      faq,
      items: list.map((n) => ({ name: n[lang].title, url: `${abs(langPath(lang, cat.slug))}#note-${n.slug}` })),
      article: {
        headline: title,
        updated: latest,
        about: [name, ...list.flatMap((n) => n[lang].sections.slice(0, 3).map((s) => s.h))].slice(0, 8),
      },
    }),
  });
}

/* ------------------------------------------------------------------ */
/* build                                                               */
/* ------------------------------------------------------------------ */

out.set("short-notes/index.html", hubPage("en"));
out.set("as/short-notes/index.html", hubPage("as"));
for (const cat of catsWithNotes) {
  out.set(`short-notes/${cat.slug}/index.html`, categoryPage("en", cat));
  out.set(`as/short-notes/${cat.slug}/index.html`, categoryPage("as", cat));
}

let changed = 0;
const changedFiles = [];
for (const [rel, html] of out) {
  const file = path.join(ROOT, rel);
  const prev = fs.existsSync(file) ? fs.readFileSync(file, "utf8") : null;
  if (prev === html) continue;
  changed++;
  changedFiles.push(rel);
  if (!CHECK) {
    fs.mkdirSync(path.dirname(file), { recursive: true });
    fs.writeFileSync(file, html);
  }
}

/* drop pages for subjects that no longer exist or no longer have notes */
if (!CHECK) {
  const keep = new Set(catsWithNotes.map((c) => c.slug));
  for (const base of ["short-notes", "as/short-notes"]) {
    const dir = path.join(ROOT, base);
    if (!fs.existsSync(dir)) continue;
    for (const name of fs.readdirSync(dir)) {
      const p = path.join(dir, name);
      if (!fs.statSync(p).isDirectory() || keep.has(name)) continue;
      if (!fs.existsSync(path.join(p, "index.html"))) continue;
      fs.rmSync(p, { recursive: true, force: true });
      changedFiles.push(`${base}/${name}/ (removed)`);
    }
  }
}

/* sitemap: replace every short-notes <url> block, then append the fresh set */
const sitemapPath = path.join(ROOT, "sitemap.xml");
let sitemap = fs.readFileSync(sitemapPath, "utf8");
const before = sitemap;
sitemap = sitemap.replace(/\s*<url>(?:(?!<\/url>)[\s\S])*?short-notes[\s\S]*?<\/url>/g, "");

const sitemapEntries = [];
const today = new Date().toISOString().slice(0, 10);
for (const [rel] of out) {
  if (rel.startsWith("as/")) continue;
  const slug = rel === "short-notes/index.html" ? null : rel.replace(/^short-notes\//, "").replace(/\/index\.html$/, "");
  const urlEn = abs(langPath("en", slug));
  const urlAs = abs(langPath("as", slug));
  sitemapEntries.push(
    `  <url>\n    <loc>${urlEn}</loc>\n    <lastmod>${today}</lastmod>\n    <xhtml:link rel="alternate" hreflang="en" href="${urlEn}"/>\n    <xhtml:link rel="alternate" hreflang="as" href="${urlAs}"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="${urlEn}"/>\n  </url>`
  );
  sitemapEntries.push(
    `  <url>\n    <loc>${urlAs}</loc>\n    <lastmod>${today}</lastmod>\n    <xhtml:link rel="alternate" hreflang="en" href="${urlEn}"/>\n    <xhtml:link rel="alternate" hreflang="as" href="${urlAs}"/>\n    <xhtml:link rel="alternate" hreflang="x-default" href="${urlEn}"/>\n  </url>`
  );
}
sitemap = sitemap.replace(/\s*<\/urlset>\s*$/, "\n" + sitemapEntries.join("\n") + "\n</urlset>\n");
if (sitemap !== before) {
  changed++;
  changedFiles.push("sitemap.xml");
  if (!CHECK) fs.writeFileSync(sitemapPath, sitemap);
}

console.log(
  `${CHECK ? "Drift" : "Built"}: ${out.size} page(s), ${catsWithNotes.length} subject(s), ${NOTES.length} note(s) — ${changed} file(s) ${CHECK ? "out of date" : "written"}`
);
if (CHECK && changed) {
  console.log(changedFiles.slice(0, 12).join("\n"));
  process.exit(1);
}
