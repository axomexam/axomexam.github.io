# Batch 582 deep scan — `data/content/science/organic-chemistry.json`

250 questions, 8 categories, 1,000 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked numbers,
formulas, stem-key match, second-correct options, qualifiers and parity.

## Categories

| Category | Questions |
|---|---|
| Hydrocarbons | 40 |
| Functional Groups and Nomenclature | 30 |
| Alcohols, Phenols and Ethers | 30 |
| Aldehydes, Ketones and Carboxylic Acids | 30 |
| Amines and Nitrogen Compounds | 25 |
| Polymers | 25 |
| Carbohydrates, Proteins and Fats | 30 |
| Isomerism and Organic Reactions | 40 |

## Pass B defects

| Q | Problem | Fix |
|---|---|---|
| 32 | "Benzene mainly from coal tar" is outdated; modern benzene is mainly petrochemical | Stem now asks the historical first industrial source |
| 84 | Answer "Ether" was printed in "diethyl ether" | Stem now uses ethoxyethane |
| 110 | Answer "Formic acid" was printed in the stem | Stem now uses methanoic and ethanoic acid |
| 137 | Answer "Methylamine" was printed in the stem | Stem now uses methanamine |
| 174 | "First synthetic polymer" overclaims; Bakelite is the first synthetic plastic | Stem now says synthetic plastic |
| 192 | Answer "Glucose" was printed in the stem | Stem now uses aldohexose and disaccharide |
| 193 | Answer "Non-reducing" was printed in the stem | Stem now asks for the nature of sucrose |
| 214 | Definition tautology | Stem now asks for the name of branching isomerism |
| 224 | Glucose has four chiral carbons only in the open-chain form | Open-chain qualifier added |
| 225 | Sixteen stereoisomers assumes four chiral carbons | Open-chain qualifier added |

## Pass A source alignment

Eighteen answers did not appear on the cited page, including formulas for
alkanes, alkenes, alkynes, arenes, cycloalkanes and alcohols, the ethylene
glycol formula, litmus, KMnO4 reagents, hydrogenated oil, oxalic acid, aldol
and Grignard rows. Sources and answer wording were aligned to the exact page.
Sixteen quotes were replaced with exact sentences.

## Language and format

- 52 option sets were glossed in Assamese, mostly formulas, suffixes and numbers.
- All 250 explanations were expanded with a category mechanism sentence.
- The file keeps its HEAD serialization, including no trailing newline.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A63 B63 C62 D62, longest run 4
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
```

Pass B found ten stem/qualifier defects. The second independent scan found no
wrong key; Q32 was the only outdated factual claim and was qualified, not hidden.
