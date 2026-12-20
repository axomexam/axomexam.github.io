# Batch 577 deep scan — `data/content/science/mechanics.json`

250 questions, 10 categories, 1,000 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked the file
for numbers, stem-key match, negative stems, second-correct options and parity.

## Categories

| Category | Questions |
|---|---|
| Units, Measurement and Dimensions | 20 |
| Kinematics | 35 |
| Vectors and Projectile Motion | 20 |
| Newton's Laws of Motion | 35 |
| Friction | 20 |
| Work, Energy and Power | 35 |
| Momentum and Collisions | 25 |
| Circular Motion and Gravitation | 30 |
| Rotational Motion and Rigid Body | 20 |
| Simple Harmonic Motion and Waves | 10 |

## Pass B content defects

| Q | Problem | Fix |
|---|---|---|
| 67 | Stem asked for the angle of maximum range from a 30-degree launch; 60 degrees gives the same range, not the maximum (45 degrees) | Stem now asks for the equal-range angle; key stays 60 |
| 209 | Negative stem "does NOT depend" | Now asks which quantity is absent from the escape-velocity formula |
| 244 | Negative stem "does NOT depend" | Now asks which quantity is absent from the pendulum formula |

## Pass A source alignment

Thirteen answers were reworded to the cited page: Q58, Q95, Q117, Q123, Q125,
Q166, Q180, Q198, Q203, Q215, Q219, Q232 and Q233. Examples: the gravity formula
became F = G m1 m2 / r2; the rod midpoint claim became the centroid of a
uniform-density body; the lift answer became free fall; the friction answer
became the source sentence that a moving body is easier to keep moving.

## Structural and language work

- All 250 explanations were expanded with a category mechanism sentence.
- 41 answer fields were aligned to the keyed option.
- 46 option sets with bare formulas, numbers or dimensions got Assamese glosses.
- Positions stayed A63 B63 C62 D62 (25/25/25/25%), longest run 5.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A63 B63 C62 D62, longest run 5
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no mechanics entry
```

Pass A found 13 source-wording mismatches. Pass B found 3 content/rule-E
defects. The second independent scan found no further wrong key.
