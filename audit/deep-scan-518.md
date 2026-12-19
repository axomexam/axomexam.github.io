# Deep scan, batch 518 — simplification (50 questions)

Every expression was evaluated by BODMAS and then recomputed independently.

## Blocks

- Q1-Q6 basic BODMAS with multiplication and division.
- Q7-Q11 decimals, fractions and reciprocal division.
- Q12-Q17 powers, brackets and fractions.
- Q18-Q23 decimals, nested brackets and cube roots.
- Q24-Q29 decimals and fraction products.
- Q30-Q35 powers, brackets and decimal squares.
- Q36-Q41 mixed fractions, roots, decimals and a long chain.
- Q42-Q47 decimals, an identity, fraction division and nested brackets.
- Q48-Q50 powers of fractions and a three-fraction chain.

## Findings

- Keys: **50/50 correct**.
- No answer printed in a stem; no duplicate options; no language or explanation
  defect.
- **Positions**: A13 B13 C12 D12, run 1.

## Final

- Gate: **PASS 50/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **50→50, 100→100**.
- Quotes **50/50**; coverage missing=[] extra=[].
- Independent recomputation **50/50**; blind **50/50** (seed 518).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
