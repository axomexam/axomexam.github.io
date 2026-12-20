# Batch 554 — `data/content/reasoning/paper-cutting.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 23 |
| Questions removed | **0** |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 11 | A square sheet is folded along the dotted line (the… | The sheet is folded along the diagonal fold line. When it is unfolded, the cut-out part is ref… | The sheet is folded along the diagonal fold line, and the cut is symmetric about that line. When the sheet is unfolded, the two h… |
| 16 | A square sheet is folded along the dotted line (the… | The sheet is folded along the diagonal fold line. When it is unfolded, the cut-out part is ref… | The sheet is folded along the diagonal fold line, and the cut is symmetric about that line. When the sheet is unfolded, the two h… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/paper-cutting.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 554)

Each setup was parsed into its fold line(s) and cut shape; the unfolded hole pattern is the orbit of
the cut under reflection across every fold line. **0 wrong key letters; 4 wrong figures.**

**Q7 (key D).** The cut triangle (55,29),(63,41),(47,41) is vertically asymmetric. Reflecting across
the horizontal fold y=50 gives (55,71),(63,59),(47,59) — apex down. Option D's second hole was the same
triangle translated down, apex up. The figure was corrected to the true mirror.

**Q19 (key D).** With folds at x=50 and y=50 the cut has four images. D's two vertically mirrored
triangles were translated copies; corrected to (20,68),(28,56),(12,56) and (80,68),(88,56),(72,56).

**Q11 (key D) and Q16 (key A).** The cuts straddled the diagonal fold line, so the two halves do not
coincide and "one hole" was false; no option matched. Each cut was moved onto its fold line as a
symmetric triangle — Q11 on y=x: (50,50),(60,52),(52,60); Q16 on x+y=100: (50,50),(60,48),(52,40) —
so unfolding leaves a single hole. The explanations were rewritten to say so.

Source: https://en.wikipedia.org/wiki/Reflection_%28mathematics%29 — quote: "the image of a figure by
a reflection is its mirror image in the axis or plane of reflection."

**Positions.** A7 B6 C6 D6 already passes R16 (28%/24%/24%/24%, longest run 1); no key letters changed,
so no rebalancing.

**Checks.** `audit_file.py --check` PASS 25/0. `crosscheck.py` A0 C0 E0 F0. `no_removal.py`
25→25, 100→100. `verified_coverage.py` PASS. `verify_quotes.py` 29/29 OK. `deep_check.py` raises
`KeyError: 'correct'`; the geometry scan in `deep-scan-554.md` replaces it (25/25). Blind re-audit
25/25 (matched by shape, not by letter). `unverified_check.py` adds 0 open claims for this file.
