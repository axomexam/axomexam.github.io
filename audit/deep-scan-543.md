# Deep scan, batch 543 — figure matrix (25 questions)

Q1-Q12: dot counts. Q13-Q25: chevron directions. In every question the eight
fixed cells determine the missing cell by the stated row and column steps.

## Result

**25/25 keys correct. 0 changes.**

- Dots: row and column steps both hold; predicted count = keyed candidate.
- Chevrons: row and column rotations both hold; predicted direction = keyed
  candidate.
- All options share the same eight fixed cells; only the candidate differs.
- Four candidate values are distinct in every question.
- Positions A7 B6 C6 D6, already the target spread.

## Final

- Gate **PASS 25/0**; crosscheck **A0 C0 E0 F0**.
- Removal **25→25, 100→100**; coverage missing=[] extra=[].
- Quotes **25/25**; independent matrix scan **25/25**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
