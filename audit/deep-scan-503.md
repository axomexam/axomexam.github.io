# Deep scan, batch 503 — boats and streams (42 questions)

One file, one chunk of 42. Every question was solved from its stem; the key was
never the starting point.

## Chunk 1 — Q1-Q42

- Keys: **42/42 correct**.
- Q1, Q2, Q5, Q16, Q28, Q40: D = b + s or U = b − s.
- Q6, Q7, Q14, Q15, Q19, Q26, Q27, Q31, Q38, Q39: b = (D + U)/2, s = (D − U)/2.
- Q3, Q4, Q17, Q29, Q41: time = distance / speed.
- Q18, Q30, Q42: distance = speed × time.
- Q8, Q20, Q32: same-distance time ratio up:down = D:U.
- Q9, Q10, Q11, Q12, Q21, Q22, Q24, Q33, Q34, Q36: same-distance time equations.
- Q13, Q25, Q37: time-difference distances.
- Q23, Q35: distance and two times give D and U.
- Second-true option: **none**.
- Defects: **10 structural, 0 wrong keys**.

## Q7 — rule A on a substring

"2 km/h" is inside "12 km/h", so crosscheck fired. The stem now reads 14 and
10 km/h; (14 − 10)/2 = 2 km/h. Answer and key unchanged.

## Nine ratio answer fields

Q8, Q10, Q14, Q20, Q22, Q26, Q32, Q34 and Q38 had `answer_as` `"3 : 2"` while the
option read `"3:2"`. Each answer field now equals the keyed option text (R47).
Options, keys and explanations unchanged.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Positions: **A11 B11 C10 D10** (run 1), unchanged.
- Quotes **52/52** (42 rows + 10 corrected); coverage missing=[] extra=[].
- Blind **42/42** (seed 503; sample 25/25).
- `deep_check.py` assumes list options and raises `KeyError: 'a'` on this legacy
  dict schema; the arithmetic scan above is the deep check.
