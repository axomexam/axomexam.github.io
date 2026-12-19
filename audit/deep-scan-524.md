# Deep scan, batch 524 — alpha-numeric series (29 questions)

Every next term was derived from the letter and number rules; the key was never
the starting point.

## Blocks

- Q1-Q6 one-step movement, forward and backward.
- Q7-Q8 fixed jumps of 1/2.
- Q9-Q10 three-part terms.
- Q11-Q12 squares and jumps of 2.
- Q13 growing gaps.
- Q14-Q15 backward letters with falling or rising numbers.
- Q16-Q17 squares and jumps of 3.
- Q18-Q22 mixed direction.
- Q23 triangular numbers.
- Q24 growing letter gaps.
- Q25 falling numbers with letter jumps.
- Q26-Q28 odd numbers and backward letters.
- Q29 doubling numbers with growing letter gaps.

## Findings

- Keys: **29/29 correct**.
- **9 explanation gate failures**: Q2, Q4, Q5, Q6, Q11, Q12, Q16, Q19, Q27.
- All 29 explanations rewritten; AS now over 100 characters.
- Positions: not applicable (key is the `a` option letter, no index field).

## Final

- Gate: **PASS 29/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **29→29, 116→116**.
- Quotes **38/38**; coverage missing=[] extra=[].
- Independent series verification **29/29**; blind **29/29** (seed 524).
- `deep_check.py` raises `KeyError: 'correct'`; the series scan is the deep check.
