# National parks: Assam has 8, not 7 — fixed 22 Dec 2026

The owner reported the page https://axomexam.in/short-notes/national-parks/ as wrong.

## The fact

Assam's eighth national park is **Sikhna Jwhwlao National Park**, decided by the state
cabinet on 16 February 2025. Assamese Wikipedia, article শিখনা জৌলাও ৰাষ্ট্ৰীয় উদ্যান:
"শিখনা জৌলাও ৰাষ্ট্ৰীয় উদ্যান ... চিৰাং জিলা আৰু কোকৰাঝাৰ জিলাত অৱস্থিত ... ৩১৬.২৯ বৰ্গ
কিলোমিটাৰত বিস্তৃত ... বড়োলেণ্ডৰ তৃতীয়খন আৰু অসম ৰাজ্যৰ অষ্টমখন ৰাষ্ট্ৰীয় উদ্যান।"
English Wikipedia, List of national parks of India, lists the Assam section as "Assam(8)"
with the row "Sikhna Jwhwlao National Park | Near Kokrajhar | 2025".

## What was fixed

1. **The short note** `data/short-notes/notes/national-parks-of-assam.json`: intro 7 → 8 in
   both languages, the Sikhna Jwhwlao row added at its place in the area order (316.29 sq km,
   Chirang and Kokrajhar, 2025), serial numbers renumbered 1-8, source added. The page rebuilt
   through `tools/build-short-notes.js`; English and Assamese both show 8 rows.
2. **Manas area was wrong**: the note said ~850 sq. km. English Wikipedia, Manas National
   Park: "The park is 950 square kilometres (370 sq mi) in the area". Corrected to ~950 in
   both languages.
3. **Thirteen quiz items answered "seven"**, which is now a wrong answer:
   adre-grade-4 assam-national-parks q1, q99, q109; dhs-dme-technical geography q57;
   dhs-dme-technical assam-geography q30; assam-police-combo national-parks-sanctuaries
   q0, q1, q195; assam-police assam-geography q66; assam-police-si indian-world-geography q2;
   exam-mock-sets assam-police-si set-7 q54; mock-test gk geography set-5 q11;
   content/gk national-parks and national-parks-wls-assam.
   Keys moved to the Eight / 8 option where one existed, otherwise the keyed option text was
   corrected to 8. The list-style answers now include Sikhna Jwhwlao. The question that said
   "as of 2024" now says "as of 2025", because seven was right in 2024.
4. **Nine prose files** carried the same claim (deep articles, notes, trending topic, content
   banks, the geography book): seven → eight.

## Still to do

The exam and topic HTML pages are generated from the data above, and their builders are not
idempotent: a full run rewrote 321 pages with unrelated churn. The stale pages still say
seven until those builders are run one category at a time and the churn reviewed. Tracked in
audit/OPEN-ITEMS.md.
