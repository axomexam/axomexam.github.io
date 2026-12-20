# Batch 560 — `data/content/reasoning/statement-assumptions.json`

## Summary

| | |
|---|---|
| Questions audited | **48** |
| Questions corrected | **0** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 48 |
| Questions removed | **0** |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/statement-assumptions.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 560)

**0 wrong keys, 0 structural fixes, 0 explanation rewrites.** Each assumption was tested for necessity:
would the statement or scheme still make sense if the assumption were false? Restatements, contrary
statements and unwarranted predictions are not implicit.

- **Only I implicit (A):** Q1, Q5, Q6, Q11, Q14, Q16, Q20, Q24, Q28, Q32, Q36, Q40, Q44.
- **Only II implicit (B):** Q4, Q7, Q10, Q15, Q17, Q21, Q25, Q29, Q33, Q37, Q41, Q45.
- **Both implicit (C):** Q0, Q2, Q8, Q12, Q18, Q22, Q26, Q30, Q34, Q38, Q42, Q46.
- **Neither implicit (D):** Q3, Q9, Q13, Q19, Q23, Q27, Q31, Q35, Q39, Q43, Q47.

Borderline calls were checked: Q0 II (funds for an announced scheme) and Q8 I (an appeal presumes the
people can give) are implicit; Q4/Q7/Q10/Q15/Q17/Q21/Q25/Q29/Q33/Q37/Q41/Q45 pair a contrary first
assumption with a necessary second; the factual-statement items (Q3, Q9, Q13, Q19, Q23, Q27, Q31, Q35,
Q39, Q43, Q47) offer unwarranted inferences, so neither is implicit.

### Checks

`audit_file.py --check` **PASS 48/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 48→48, 192→192;
`verified_coverage.py` PASS; `verify_quotes.py` 48/48 OK. Positions A13 B12 C12 D11, run 2.
`deep_check.py` is not applicable here (it expects `correct`; this file uses `a`). Source:
https://en.wikipedia.org/wiki/Presupposition — quote: "a presupposition is an implicit assumption
about the world or background belief relating to an utterance, whose truth is taken for granted in
discourse".
