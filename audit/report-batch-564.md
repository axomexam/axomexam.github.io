# Batch 564 — `data/content/reasoning/water-images.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 25 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/water-images.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 564)

**0 wrong keys, 0 defects.** A water image is a reflection across the horizontal water line, so every
source coordinate was mapped `(x, y) -> (x, 100-y)` and circles had their centre mapped while the radius
stayed the same. Each reflected source was compared shape-by-shape (polygon, polyline, circle) with all
four options.

In every one of the 25 questions exactly one option equals the reflection, and it is the key. The other
three options are always the original figure, the left-right mirror and the 180-degree rotation. A second
parser compared the EN and AS explanations' stated "original / mirror / 180" labels with the geometry and
found no mismatch.

Positions are A3 B6 C9 D7 (12/24/36/28%), all letters inside the 10-40% R16 band, so no rebalancing was
needed. The file is already canonical `indent=1`; the gate reports no format issue.

### Checks

`audit_file.py --check` **PASS 25/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 25→25, 100→100;
`verified_coverage.py` PASS; `verify_quotes.py` 25/25 OK.
Source: https://en.wikipedia.org/wiki/Mirror_image — quote: "a mirror image (in a plane mirror) is a
reflected duplication of an object that appears almost identical, but is reversed in the direction
perpendicular to the mirror surface".
