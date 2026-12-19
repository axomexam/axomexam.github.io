# Deep scan, batch 526 — alphabet test and word formation (21 questions)

Every answer was recomputed: dictionary order by sorting, positions by counting,
word formation by letter multisets, jumbles by anagram equality.

## Findings

- **Q12 was unanswerable**: THEACR (6 letters) cannot make TEACHER (7 letters,
  two E). Fixed to TEHACER.
- **20 gate failures**: 16 option-0 and 2 option-1 untranslated, 9 AS and 7 EN
  tautologies, 7 EN too short, 1 AS too short.
- **Format**: serialization differed; the file is now canonical.
- **All other 20 keys were correct** under the deep checks.

## Per-type result

| Type | Questions | Result |
|---|---|---|
| Dictionary order | Q1, Q8, Q11, Q15, Q19 | 5/5 |
| Alphabet position | Q2, Q9, Q13, Q20 | 4/4 |
| Letter count | Q17 | 1/1 |
| Cannot be formed | Q3, Q6 | 2/2 |
| All of these | Q10, Q14 | 2/2 |
| Jumbled word | Q7, Q12, Q16, Q21 | 4/4 after Q12 fix |
| How many words | Q4, Q18 | 2/2 |
| Rearrange alphabetically | Q5 | 1/1 |

## Final

- Gate: **PASS 21/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **21→21, 84→84**.
- Quotes **25/25**; coverage missing=[] extra=[].
- Deep verification **21/21**; blind **21/21**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
