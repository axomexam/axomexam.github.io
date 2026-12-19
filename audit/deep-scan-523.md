# Deep scan, batch 523 — trigonometry (57 questions)

Every value was recomputed from the triangle or identity, not from the key.

## Blocks

- Q1-Q14 standard values of sin, cos and tan at 0°, 30°, 45°, 60°, 90°.
- Q15-Q22 identities and simple combinations.
- Q23-Q34 right-triangle ratios from sin θ.
- Q35-Q38 sin² + cos² and 1 − sin² / cos².
- Q39-Q46 complementary-angle differences.
- Q47-Q52 angle of elevation and shadow.
- Q53-Q56 tan, sec, cosec, cot.
- Q57 sin(A + B) expansion.

## Findings

- **13 wrong answers**:
  - Q25, Q28, Q31, Q34 asked for sin but keyed tan.
  - Q36: sin² 30° + cos² 60° = 1/2, keyed 1.
  - Q39-Q46: value 0, key pointed at −1, 1 or 2.
- **6 unit omissions**: Q47-Q52 options had no metre unit.
- **2 rule-A leaks**: Q48 and Q51 at 45° had shadow = printed height.
- **25 explanation gate failures**: all 57 explanations rewritten.
- **Positions**: A26 B11 C12 D8, run 9 → A15 B14 C14 D14, run 1.

## Final

- Gate: **PASS 57/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **57→57, 114→114**.
- Quotes **78/78**; coverage missing=[] extra=[].
- Independent trig recomputation **57/57**; blind **57/57** (seed 523).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the trig scan
  above is the deep check.
