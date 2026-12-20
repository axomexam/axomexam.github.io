# Batch 556 — `data/content/reasoning/rule-detection.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 24 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `question_en` | Which of the following letter-groups follows the rule: the letters move forward with a constant gap of two le… | Which of the following letter-groups follows the rule: each letter moves forward by two places in the alphabe… |
| 1 | `question_as` | তলৰ কোনটো আখৰ-গোটে নিয়মটো মানি চলে: আখৰবোৰ দুটা আখৰৰ ব্যৱধানত আগবাঢ়ে? | তলৰ কোনটো আখৰ-গোটে নিয়মটো মানি চলে: প্ৰতিটো আখৰ বৰ্ণমালাত দুটা স্থানকৈ আগবাঢ়ে? |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | Which of the following letter-groups follows the ru… | Option B (ACE) follows the rule since A→C→E each moves forward by two letters. The others do n… | Option B (ACE) follows the rule since A→C→E each moves forward by two places. The others do not keep this constant gap, so the co… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/rule-detection.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis (batch 556)

15 letter/number rules were recomputed and 10 figure rules were checked by counting sides (SVG polygon
vertices) and dots (SVG circles). **0 wrong key letters; 1 ambiguous stem.**

**Q1.** The stem asked for a "constant gap of two letters". Under that wording both **BEH**
(B→E→H, +3 each) and **ACE** (A→C→E, +2 each) are constant-gap groups: "gap of two letters" commonly
means two letters between (+3), while the explanation intended a move of two places (+2). The stem and
explanation now say "two places", so ACE is the unique answer. Key B unchanged.

The other 24 are unique:
- Q0 DEF consecutive; Q2 ZYX reverse; Q3 GIK sum 27 (÷3); Q4 AEP two vowels; Q5 144 (÷9);
  Q6 234 digit sum 9 (odd); Q7 35 both digits odd; Q8 4:16; Q9 5,9,13 (+4); Q10 almost;
  Q11 computer (o,u,e); Q12 orange; Q13 board (b=2,d=4); Q14 papaya (6 letters).
- Q15–Q24: A 3s/3d, A 4s even, C 4s/2d, B 3s/4d, A triangle, D pentagon/3d, A hexagon/4d,
  C 4s/6d, D triangle/5d, B quadrilateral/4d.

Sources: Alphabetical order, Divisibility rule, Parity, Square number, Vowel, Arithmetic progression and
Polygon (quotes in `audit/verified-reasoning-rule-detection.json`).

**Positions.** A8 B8 C3 D6 (32%/32%/12%/24%, longest run 3) already passes R16; no rebalancing.

**Checks.** `audit_file.py --check` PASS 25/0. `crosscheck.py` A0 C0 E0 F0. `no_removal.py`
25→25, 100→100. `verified_coverage.py` PASS. `verify_quotes.py` 26/26 OK. `deep_check.py` raises
`KeyError: 'correct'`; the rule scan in `deep-scan-556.md` replaces it (25/25). Blind re-audit 25/25.
`unverified_check.py` adds 0 open claims for this file.
