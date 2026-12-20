# Deep scan — batch 555, `data/content/reasoning/paper-folding.json`

25 paper-folding questions. Each setup was parsed into its fold line(s) and punched point; the unfolded
holes are the orbit of that point under reflection across every fold line.

| Q | Key | Fold line(s) | Punch | Holes | Verdict |
|---|---|---|---|---|---|
| 0 | A | (50.0,4.0)-(50.0,96.0) | [(20.0, 25.0)] | 2 | ok |
| 1 | B | (50.0,4.0)-(50.0,96.0) | [(30.0, 72.0)] | 2 | ok |
| 2 | C | (50.0,4.0)-(50.0,96.0) | [(15.0, 40.0)] | 2 | ok |
| 3 | D | (50.0,4.0)-(50.0,96.0) | [(38.0, 18.0)] | 2 | ok |
| 4 | A | (50.0,4.0)-(50.0,96.0) | [(22.0, 62.0)] | 2 | ok |
| 5 | B | (4.0,50.0)-(96.0,50.0) | [(25.0, 18.0)] | 2 | ok |
| 6 | C | (4.0,50.0)-(96.0,50.0) | [(70.0, 35.0)] | 2 | ok |
| 7 | D | (4.0,50.0)-(96.0,50.0) | [(40.0, 20.0)] | 2 | ok |
| 8 | A | (4.0,50.0)-(96.0,50.0) | [(18.0, 42.0)] | 2 | ok |
| 9 | B | (4.0,50.0)-(96.0,50.0) | [(60.0, 30.0)] | 2 | ok |
| 10 | C | (4.0,4.0)-(96.0,96.0) | [(30.0, 20.0)] | 2 | ok |
| 11 | D | (4.0,4.0)-(96.0,96.0) | [(45.0, 32.0)] | 2 | ok |
| 12 | A | (4.0,4.0)-(96.0,96.0) | [(65.0, 28.0)] | 2 | ok |
| 13 | B | (4.0,4.0)-(96.0,96.0) | [(75.0, 45.0)] | 2 | ok |
| 14 | C | (4.0,4.0)-(96.0,96.0) | [(55.0, 15.0)] | 2 | ok |
| 15 | D | (96.0,4.0)-(4.0,96.0) | [(60.0, 60.0)] | 2 | ok |
| 16 | A | (96.0,4.0)-(4.0,96.0) | [(75.0, 40.0)] | 2 | ok |
| 17 | B | (96.0,4.0)-(4.0,96.0) | [(55.0, 62.0)] | 2 | ok |
| 18 | C | (96.0,4.0)-(4.0,96.0) | [(80.0, 35.0)] | 2 | ok |
| 19 | D | (96.0,4.0)-(4.0,96.0) | [(68.0, 55.0)] | 2 | ok |
| 20 | A | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | [(18.0, 20.0)] | 4 | ok |
| 21 | B | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | [(32.0, 14.0)] | 4 | ok |
| 22 | C | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | [(20.0, 35.0)] | 4 | ok |
| 23 | D | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | [(40.0, 20.0)] | 4 | ok |
| 24 | A | (50.0,4.0)-(50.0,96.0), (4.0,50.0)-(96.0,50.0) | [(28.0, 40.0)] | 4 | ok |

## Findings

**0 defects.** All 25 punches lie inside the shaded (folded) half. Single folds give 2 holes and the
double folds (x=50 and y=50) give 4; every keyed option matches the computed pattern. The explanations
already state the correct fold direction and hole count. Key spread A7 B6 C6 D6 already passes R16
(longest run 1).

## Blind re-audit

Options were matched by hole pattern, not by letter: **25/25** keyed options matched.

## Gate

`audit_file.py --check` **PASS 25/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 25→25, 100→100;
`verified_coverage.py` PASS; `verify_quotes.py` 25/25 OK. `deep_check.py` raises `KeyError: 'correct'`
because this bank keys answers as `a`; the geometry scan above replaces it.
