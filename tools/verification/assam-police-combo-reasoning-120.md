# Assam Police Combo — nine new reasoning topics at 120 items

Date: 30 November 2026

## Scope

All nine reasoning topics added in the previous session now hold 120 bilingual
items each:

| Topic | Before | Now |
|---|---:|---:|
| clock-calendar | 92 | 120 |
| mathematical-operations | 62 | 120 |
| word-formation-dictionary | 60 | 120 |
| counting-figures | 45 | 120 |
| cubes-dice | 100 | 120 |
| figure-analogy | 49 | 120 |
| figure-classification | 45 | 120 |
| figure-series | 71 | 120 |
| pattern-completion | 45 | 120 |

## Sources and deduplication

The existing Combo item is kept first. Additional items come from the harder
published banks in this order: DHS/DME technical, RRB NTPC, ADRE Grade III,
ADRE Grade IV, Assam Police AB & UB. An item is rejected when its normalised
English stem already exists; non-verbal items also compare the complete SVG
figure, so two different figures with the same instruction are both kept.

## Picture-option text

Every picture option stores `en` and `as` descriptions beside the SVG. The
static and runtime answer lines print the description, for example:

- `B) square + dot with the dot at top-right`
- `A) 7-sided polygon`
- `D) 2 triangles`
- `A) Number 3`
- `A) Letter C`

This satisfies the owner rule that a shape answer must never be only an option
letter.

## Independent checks

- 9/9 banks: exactly 120 items, four options, valid key, bilingual stem and
  explanation.
- 0 duplicate stem+figure keys.
- 0 missing bilingual option descriptions.
- mathematical-operations: 120/120 recomputed from the stem, including symbol
  substitution, missing-number equations, custom `a # b` rules and pattern
  operations.
- clock-calendar: 61 clock angles, 12 calendar dates, 2 day shifts and both
  calendar-repeat questions recomputed.
- word-formation-dictionary: 85 dictionary-order questions re-sorted; 20
  “which word can be formed” questions checked against source-letter counts.
- Two wrong dictionary-order keys were found and fixed:
  - `word-formation-dictionary-031`: Bread, Break, Breast, Breeze = 1, 2, 4, 3.
  - `word-formation-dictionary-075`: Card comes before Care, Cart, Cat.

## Render and counts

- `python3 tools/render-combo-nonverbal.py --check` → 0 pages would change.
- `python3 tools/render-combo-verbal-reasoning.py --check` → 0 pages would change.
- `node tools/sync-home-hero-count.js --check` → up to date.
- Counts: examsTotal 70,733; hero 99,470 questions / 977 topics / 21 PDFs.

## Wikipedia-first note

Clock, calendar, arithmetic and dictionary-order answers are rule-based and
were recomputed independently from the stem. The word-formation and reasoning
facts do not have a single Wikipedia article that settles each item, so the
batch follows the standing rule: use the independent recomputation and the
published source bank, and record that no per-item Wikipedia citation exists
for these rule-based questions.
