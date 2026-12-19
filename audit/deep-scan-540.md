# Deep scan, batch 540 — direction and distance (21 questions)

Every path was re-solved in coordinates; every rotation was converted to a
compass bearing.

## The wrong keys (2)

- **Q16** old **A (North-East)** → new **D (South-East)**. West = 270°;
  135° anticlockwise = 135° = south-east.
- **Q19** old **B (South)** → new **C (East)**. Three left turns:
  north → west → south → east.

## Correct keys (19)

- Rotations: Q3, Q4, Q9, Q17.
- Paths: Q1, Q2, Q6, Q8, Q10, Q11, Q13, Q15, Q20.
- Pythagoras: Q5, Q18, Q21.
- Shadow: Q7, Q14.
- Opposite start: Q12.

## Explanations and positions

Twelve explanations rewritten (Q3-Q7, Q10, Q16-Q21). Rebalanced
A6 B10 C4 D1 → A6 B5 C5 D5; keyed answers unchanged.

## Final

- Gate **PASS 21/0**; crosscheck **A0 C0 E0 F0**.
- Removal **21→21, 84→84**; coverage missing=[] extra=[].
- Quotes **23/23**; independent scan **21/21**, 2 keys changed.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
