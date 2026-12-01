# Assam Police Combo — Static GK & Current Affairs verification

**Bank:** `data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs`
**Window:** 1 April 2026 to 29 November 2026 (maximum eight months old on 29 November 2026)
**Generator:** `tools/gen-static-current-affairs.py`
**Verifier:** `tools/verify-static-current-affairs.py`

## Counts

| Topic | Items | Key spread |
|---|---:|---|
| National & International Current Affairs | 150 | 37 / 38 / 38 / 37 |
| Awards & Honours | 150 | 37 / 38 / 38 / 37 |
| Books & Authors | 150 | 37 / 38 / 38 / 37 |
| Important Days | 150 | 37 / 38 / 38 / 37 |
| Sports | 150 | 37 / 38 / 38 / 37 |
| **Total** | **750** | balanced |

## Source rule

Every one of the 750 items carries its own `source` URL. There are 42 unique
sources. They are, in order of use:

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

## Verification performed

1. **Date-window check** — no item mentions January, February, March or
   December 2026. All dated events fall between April and November 2026.
2. **Official/Wikipedia cross-check** — the 2026 India and world timelines were
   downloaded and read directly. Key records were checked against the relevant
   event or award page.
3. **Trade-agreement corrections** — three early dates were found to be wrong
   during cross-checking and were fixed:
   - India–New Zealand FTA: **27 April 2026** (not 28 April).
   - India–UK CETA: **entered into force on 15 July 2026** (signed in 2025).
   - India–Israel BIA: **entered into force on 4 July 2026** (signed in 2025).
4. **Duplicate/ambiguity check** — no duplicate English stems, no duplicate
   options, and multi-winner awards were split into distinct records (for
   example each 2026 Fields Medal is identified by its citation).
5. **Answer-key check** — every bank uses a balanced 37/38/38/37 spread.
6. **Render check** — the static `axo-static-qa` block was rebuilt on all ten
   EN/AS pages; `render-combo-qa.py --check` reports `drift: 0`.
7. **Sitemap check** — `sync-sitemap-alts.js --check` reports 3,022 URLs,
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

`verify-static-current-affairs.py`: **OK — 750 items, structure, bilingual
fields, sources, uniqueness and key spread.**

`audit-combo-banks.py`: **OK — 750 items in 5 banks.**
