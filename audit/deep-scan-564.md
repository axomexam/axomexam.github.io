# Deep scan — batch 564, `data/content/reasoning/water-images.json`

25 water-image questions. A water image is a reflection across the horizontal water line, so every
source coordinate was mapped `(x, y) -> (x, 100-y)`; circles map their centre and keep the radius.
Each reflected source was compared shape-by-shape (polygon, polyline, circle) with all four options.

**0 wrong keys, 0 defects.** In every question exactly one option equals the reflection, and it is the
key. The other three are always the original, the left-right mirror and the 180-degree rotation.

| Q | Key | Matches | Other options |
|---|---|---|---|
| 0 | C | C | A original, B left-right mirror, D 180-degree rotation |
| 1 | C | C | A original, B left-right mirror, D 180-degree rotation |
| 2 | B | B | A original, C 180-degree rotation, D left-right mirror |
| 3 | C | C | A original, B 180-degree rotation, D left-right mirror |
| 4 | B | B | A 180-degree rotation, C original, D left-right mirror |
| 5 | C | C | A 180-degree rotation, B left-right mirror, D original |
| 6 | D | D | A 180-degree rotation, B left-right mirror, C original |
| 7 | B | B | A 180-degree rotation, C original, D left-right mirror |
| 8 | A | A | B left-right mirror, C 180-degree rotation, D original |
| 9 | C | C | A original, B left-right mirror, D 180-degree rotation |
| 10 | D | D | A 180-degree rotation, B left-right mirror, C original |
| 11 | A | A | B original, C left-right mirror, D 180-degree rotation |
| 12 | C | C | A 180-degree rotation, B original, D left-right mirror |
| 13 | B | B | A 180-degree rotation, C original, D left-right mirror |
| 14 | D | D | A original, B left-right mirror, C 180-degree rotation |
| 15 | C | C | A 180-degree rotation, B original, D left-right mirror |
| 16 | D | D | A original, B 180-degree rotation, C left-right mirror |
| 17 | D | D | A original, B 180-degree rotation, C left-right mirror |
| 18 | B | B | A left-right mirror, C original, D 180-degree rotation |
| 19 | A | A | B original, C left-right mirror, D 180-degree rotation |
| 20 | D | D | A original, B 180-degree rotation, C left-right mirror |
| 21 | B | B | A original, C left-right mirror, D 180-degree rotation |
| 22 | D | D | A 180-degree rotation, B original, C left-right mirror |
| 23 | C | C | A left-right mirror, B original, D 180-degree rotation |
| 24 | C | C | A left-right mirror, B 180-degree rotation, D original |

## Checks

- **Explanation letters:** the EN and AS explanations name the key first and classify the other three
  correctly; a parser compared every stated "original / mirror / 180" label with the geometry.
- **Positions:** A3 B6 C9 D7 (12/24/36/28%), all letters within the 10-40% R16 band.
- **Format:** the file is already canonical `indent=1`; the gate reports no format issue.

## Gate

`audit_file.py --check` **PASS 25/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 25->25, 100->100;
`verified_coverage.py` PASS; `verify_quotes.py` 25/25 OK.
