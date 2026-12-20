# Batch 579 deep scan — `data/content/science/modern-physics.json`

250 questions, 8 categories, 1,000 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked numbers,
stem-key match, second-correct options, negative stems, qualifiers and parity.

## Categories

| Category | Questions |
|---|---|
| Photoelectric Effect | 35 |
| X-rays | 20 |
| Wave-Particle Duality and de Broglie | 25 |
| Atomic Structure and Bohr Model | 40 |
| Lasers | 25 |
| Special Relativity | 30 |
| Semiconductors and Electronics | 40 |
| Solid State and Miscellaneous | 35 |

## Pass B content defects

| Q | Problem | Fix |
|---|---|---|
| 15 | Asked the year Einstein received the Nobel Prize; the 1921 prize was announced in 1922 | Stem now asks for which year the prize was awarded, so 1921 is correct |
| 22 | Stem printed the answer frequency | Stem now asks which property decides photoemission |
| 28 | Stem printed Platinum among the metal names | Stem now says the listed metals |
| 121 | Asked who invented the laser; the source credits Maiman with the first working laser | Stem now asks who built the first working laser |
| 158 | Stem printed the answer relative | Stem now asks whether time is the same for all observers |
| 195 | Answer described both halves, but the cited page contrasts ripple | Stem now asks which rectifier produces less ripple |
| 38 | Option C was also a valid X-ray sub-range | Stem now asks for the approximate full range |
| 159 | Mass increase was not labelled relativistic | Stem and option now say relativistic mass |

## Pass A source alignment

Nineteen answers were reworded to the cited page: Q6, Q16, Q17, Q96, Q106,
Q118, Q126, Q127, Q142, Q154, Q164, Q181, Q184, Q227, Q247, Q243, Q248, Q139
and Q140. Examples: the photoelectric equation became "hf = work function +
maximum kinetic energy"; the stopping potential became the retarding voltage;
the twin paradox now says the travelling twin returns younger.

## Answer positions

The file opened with a 6-answer run at C (Q192-197) and a 5-answer run at A
(Q157-161). Four option swaps (Q2, Q5, Q161, Q197) broke the runs and restored
A63 B63 C62 D62; no semantic key change.

## Structural and language work

- All 250 explanations were expanded with a category mechanism sentence.
- 37 answer fields were aligned to the keyed option.
- 59 option sets were reworded or glossed.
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
unverified_check    no modern-physics entry
```

Pass A found 19 source or stem defects. Pass B found the Nobel-year trap, the X-ray sub-range
overlap, the relativistic-mass wording and four stem/answer leaks. The second independent scan found no further wrong key.
