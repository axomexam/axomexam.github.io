# Batch 555 — `data/content/reasoning/paper-folding.json`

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
python3 audit/audit_file.py data/content/reasoning/paper-folding.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 555)

Each setup was parsed into its fold line(s) and punched point; the unfolded holes are the orbit of that
point under reflection across every fold line. **0 defects: all 25 keys, figures and explanations are
correct.**

- Q0–Q4 fold at x=50 (vertical), Q5–Q9 at y=50 (horizontal), Q10–Q14 on y=x and Q15–Q19 on x+y=100
  (diagonal): 2 holes each.
- Q20–Q24 fold at x=50 and y=50: 4 holes each.
- Every punch lies inside the shaded (folded) half, so the duplication rule applies.
- The explanations already state the correct fold direction and hole count; nothing was rewritten.
- Key spread A7 B6 C6 D6 (28%/24%/24%/24%, longest run 1) already passes R16; no rebalancing.

Source: https://en.wikipedia.org/wiki/Reflection_%28mathematics%29 — quote: "the image of a figure by
a reflection is its mirror image in the axis or plane of reflection."

**Checks.** `audit_file.py --check` PASS 25/0. `crosscheck.py` A0 C0 E0 F0. `no_removal.py`
25→25, 100→100. `verified_coverage.py` PASS. `verify_quotes.py` 25/25 OK. `deep_check.py` raises
`KeyError: 'correct'`; the geometry scan in `deep-scan-555.md` replaces it (25/25). Blind re-audit
25/25. `unverified_check.py` adds 0 open claims for this file.
