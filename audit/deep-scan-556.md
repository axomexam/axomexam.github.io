# Deep scan — batch 556, `data/content/reasoning/rule-detection.json`

25 rule-detection questions: 15 letter/number rules and 10 figure rules. Every rule was recomputed from
the option data; for figures, sides were counted from the SVG polygon and dots from the circles.

| Q | Type | Key | Answer | Note |
|---|---|---|---|---|
| 0 | rule_detection | A | DEF | ok |
| 1 | rule_detection | B | ACE | stem disambiguated |
| 2 | rule_detection | A | ZYX | ok |
| 3 | rule_detection | A | GIK | ok |
| 4 | rule_detection | C | AEP | ok |
| 5 | rule_detection | D | 144 | ok |
| 6 | rule_detection | B | 234 | ok |
| 7 | rule_detection | D | 35 | ok |
| 8 | rule_detection | D | 4:16 | ok |
| 9 | rule_detection | B | 5, 9, 13 | ok |
| 10 | rule_detection | A | almost | ok |
| 11 | rule_detection | B | computer | ok |
| 12 | rule_detection | B | orange | ok |
| 13 | rule_detection | B | board | ok |
| 14 | rule_detection | D | papaya | ok |
| 15 | rule_detection | A | 3 sides/3 dots | ok |
| 16 | rule_detection | A | 4 sides/3 dots | ok |
| 17 | rule_detection | C | 4 sides/2 dots | ok |
| 18 | rule_detection | B | 3 sides/4 dots | ok |
| 19 | rule_detection | A | 3 sides/1 dots | ok |
| 20 | rule_detection | D | 5 sides/3 dots | ok |
| 21 | rule_detection | A | 6 sides/4 dots | ok |
| 22 | rule_detection | C | 4 sides/6 dots | ok |
| 23 | rule_detection | D | 3 sides/5 dots | ok |
| 24 | rule_detection | B | 4 sides/4 dots | ok |

## Findings

**0 wrong key letters; 1 ambiguous stem (Q1).**

Q1 asked for a "constant gap of two letters". Under that wording both **BEH** (B→E→H, +3 each) and
**ACE** (A→C→E, +2 each) are constant-gap groups: "gap of two letters" commonly means two letters
between (+3), while the explanation intended a move of two places (+2). The stem and explanation now
say "two places", so ACE is the unique answer. Key B unchanged.

All other questions are unique: divisibility by 9 (144), odd digit sum (234), both digits odd (35),
square pair (4:16), constant difference 4 (5,9,13), alphabetical words (almost), three vowels
(computer), vowel at both ends (orange), first/last letter gap 2 (board), even length (papaya), and the
figure rules (sides = dots, even sides/dots, dots = sides+1/+2, triangle, pentagon with 3 dots, hexagon
with 4 dots, quadrilateral with 4 dots).

## Blind re-audit

`random.seed(556)`; options shuffled and the key hidden. All **25/25** keyed options matched the
recomputed rule. Spread A8 B8 C3 D6 passes R16 (longest run 3).

## Gate

`audit_file.py --check` **PASS 25/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 25→25, 100→100;
`verified_coverage.py` PASS; `verify_quotes.py` 26/26 OK (25 confirmed + 1 corrected row).
`deep_check.py` raises `KeyError: 'correct'`; the rule scan above replaces it.
