# Deep scan 589 — Indian and world geography (Assam Police SI)

File: `data/exams/assam-police-si/general-knowledge-science-current-affairs/indian-world-geography/question-001.json`
Questions: 8. Schema: top-level list, four option objects, `correct` index.

| Q | Key | Source and quote | Verdict |
|---|---|---|---|
| 0 | Mount Everest | *Mount Everest*: "Earth's highest mountain" | Correct. No change to key. |
| 1 | 1974 | *Kaziranga National Park*: "1974 ... as national park" (infobox: 11 February 1974) | Correct. No change to key. |
| 2 | 7 | *List of protected areas of Assam*: "Assam protected areas includes Seven national parks" | Correct. Stem date-qualified to "as of 2024". |
| 3 | Mercury | *Mercury (planet)*: "Mercury is closest to the Sun" | Correct. No change to key. |
| 4 | Yarlung Tsangpo | *Yarlung Tsangpo*: "flows into India as the Brahmaputra" | Correct. No change to key. |
| 5 | Subansiri | *Subansiri River*: "It is the largest tributary of the Brahmaputra contributing 7.92% of the Brahmaputra's total flow." | Correct. Stem dropped the unsourced "north-bank" qualifier; explanation now uses the source's 7.92% flow. |
| 6 | Haflong | *Haflong*: "It is the only hill station in the state." | Correct. No change to key. |
| 7 | Ganges | *Godavari River*: "India's second longest river after the Ganges River" | Correct. English option changed from Ganga to Ganges to match the cited spelling; Assamese option remains গংগা. |

## Defects and fixes

- **Q2 structural:** "at present" became "as of 2024" because the number of national parks can change. EN and AS both changed.
- **Q5 structural:** "largest north-bank tributary" became "largest tributary". The cited page supports "largest tributary" directly and does not carry the north-bank qualifier. EN and AS both changed.
- **Q7 structural:** English option "Ganga" became "Ganges", the spelling on the cited page. Assamese option unchanged.
- **Q0-Q7 explanations:** all eight were tautologies or under the gate. Each was rewritten in EN and AS with the fact and the keyed answer. EN lengths 97-139; AS lengths 101-127; every AS is at least 0.5x its EN.

## Checks

- `audit_file.py --check`: **PASS 8/0**
- `crosscheck.py --file`: **A0 C0 E0 F0**
- `answer_positions.py`: **A4 B2 C0 D2**, report only (fewer than 20), no rebalance
- `no_removal.py --base HEAD --file`: **8->8 questions, 32->32 options**
- `verified_coverage.py --check`: **PASS, missing=[] extra=[]**
- `verify_quotes.py`: **9/9 OK**
- `deep_check.py`: **8/8 OK (0 QUOTE, 0 ANSWER, 0 NOENTRY)**
- `dup_answers.py` scoped: **0 duplicate conflicts**
- `superlatives.py` scoped: **3 superlatives** (Q0, Q5, Q7), all three sourced above
- Blind re-audit `random.seed(589)`: **8/8**
- `unverified_check.py`: no open claim in this file; the global backlog is unchanged

## Tooling note

This file is a top-level JSON list. `audit_file.py` and `write_json.py` were treating the first quoted line (4 spaces) as the indent, so an unchanged list reported `FORMAT.serialization_differs`. Both now use indent 2 for a top-level list. `crosscheck.py`, `answer_positions.py`, `no_removal.py`, `deep_check.py`, `dup_answers.py` and `superlatives.py` now accept a top-level list of questions instead of assuming `{"questions": [...]}`.
