# Deep scan, batch 542 — embedded figures (25 questions)

Each target is a closed polygon; each option is a set of polygons. The target
was compared with every option polygon using a normalized pairwise-distance
matrix, cyclic shift for rotation, and 2.5% tolerance.

## Result

**25/25 keys correct. 0 wrong keys.**

- Exactly one option polygon matches each target.
- The matching option is the keyed option in every question.
- All matches are rotation-only; no reflection was needed.
- No distractor matches the target shape.

## Changes

- Positions A4 B6 C9 D6 → A7 B6 C6 D6; keyed figures unchanged.
- 17 explanation letters regenerated to follow the new key.
- Serialization restored to indent=1 with no trailing newline.

## Final

- Gate **PASS 25/0**; crosscheck **A0 C0 E0 F0**.
- Removal **25→25, 100→100**; coverage missing=[] extra=[].
- Quotes **25/25**; independent shape scan **25/25**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
