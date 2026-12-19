# Deep scan, batch 534 — visual pattern completion (25 questions)

Every sequence was parsed from SVG geometry.

## Findings

- **No wrong answer keys.** Sides 3-4-5 → 6 (7 questions), dots 1-2-3 → 4
  (6 questions), dots 7-6-5 → 4 (3 questions), and 90° rotations (9 questions)
  all match the keyed option at distance 0.0.
- **Gate schema gap:** options carry only `fig`, so `option_as_missing` fired
  25 times. `audit_file.py` now accepts SVG-only figure options.
- **Positions:** A6 B3 C9 D7 → A7 B6 C6 D6; 16 explanation letters updated.
- **No duplicates:** all 25 sequence/option combinations are unique.

## Final

- Gate **PASS 25/0**; crosscheck **A0 C0 E0 F0**.
- Removal **25→25, 100→100**; coverage missing=[] extra=[].
- Quotes **25/25**; independent geometry scan **25/25**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
