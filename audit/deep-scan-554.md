# Deep scan — batch 554, `data/content/reasoning/paper-cutting.json`

25 paper-cutting questions. Each setup group was parsed into its fold line(s) and cut shape, then the
unfolded hole pattern was computed by reflecting the cut across every fold line. The option whose
result group matches that pattern is the answer.

| Q | Key | Fold line(s) | Cut | Holes | Note |
|---|---|---|---|---|---|
| 0 | A | (50.0,4.0)-(50.0,96.0) | circ (18.0,30.0) r6.5 | 2 | ok |
| 1 | B | (50.0,4.0)-(50.0,96.0) | poly 30.0,63.0 37.0,70.0 30.0,77.0 23.0,70.0 | 2 | ok |
| 2 | C | (50.0,4.0)-(50.0,96.0) | poly 14.0,39.0 22.0,51.0 6.0,51.0 | 2 | ok |
| 3 | D | (50.0,4.0)-(50.0,96.0) | sq (32.8,14.8) 10.4 | 2 | ok |
| 4 | A | (50.0,4.0)-(50.0,96.0) | circ (50.0,60.0) r6.5 | 1 | ok |
| 5 | B | (4.0,50.0)-(96.0,50.0) | circ (70.0,25.0) r6.5 | 2 | ok |
| 6 | C | (4.0,50.0)-(96.0,50.0) | poly 35.0,13.0 42.0,20.0 35.0,27.0 28.0,20.0 | 2 | ok |
| 7 | D | (4.0,50.0)-(96.0,50.0) | poly 55.0,29.0 63.0,41.0 47.0,41.0 | 2 | mirror fixed in D |
| 8 | A | (4.0,50.0)-(96.0,50.0) | sq (39.8,44.8) 10.4 | 1 | ok |
| 9 | B | (4.0,4.0)-(96.0,96.0) | poly 30.0,13.0 37.0,20.0 30.0,27.0 23.0,20.0 | 2 | ok |
| 10 | C | (4.0,4.0)-(96.0,96.0) | circ (45.0,35.0) r6.5 | 2 | ok |
| 11 | D | (4.0,4.0)-(96.0,96.0) | poly 50.0,50.0 60.0,52.0 52.0,60.0 | 1 | cut moved onto y=x |
| 12 | A | (4.0,4.0)-(96.0,96.0) | sq (64.8,39.8) 10.4 | 2 | ok |
| 13 | B | (96.0,4.0)-(4.0,96.0) | poly 60.0,53.0 67.0,60.0 60.0,67.0 53.0,60.0 | 2 | ok |
| 14 | C | (96.0,4.0)-(4.0,96.0) | circ (75.0,45.0) r6.5 | 2 | ok |
| 15 | D | (96.0,4.0)-(4.0,96.0) | sq (49.8,64.8) 10.4 | 2 | ok |
| 16 | A | (96.0,4.0)-(4.0,96.0) | poly 50.0,50.0 60.0,48.0 52.0,40.0 | 1 | cut moved onto x+y=100 |
| 17 | B | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | circ (20.0,20.0) r6.5 | 4 | ok |
| 18 | C | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | poly 35.0,7.0 42.0,14.0 35.0,21.0 28.0,14.0 | 4 | ok |
| 19 | D | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | poly 20.0,32.0 28.0,44.0 12.0,44.0 | 4 | two mirrors fixed in D |
| 20 | A | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | sq (34.8,19.8) 10.4 | 4 | ok |
| 21 | B | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | circ (50.0,50.0) r6.5 | 1 | ok |
| 22 | C | (50.0,4.0)-(50.0,96.0) | poly 24.0,48.0 31.0,55.0 24.0,62.0 17.0,55.0 | 2 | ok |
| 23 | D | (4.0,50.0)-(96.0,50.0) | sq (19.8,34.8) 10.4 | 2 | ok |
| 24 | A | (4.0,4.0)-(96.0,96.0) | circ (55.0,25.0) r6.5 | 2 | ok |

## Findings

**0 wrong key letters; 4 wrong figures.**

- **Q7 (key D):** the cut triangle is vertically asymmetric, so the horizontal fold must flip it.
  Option D's second hole was the same triangle translated down, not mirrored. Fixed to
  (55,71),(63,59),(47,59).
- **Q19 (key D):** same defect with two folds. D's two vertically mirrored triangles were translated;
  fixed to (20,68),(28,56),(12,56) and (80,68),(88,56),(72,56).
- **Q11 (key D):** the cut (60,54),(68,66),(52,66) straddled y=x, so "one hole" was false and no option
  matched. The cut was moved onto the line as a symmetric triangle (50,50),(60,52),(52,60), whose two
  halves coincide on unfolding.
- **Q16 (key A):** the cut straddled x+y=100; moved to the symmetric triangle
  (50,50),(60,48),(52,40).

The Q11 and Q16 explanations were rewritten to say the cut is symmetric about the fold line and
appears once. The other 21 questions were already correct.

## Blind re-audit

The geometry check is independent of the stored key: options were matched by shape, not by letter.
All **25/25** keyed options matched.

## Gate

`audit_file.py --check` **PASS 25/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 25→25, 100→100;
`verified_coverage.py` PASS; `verify_quotes.py` 29/29 OK (25 confirmed + 4 corrected rows).
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a`; the geometry scan
above replaces it.
