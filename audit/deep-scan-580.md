# Batch 580 deep scan — `data/content/science/nuclear-physics.json`

250 questions, 7 categories, 1,000 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked numbers,
stem-key match, second-correct options, negative stems, qualifiers and parity.

## Categories

| Category | Questions |
|---|---|
| Nucleus and Nuclear Properties | 35 |
| Radioactivity | 50 |
| Nuclear Reactions | 35 |
| Nuclear Fission | 35 |
| Nuclear Fusion | 30 |
| Nuclear Reactors and Applications | 35 |
| Subatomic Particles and Miscellaneous | 30 |

## Pass B content defects

| Q | Problem | Fix |
|---|---|---|
| 23 | Stem said Iron-56 has the highest binding energy per nucleon of all nuclei; Nickel-62 is higher | Stem now asks which of these nuclei is highest; explanation names Ni-62 as the absolute highest |
| 47 | Negative stem: "Which radiation is not deflected..." | Rewritten as "Which radiation passes undeflected through a magnetic field?" |
| 62 | Answer was complete but the stem did not ask for the main change | Stem now asks for the main change; answer "Only energy is released" is complete |
| 101 | Answer "A resonance at a particular energy" was circular | Stem now asks what happens to the probability; answer "It peaks at a particular energy" |
| 212 | Answer listed three uses for a singular question | Stem now asks which use creates new crop varieties; answer "In mutation breeding" |

## Pass A source alignment

Fourteen rows were reworded to the cited page: Q30, Q62, Q66, Q83, Q98, Q101,
Q106, Q130, Q137, Q149, Q152, Q210, Q212 and Q214. Examples: nuclear diameter
became 1.7 to 11.7 fm; cloud chamber became a particle detector showing tracks
of ionizing particles; subcritical mass became a mass below critical mass.

## Answer positions

The file opened with a 7-answer B run at Q215-Q221. Two option swaps (Q1 and
Q220) broke the run and restored A63 B63 C62 D62; no semantic key change.

## Structural and language work

- All 250 explanations were expanded with a category mechanism sentence.
- 14 answer fields were aligned to the keyed option.
- 16 option sets were reworded or glossed.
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
unverified_check    no nuclear-physics entry
```

Pass A found 14 source or stem defects. Pass B found the Iron-56 absolute-claim
error, the Q47 negative stem, and three answer-completeness fixes (Q62, Q101,
Q212). The second independent scan found no further
wrong key.
