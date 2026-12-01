#!/usr/bin/env node
/* Insert bilingual study notes into the second hard English batch. */
const fs = require("fs");
const path = require("path");
const notes = require("./adre-grade-3.english-notes.js");

const ROOT = path.resolve(__dirname, "..");
const BANKS = [
  ["active-passive-voice", "grammar", "voice-change", "Voice Change"],
  ["direct-indirect-speech", "grammar", "narration", "Narration"],
  ["error-spotting", "usage-comprehension", "error-detection", "Spotting Errors"],
  ["fill-in-the-blanks", "usage-comprehension", "fill-in-the-blanks", "Fill in the Blanks"],
];

const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const clean = (s) => esc(s).replaceAll("ADRE Grade III", "Assam Police Combo").replaceAll("ADRE গ্ৰেড III", "Assam Police Combo");

function article(lang, data, title) {
  const h2 = lang === "en" ? `${title} for the Assam Police Combo Exam` : `${data.h2.as} — অসম আৰক্ষী কম্বো পৰীক্ষাৰ বাবে`;
  const paras = data.p[lang].map((p) => `<p>${clean(p)}</p>`).join("");
  const items = data.list[lang].map((x) => `<li>${clean(x)}</li>`).join("");
  const faqs = data.faqs.map((f) => `<details data-axo-faq="1"><summary>${clean(f.q[lang])}</summary><p class="qs12">${clean(f.a[lang])}</p></details>`).join("");
  return `<article lang="${lang}" data-axo-lang="${lang}" class="info-panel" style="background:var(--bg,#ffffff); border:1px solid var(--border,#e2e8f0); border-radius:18px; padding:28px 24px; line-height:1.85; color:var(--ink-soft,#475569); max-width:900px; margin:0 auto; text-align:left;">
<h2>${clean(h2)}</h2>${paras}<ul>${items}</ul>${faqs}
      </article>`;
}

function block(section, leaf, data, title) {
  return `<section class="section axo-extra-content qs17" id="study-notes" data-axo-rich-notes="1" data-axo-extra="1" data-axo-path="/exams/assam-police-combo/general-english/${section}/${leaf}/">
    <div class="container">
      ${article("en", data, title)}
      ${article("as", data, title)}
    </div>
</section>`;
}

for (const [leaf, section, key, title] of BANKS) {
  const data = notes[key];
  if (!data) throw new Error(`missing notes ${key}`);
  const sectionHtml = block(section, leaf, data, title);
  for (const langPrefix of ["", "as/"]) {
    const file = path.join(ROOT, langPrefix, "exams", "assam-police-combo", "general-english", section, leaf, "index.html");
    let html = fs.readFileSync(file, "utf8");
    const old = /\n?<section class="section axo-extra-content qs17" id="study-notes"[\s\S]*?<\/section>/;
    if (old.test(html)) html = html.replace(old, "\n" + sectionHtml);
    else html = html.replace(/\n  <\/main>\n/, `\n  </main>\n${sectionHtml}\n`);
    fs.writeFileSync(file, html);
    console.log("notes", path.relative(ROOT, file));
  }
}
