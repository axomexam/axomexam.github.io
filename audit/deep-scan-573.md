# Batch 573 deep scan — `data/content/science/genetics.json`

300 questions, 8 categories, 1,200 options. Every question was solved from the
stem and options before the key was compared with a Wikipedia source. The file
uses the standard `options` / `correct` shape, so `deep_check.py` applies.

## Categories

| Category | Questions |
|---|---|
| Mendelian Genetics | 42 |
| Chromosomes and Genes | 39 |
| DNA and RNA Structure | 36 |
| Gene Expression and Protein Synthesis | 36 |
| Mutations | 36 |
| Genetic Disorders | 35 |
| Biotechnology and Genetic Engineering | 40 |
| Population Genetics and Miscellaneous | 36 |

## Key result

No keyed fact was wrong in the sense of pointing at a false option. Eleven
questions were defective because a second option was also true, a stem was
over-general, a stem printed its answer, or the stem was negative with a
positive answer.

## Content corrections

| Q | Problem | Fix |
|---|---|---|
| 18 | Cross with the recessive parent is both test cross and back cross | Stem now names a homozygous recessive individual; Test cross is unique |
| 28 | Offspring of a cross can be called hybrids or progeny | Stem now asks for the generation; Filial generation is unique |
| 79 | Genome and karyotype both described a complete chromosome set | Stem now asks for the ordered display by size, shape and number |
| 83 | “Each human cell” is false for gametes, which have one sex chromosome | Stem now says somatic cell |
| 110 | Mitochondria also replicate DNA | Stem now asks for the main chromosomal DNA |
| 126 | Mitochondrial DNA is also transcribed | Stem now asks for transcription of nuclear DNA |
| 129 | Mitochondria are also a translation site | Mitochondrial distractor replaced with Golgi apparatus |
| 122 | Stem printed 30 percent as its own answer | Given adenine 26 percent, ask guanine; answer 24 percent |
| 194 | Stem printed “cancer-causing” | Stem now says oncogenes |
| 106 | Negative stem “not found in DNA” | Asks what replaces thymine in RNA |
| 107 | Negative stem “not found in RNA” | Asks what replaces uracil in DNA |
| 2 | Source says seven contrasting characters, not seven pairs | Stem and option aligned to the source |

## Structural and language work

- 300/300 explanations were below the gate and were expanded with a
  category-specific mechanism sentence.
- 300/300 answer fields now equal the keyed option text.
- Assamese transliterations for chromosome symbols and codons: XX/XY/XO,
  47,XYY, 46,XX, 47,XXY, 46,XY, 45,X, AUG/UAA/UGA/UAG, HIV, DNA, RNA, PCR.
- Positions stayed A77 B72 C84 D67 (26/24/28/22%), longest run 4.

## Gates

```
audit_file          PASS 300/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A77 B72 C84 D67, longest run 4
no_removal          PASS 300->300, 1200->1200
verified_coverage   PASS 300/300
verify_quotes       311 OK (300 confirmed + 11 corrected), 0 PART, 0 MISS, 0 ERR
deep_check          300 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no genetics entry
```

The 300 verified rows use 50 Wikipedia articles. No question is parked as
unverified.
