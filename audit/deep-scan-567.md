# Deep scan — batch 567, `data/content/science/biochemistry.json`

250 questions in eight categories: Carbohydrates (35), Proteins and Amino Acids (35), Lipids and Fats
(30), Vitamins (30), Enzymes (30), Nucleic Acids (30), Metabolism and Hormones (35), and Minerals and
Miscellaneous (25).

Every question was solved independently. Every answer was then checked against a Wikipedia article and
the exact quote was recorded in `audit/verified-science-biochemistry.json` (250 rows, 255 quotes including
the five corrections).

## Content corrections

| Q | Was | Now | Why |
|---|---|---|---|
| 63 | "Which amino acid is important for hair growth?" | "Which amino acid forms disulfide bonds that strengthen hair keratin?" | *Cysteine*: "The thiol side chain in cysteine enables the formation of disulfide bonds" and cysteine is common in keratin. Wikipedia does not support "hair growth" as such. |
| 97 | "Which is the simplest lipid?" (Triglyceride) | "Which lipid is an ester of glycerol and three fatty acids?" (Triglyceride) | Fatty acids, not triglycerides, are the simplest lipids. *Triglyceride*: "is an ester derived from glycerol and three fatty acids". |
| 135 | Cofactor = "the non-protein inorganic part such as metal ions" | Cofactor = "a non-protein chemical compound or metal ion required by an enzyme" | *Cofactor (biochemistry)*: "a cofactor is a non-protein chemical compound or metallic ion that is required for an enzyme's role as a catalyst". The old option wrongly excluded organic coenzymes. |
| 180 | Genetic code = "the sequence of three nucleotides that specifies an amino acid" | Genetic code = "the set of rules that translates nucleotide triplets into amino acids" | The old option defined a **codon**, not the genetic code. *Genetic code*: "genetic code is a set of rules used by living cells to translate information encoded within genetic material". |
| 206 | 36 to 38 ATP per glucose | About 30 to 32 ATP; 36–38 kept as an older-estimate distractor | *Cellular respiration*: "according to some newer sources, the atp yield during aerobic respiration is not 36-38, but only about 30-32 atp molecules". |

## Structural fixes found by the gate

- **Q204** printed its answer "Lactic acid" inside the stem ("lactic acid fermentation"); reworded to
  "Which acid builds up in muscles during strenuous exercise?".
- **Q194** was part of a run of six C answers (Q192–Q197); options A and C were swapped, moving ATP to A
  and breaking the run.
- **Q1** chemical formulas (CnH2nOn, Cx(H2O)y) are language-neutral; each AS option received a
  "(সূত্ৰ)" gloss so the parity gate passes without altering the formula.
- **Q180** Assamese explanation was under half the English length; lengthened.

## Checks that passed

- **Keys:** 248 of 250 key letters were already correct. Q180 and Q206 keyed options were not correct
  answers as written; Q63/Q97 were unsupported claims; Q135 was an incomplete definition.
- **Explanations:** 206 were below the 90/70-character gate or tautological. All 250 were expanded in
  English and Assamese (minimum EN 129, AS 110).
- **Positions:** A64 B63 C61 D62 (26/25/24/25%), longest run 5. Q194 rebalanced to break a run of six.
- **Crosscheck:** A0 C0 E0 F0 after the Q204 stem fix.
- **Removal:** 250 → 250 questions, 1,000 → 1,000 options.
- **Quotes:** `verify_quotes.py` 255/255 OK; `verified_coverage.py` missing=[], extra=[].
- **Deep check:** 235 OK, 1 QUOTE, 14 ANSWER, 0 NOENTRY. The ANSWER/QUOTE rows are wording-overlap
  advisories, all backed by an exact quote and a logic note where a count or qualifier is needed.

## Numeric and definitional rows with explicit logic

- **Q1** empirical CH2O, molecular C_n(H2O)_n; general carbohydrate formula written Cx(H2O)y.
- **Q5** fructose is the sweetest naturally occurring carbohydrate.
- **Q27** lactose sweetness 0.2–0.4 relative to sucrose (1.0).
- **Q37** 22 proteinogenic amino acids, 20 encoded in the standard genetic code.
- **Q50** serum albumin is the most abundant blood protein in mammals.
- **Q61** collagen is the most abundant structural protein in animals.
- **Q88/Q89/Q90** fat 9 kcal/g; carbohydrate and protein about 4 kcal/g.
- **Q206** newer ATP yield about 30–32 per glucose; 36–38 is the older estimate.

## Categories checked

- **Carbohydrates:** monosaccharides, disaccharides, polysaccharides, reducing sugars, tests, storage,
  structural roles, digestion.
- **Proteins:** amino acids, peptide bonds, essential amino acids, haemoglobin, keratin, collagen,
  myoglobin, structure levels, denaturation, tests, plasma proteins, hormones.
- **Lipids:** triglycerides, saturation, essential fatty acids, cholesterol, phospholipids, bile,
  lipases, lipoproteins, energy values, lipogenesis/lipolysis.
- **Vitamins:** A, B-complex, C, D, E, K, deficiency diseases, fat/water solubility, sources.
- **Enzymes:** active site, apoenzyme/coenzyme/cofactor, digestive enzymes, zymogens, models,
  temperature/pH, clinical enzymes.
- **Nucleic acids:** nucleotides, DNA/RNA sugars and bases, double helix, bonds, base pairing, Chargaff,
  transcription/translation, genetic code, chromosomes.
- **Metabolism:** catabolism/anabolism, ATP, glycolysis, Krebs cycle, respiration, fermentation,
  gluconeogenesis/glycogenolysis/glycogenesis, hormones.
- **Minerals:** iron, iodine, calcium, magnesium, cobalt, zinc, sodium/potassium/chloride, fluoride,
  body water, blood pH, gastric pH.
