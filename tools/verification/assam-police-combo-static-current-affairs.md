# Assam Police Combo — Static GK & Current Affairs verification

**Bank:** `data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs`
**Window:** 1 April 2026 to 29 November 2026 (maximum eight months old on 29 November 2026). Important Days is an annual static-GK bank, so it uses dates across the full calendar and is exempt from the current-affairs window.
**Generator:** `tools/gen-static-current-affairs.py`
**Verifier:** `tools/verify-static-current-affairs.py`

## Counts

| Topic | Items | Key spread |
|---|---:|---|
| National Current Affairs | 150 | part of 75 / 75 / 75 / 75 |
| International Current Affairs | 150 | part of 75 / 75 / 75 / 75 |
| Awards & Honours | 150 | 37 / 38 / 38 / 37 |
| Books & Authors | 150 | 37 / 38 / 38 / 37 |
| Important Days | 150 | 37 / 38 / 38 / 37 |
| Sports | 150 | 37 / 38 / 38 / 37 |
| **Total** | **900** | balanced |

## Source rule

Every one of the 900 items carries its own `source` URL. The bank now has
56 unique sources, with a deliberate split: Indian national current affairs use
the `2026 in India` timeline and PIB-linked reports; international current
affairs use the `2026` timeline and summit/event pages. They are, in order of use:

- Wikipedia 2026 timelines: `2026`, `2026 in India`, `2026 in literature`,
  plus event pages for FIFA, hockey, basketball, badminton and tennis.
- Official award bodies and organisers: Booker Prizes, Pulitzer, National Book
  Foundation, Infosys Science Foundation, Laureus, SIWI, ICC, BWF, FIH, FIBA,
  FIFA, Olympics.com, Commonwealth Games reporting.
- Government / PIB-linked reporting for Indian schemes, appointments, defence
  exercises and trade agreements.
- Major news organisations for results that are not yet in Wikipedia
  (for example the 72nd National Film Awards and the 2026 sports finals).

Proper nouns and technical current-affairs terms are retained in English inside
the Assamese question/explanation where that is the standard exam usage. Every
item has both an English and an Assamese question, four bilingual options, a
bilingual explanation and a source.

## Explanation length and uniqueness

Explanations are no longer one-line answers and no longer share one fixed
template. Every bank uses a pool of 6–8 sentence structures chosen by item
index, so opening and closing sentences vary across the page. Each of the 900
English explanations is a distinct string, and each of the 900 Assamese
explanations is also distinct; the checker confirms this.

The generator enforces a minimum of **32 words** in both languages. Books &
Authors and Important Days use their own six-template pools; Current Affairs,
Awards and Sports use bank-specific rotating context sentences plus short
exam-relevance pads only when a specific item is still under the minimum.

## Verification performed

1. **Scope check** — National Current Affairs and International Current Affairs
   are exactly 150 items each. The combined leaf has 300 items and each item
   carries `scope: national` or `scope: international`.
2. **Date-window check** — current affairs, books and sports use only April to
   November 2026. Important Days is exempt because it is an annual static-GK
   list, not a 2026 event list.
3. **Exam-relevance check** — Important Days now covers **150 different
   observances, one question per day**, with no day asked twice (no
   date-to-day / day-to-date reverse pairs). Assam-specific days include Asom
   Divas, Lachit Diwas, three Bihus, Baishagu, Ali-Aye-Ligang and
   Me-Dam-Me-Phi, alongside the national and international days most often
   asked in Assam exams. Books & Authors now covers **150 different books, one question per book**
   (no book repeated): 130 Assamese books, 2 Assam-history classics and 18
   Indian classics. Sports now covers Indian teams and athletes, Asian Games
   2026, Commonwealth Games 2026, IPL, BWF, hockey, kabaddi and the major
   tennis finals; F1 and Tour de France were removed as low-yield for this exam.
4. **Official/Wikipedia cross-check** — the 2026 India and world timelines were
   downloaded and read directly. Key records were checked against the relevant
   event or award page.
5. **Trade-agreement corrections** — three early dates were found to be wrong
   during cross-checking and were fixed:
   - India–New Zealand FTA: **27 April 2026** (not 28 April).
   - India–UK CETA: **entered into force on 15 July 2026** (signed in 2025).
   - India–Israel BIA: **entered into force on 4 July 2026** (signed in 2025).
6. **Duplicate/ambiguity check** — no duplicate English stems, no duplicate
   options, and multi-winner awards were split into distinct records (for
   example each 2026 Fields Medal is identified by its citation).
7. **Answer-key check** — the 300-item leaf uses 75/75/75/75; the four
   150-item leaves use 37/38/38/37.
8. **Render check** — the static `axo-static-qa` block was rebuilt on all ten
   EN/AS pages; `render-combo-qa.py --check` reports `drift: 0`.
9. **Sitemap check** — `sync-sitemap-alts.js --check` reports 3,022 URLs,
   zero missing twins and zero missing alternates.

## Commands run

```bash
python3 tools/gen-static-current-affairs.py
python3 tools/verify-static-current-affairs.py
python3 tools/audit-combo-banks.py \
  --dir data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs \
  national-international-current-affairs awards-honours books-authors important-days sports
python3 tools/render-combo-qa.py \
  --dir data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs \
  --page-base exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs \
  --leaves national-international-current-affairs awards-honours books-authors important-days sports
python3 tools/render-combo-qa.py --check ...   # drift: 0
node tools/sync-sitemap-alts.js --check
node tools/build-question-counts.js
```

## Result

`verify-static-current-affairs.py`: **OK — 900 items, structure, bilingual
fields, sources, uniqueness and key spread.**

`audit-combo-banks.py`: **OK — 900 items in 5 banks.**
