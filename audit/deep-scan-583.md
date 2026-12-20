# Batch 583 deep scan — `data/content/science/physical-chemistry.json`

250 questions, 8 categories, 1,000 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked formulas,
numbers, stem-key match, second-correct options and parity.

## Categories

| Category | Questions |
|---|---|
| Atomic Structure | 30 |
| Chemical Bonding | 30 |
| States of Matter | 30 |
| Solutions | 30 |
| Chemical Kinetics | 30 |
| Chemical Equilibrium | 30 |
| Electrochemistry | 30 |
| Thermodynamics and Thermochemistry | 40 |

## Pass B defects

| Q | Problem | Fix |
|---|---|---|
| 77 | Compressibility factor keyed as `PV/RT`; the definition is `PV/nRT` | Key moved from A to C; answer text updated |
| 67 | STP has two accepted definitions: 0°C/1 atm and 0°C/1 bar | Stem now asks for the classical STP tied to 22.4 L |
| 68 | 22.4 L molar volume applies to 0°C/1 atm, not 1 bar | Stem now specifies classical STP (0°C, 1 atm) |

Q77 is a genuine wrong key, not a wording issue. The old option omitted `n`.
After the key move, Q2 was swapped C→A to keep the 63/63/62/62 spread.

## Pass A source alignment

Twenty-four answers did not appear on the cited page. They included the molar
volume, the colligative-property list, tonicity, normality, Faraday constant,
enthalpy relation, specific conductance, bond energy and several definition
rows. Sources were changed to the exact article and answers shortened to the
page wording. Nine quote rows were replaced with exact sentences.

## Language and format

- All 250 explanations were expanded with a category mechanism sentence.
- Twenty-four option sets were shortened and glossed in Assamese.
- The file keeps its HEAD serialization, including the trailing newline.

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

## Second independent scan

The second pass re-solved all 250 questions from the options with the key
hidden and checked definitions, not only whether the answer appeared on a page.

| Q | Problem | Fix |
|---|---|---|
| 51 | Lattice energy was worded as energy released on formation; the IUPAC definition is the energy required to separate the crystal into gaseous ions | Option and answer now use the separation definition, matching Q243 |
| 102 | Osmosis said "lower concentration to higher concentration" without naming the solute | Option now says lower solute concentration to higher solute concentration |
| 244 | Standard state was given as 1 atm and 25°C; standard state uses 1 bar and has no fixed temperature | Question now asks the usual thermochemical-table temperature, 25°C (298 K) |

Q77 remains the only hard wrong key. Q51 and Q244 were conceptual/definition
defects; Q102 was a missing qualifier. No further wrong key was found.
