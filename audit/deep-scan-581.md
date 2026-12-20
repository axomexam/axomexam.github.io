# Batch 581 deep scan — `data/content/science/optics.json`

250 questions, 8 categories, 1,000 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked numbers,
stem-key match, second-correct options, negative stems, qualifiers and parity.

## Categories

| Category | Questions |
|---|---|
| Nature of Light and Reflection | 35 |
| Spherical Mirrors | 30 |
| Refraction | 35 |
| Lenses | 35 |
| Prism and Dispersion | 25 |
| Optical Instruments | 30 |
| Human Eye and Vision | 20 |
| Interference, Diffraction and Polarization | 40 |

## Pass B structural defects

| Q | Problem | Fix |
|---|---|---|
| 34 | "Quantum theory of light" was ambiguous between Planck and Einstein | Stem now asks who proposed discrete light quanta called photons |
| 94 | Answer "Glass" was printed in the stem | Stem now asks which medium is denser than water |
| 129 | "Unit of focal length" had two valid units, centimetre and metre | Stem now asks for the SI unit |
| 142 | Two reverse spectrum sequences were both valid | Stem now fixes the direction, violet to red |
| 159 | VIBGYOR and ROYGBIV were both valid acronyms | Stem now fixes the direction, violet to red |
| 191 | Pupil and iris were both plausible | Stem now asks for the opening that controls light |
| 121 | Thick lens shorter focal length was unqualified | Stem now fixes the same material and curvature |

Q151 was replaced with a source-supported Abbe-number question because the
cited page did not define dispersive power.

## Pass A source alignment

Thirty rows were reworded to the cited page, including principal axis, radius
of curvature, real and virtual images, refraction direction, lens shape,
optical centre, concave-lens image, fringe width, Newton's rings, diffraction,
polarization, Brewster's angle, myopic far point and refracting telescope.
Fourteen numeric or formula options were glossed in Assamese.

## Answer positions

The file opened with a 6-answer C run at Q192-Q197. Three option swaps (Q0,
Q2, Q197) broke the run and restored A63 B63 C62 D62; only Q151 changed topic.

## Structural and language work

- All 250 explanations were expanded with a category mechanism sentence.
- 39 answer fields were aligned to the keyed option.
- 45 option sets were reworded or glossed.
- Positions ended A63 B63 C62 D62 (25/25/25/25%), longest run 5.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A63 B63 C62 D62, longest run 5
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no optics entry
```

Pass A found 30 source rows and 14 untranslated options. Pass B found six
structural ambiguities. The second independent scan found no wrong key.
