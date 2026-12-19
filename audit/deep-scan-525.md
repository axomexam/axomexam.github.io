# Deep scan, batch 525 — alphabet series (37 questions)

Every next letter, pair or triplet was derived from the step rule; the key was
never the starting point.

## Blocks

- Q1-Q5 forward steps of 2 or 3.
- Q6-Q8 backward steps of 1, 2 or 4.
- Q9 alternating forward and backward.
- Q10-Q11 growing gaps.
- Q12-Q13 steps of 3 and 4.
- Q14 letter pairs, first forward and second backward.
- Q15, Q33 triplets shifted by one.
- Q16, Q30, Q35 consecutive pairs.
- Q17 reverse triplets.
- Q18 gaps +4, +5, +7, +9.
- Q19-Q29 single-letter steps, forward and backward.
- Q31-Q32 pairs with fixed or alternating steps.
- Q34 mixed triplet.
- Q36-Q37 one-step forward and two-step backward.

## Findings

- Keys: **37/37 correct**.
- **37 language failures**: AS options were Latin letters identical to EN.
- **29 AS and 27 EN tautologies**, 25 EN explanations under 90 characters.
- All 148 options transliterated; all 37 explanations rewritten.
- Positions: not applicable (key is the `a` option letter).

## Final

- Gate: **PASS 37/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **37→37, 148→148**.
- Quotes **42/42**; coverage missing=[] extra=[].
- Independent series verification **37/37**; blind **37/37** (seed 525).
- `deep_check.py` raises `KeyError: 'correct'`; the series scan is the deep check.
