# Batch 576 deep scan — `data/content/science/inorganic-chemistry.json`

250 questions, 8 categories, 1,000 options. This batch followed the mandatory
two-pass rule: Pass A solved every question with the key hidden and checked it
against a Wikipedia sentence; Pass B re-read the finished file for numbers,
mixtures, stem-key match, second-correct options, qualifiers and parity.

## Categories

| Category | Questions |
|---|---|
| Periodic Table and Periodicity | 40 |
| s-Block Elements | 35 |
| p-Block Elements | 35 |
| Metals, Ores and Metallurgy | 35 |
| d-Block (Transition) Elements | 30 |
| Coordination Compounds | 25 |
| Hydrogen and Water | 25 |
| Chemical Bonding and Miscellaneous | 25 |

## Pass B content defects

| Q | Problem | Fix |
|---|---|---|
| 32 | Option said 7 metalloids including polonium; the source says six commonly recognised | Option now lists six; polonium is only sometimes added |
| 37 | "Smallest atomic size" is ambiguous between hydrogen and helium | Stem now asks for the smallest atomic number (hydrogen, 1) |
| 45 | Caesium melts at 28.5 C, so "liquid at room temperature" was too strong | Stem now says at or near room temperature |
| 100 | Radon is rarer than xenon but radioactive | Stem now asks for the rarest stable noble gas |
| 130 | Osmium and ruthenium reach +8, above manganese +7 | Stem now says among these elements |
| 200 | Bauxite is a mixture, so it has no single formula | Stem asks for gibbsite, Al(OH)3; key D to C |
| 160 | "Tetrammine" was misspelled | "Tetraamminecopper(II) ion" |
| 9 | Periods 6 and 7 both have 32 slots | Stem now says 32 naturally occurring elements |
| 136 | "Metal of the future" is an unsupported popular label | Stem now uses high strength-to-weight ratio and corrosion resistance |
| 213 | "Chief ore of magnesium" ignored dolomite | Stem now asks which ore is mainly magnesium carbonate |

## Pass A source alignment

Nineteen answers were reworded to the formula, name or sentence used by the
cited page: Q18, Q51, Q129, Q140, Q155, Q157, Q197, Q199, Q204, Q207, Q209,
Q210, Q214, Q219, Q222, Q224, Q234, Q236 and Q247. Examples: washing soda became
"sodium carbonate decahydrate", SnO2 became "Tin(IV) oxide", MgCO3 became
"Magnesium carbonate", Na3AlF6 became "Sodium hexafluoroaluminate", and slag
became "A by-product of smelting".

## Structural and language work

- All 250 explanations were below the gate and were expanded with a category
  mechanism sentence.
- 61 answer fields were aligned to the keyed option.
- Bare numeric, formula, configuration and hybridisation options got Assamese
  glosses (সংখ্যা, ৰাসায়নিক সূত্ৰ, ইলেক্ট্ৰন বিন্যাস, সংকৰণ).
- Positions: A57 B74 C64 D55 (23/30/26/22%), longest run 5, PASS.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A57 B74 C64 D55, longest run 5
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no inorganic-chemistry entry
```

Pass A found 19 source-wording mismatches. Pass B found 10 content/spelling
defects in two independent scans. No question is parked as unverified.
