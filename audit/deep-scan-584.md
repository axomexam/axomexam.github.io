# Batch 584 deep scan — `data/content/science/thermodynamics.json`

250 questions, 8 categories, 1,000 options. Pass A solved every question with
the key hidden; Pass B attacked definitions, second-correct options, sign
conventions, ideal-gas qualifiers and source wording.

## Categories

| Category | Questions |
|---|---|
| Heat and Temperature | 30 |
| Calorimetry | 30 |
| Thermal Expansion | 30 |
| Heat Transfer | 35 |
| Gas Laws and Kinetic Theory | 30 |
| Thermodynamic Processes | 35 |
| Laws of Thermodynamics | 40 |
| Entropy and Miscellaneous | 20 |

## Defects

| Q | Problem | Fix |
|---|---|---|
| 31 | Option C said 1 g by 1 K, which is also specific heat capacity | Changed to 1 mole (molar heat capacity) |
| 190 | Both ΔU=Q−W and ΔU=Q+W were options | Stem fixes W as work done by the system |
| 27 | Steam at normal pressure can be any temperature above 100°C | Stem now says saturated steam |
| 160 | Isothermal ΔU=0 is true for an ideal gas, not every system | Stem adds “For an ideal gas” |
| 164 | ΔU=−W uses the work-by-gas convention | Stem states the convention |
| 47, 68, 98, 176 | Answer printed in the stem | Reworded |

No hard wrong key was found. Q31 was a second-correct option, Q190/Q164 were
sign conventions, Q27/Q160 were missing qualifiers.

## Source alignment

Fifty-four option sets did not match the cited page. Answers were shortened to
the exact page wording, for example `Copper`, `22.4 L`, `0°C and 1 atm`,
`5 degrees of freedom`, `W/m K`, `q_c/W`, `q_h/W`, `t_c/(t_h - t_c)` and
`ΔS = Q/T`. Twenty-eight formula/value option sets received Assamese glosses.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A63 B63 C62 D62, longest run 5
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
```

The second pass found no hard wrong key; the remaining defects were wording,
qualifiers and sign conventions.
