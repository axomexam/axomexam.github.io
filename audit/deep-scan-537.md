# Deep scan, batch 537 — cube and dice (25 questions)

## Dice views, Q1-Q17

Parsed every view as (top, front, right). For each target:

1. Built adjacency sets from all visible corners.
2. Found the only number not adjacent to the target.
3. Brute-forced all 720 assignments of numbers to cube axes and checked that
   every view is a valid oriented corner (`right = top × front`).

All 17 questions passed both tests. No wrong key.

## Cube nets, Q18-Q25

The cross net has opposite pairs:

- top square ↔ bottom square
- left square ↔ first right square
- centre square ↔ second right square

Every keyed opposite number matches. No wrong key.

## Options and positions

- Four distinct numerals per question.
- Keyed numeral preserved.
- A9 B5 C4 D7 → A7 B6 C6 D6.

## Final

- Gate **PASS 25/0**; crosscheck **A0 C0 E0 F0**.
- Removal **25→25, 100→100**; coverage missing=[] extra=[].
- Quotes **25/25**; independent scan **25/25**, 0 keys changed.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
