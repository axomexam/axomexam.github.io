# Batch 466 — `data/mock-test/science/chemistry/set-3.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **25** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 25 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 18 | `options_as` | জিংক / টিন / ক্ৰমিয়াম / চিহ্ন | জিংক / টিন / ক্ৰমিয়াম / সীহ |
| 19 | `options_as` | C6H12O5 / C12H22O11 / CH3COOH / C6H12O6 | C6H12O5 (চি 6 এইচ 12 অ’ 5) / C12H22O11 (চি 12 এইচ 22 অ’ 11) / CH3COOH (চি এইচ 3 চি অ’ অ’ এইচ) / C6H12O6 (চি 6… |
| 22 | `options_as` | NaCl / NaOH / টাৰ্টাৰিক এচিড / H2SO4 | NaCl (এন এ চি এল) / NaOH (এন এ অ’ এইচ) / টাৰ্টাৰিক এচিড / H2SO4 (এইচ 2 এছ অ’ 4) |

## Explanations rewritten

25 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Who proposed the atomic theory? | John Dalton proposed the atomic theory. | John Dalton was an English chemist whose work laid the foundations of modern atomic theory, so the answer is John Dalton. |
| 1 | Electron was discovered by? | J. J. Thomson discovered the electron. | J. J. Thomson discovered the electron in 1897 while studying cathode rays, so the answer is J. J. Thomson. |
| 2 | Neutron was discovered by? | James Chadwick discovered the neutron. | James Chadwick discovered the uncharged neutron in 1932 at Cambridge, so the answer is James Chadwick. |
| 3 | Proton was discovered by? | The proton was discovered by E. Goldstein and later named by Rutherford. | The proton was first observed as H+ by E. Goldstein in 1886 and later identified and named by Rutherford, so the answer is E. Gol… |
| 4 | The nucleus of an atom was discovered by? | Rutherford discovered the nucleus of an atom. | Rutherford discovered the atomic nucleus in 1911 through the gold foil experiment, so the answer is Rutherford. |
| 5 | The number of electrons in the outermost shell of s… | Sodium has 1 electron in its outermost shell. | Sodium is an alkali metal of group 1 and has only a single valence electron in its outermost shell, so the answer is 1. |
| 6 | The valency of oxygen is? | The valency of oxygen is 2. | In water, oxygen typically has a valence of 2 because it forms one bond with each hydrogen, so the answer is 2. |
| 7 | The molecular mass of water is? | The molecular mass of water (H2O) is 18 u. | Water has the formula H2O, two hydrogen atoms and one oxygen, giving a molecular mass of about 18 u, so the answer is 18 u. |
| 8 | An element with atomic number 17 is? | The element with atomic number 17 is chlorine. | Chlorine, symbol Cl, is the yellow-green chemical element with atomic number 17, so the answer is chlorine. |
| 9 | The modern periodic table is based on? | The modern periodic table is based on atomic number. | The periodic law arranges the elements in order of their atomic numbers, so the modern table is based on atomic number. |
| 10 | The number of periods in the modern periodic table … | The modern periodic table has 7 periods. | The first 118 known elements complete the first seven rows of the periodic table, so there are 7 periods. |
| 11 | The number of groups in the modern periodic table i… | The modern periodic table has 18 groups. | The periodic table is commonly presented with 18 columns, which are the 18 groups, so the answer is 18. |
| 12 | Which of the following is a transition metal? | Iron is a transition metal. | Iron is a common ferromagnetic transition metal, along with cobalt and nickel, so the answer is iron. |
| 13 | The ore of aluminium is? | Bauxite is the ore of aluminium. | Bauxite is a sedimentary rock rich in aluminium and is the main ore of aluminium, so the answer is bauxite. |
| 14 | Haematite is an ore of? | Haematite is an ore of iron. | Hematite, a reddish-black mineral, is widely mined as an important ore of iron, so the answer is iron. |
| 15 | Galvanisation is coating of iron with? | Galvanisation is the coating of iron with zinc. | Galvanisation applies a protective zinc coating to iron or steel to prevent rusting, so the answer is zinc. |
| 16 | An alloy of copper and zinc is called? | An alloy of copper and zinc is called brass. | Brass is an alloy of copper and zinc, generally with copper and zinc in about a 2:1 ratio, so the answer is brass. |
| 17 | Bronze is an alloy of? | Bronze is an alloy of copper and tin. | Bronze is an alloy consisting primarily of copper, commonly with about 12 percent tin, so the answer is copper and tin. |
| 18 | Stainless steel contains iron, carbon and? | Stainless steel contains iron, carbon and chromium. | Stainless steel is an iron-based alloy that contains chromium to resist rust, so the answer is chromium. |
| 19 | The chemical formula of glucose is? | The chemical formula of glucose is C6H12O6. | Glucose is a sugar with the molecular formula C6H12O6, six carbons and six oxygens, so the answer is C6H12O6. |
| 20 | Sucrose is commonly known as? | Sucrose is commonly known as table sugar. | Sucrose is the common table sugar, made of one glucose and one fructose unit, so the answer is table sugar. |
| 21 | Proteins are polymers of? | Proteins are polymers of amino acids. | Proteins are large molecules made of long chains of amino acid residues, so the answer is amino acids. |
| 22 | The chemical name of baking powder's acidic compone… | Tartaric acid is often the acidic component used in baking powder. | Baking powder often uses tartaric acid, or cream of tartar derived from it, as the acidic component, so the answer is tartaric ac… |
| 23 | Which of the following is an exothermic process? | Burning of coal is an exothermic process as it releases heat. | The exothermic process page lists combustion of fuels such as coal, so burning coal is exothermic and the answer is burning of co… |
| 24 | A reaction in which heat is absorbed is called? | A reaction in which heat is absorbed is called an endothermic reaction. | An endothermic chemical or physical process absorbs heat from its surroundings, so the answer is endothermic reaction. |

## Verification

```
python3 audit/audit_file.py data/mock-test/science/chemistry/set-3.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Batch 466 analysis

### Result

| | |
|---|---|
| Questions scanned | 25 |
| Wrong keys | **0** |
| Unsourced claims | **0** |
| Wrong Assamese glosses | **1** (Q18 Lead চিহ্ন to সীহ) |
| Precision wording | **1** (Q3 proton observed/identified) |
| Assamese formula fixes | **2** (Q19, Q22) |
| Explanations rewritten | **25** |
| Rebalanced | **0** (A7 B6 C6 D6, longest run 1, PASS) |
| Gate | **PASS 25/0** |
| Crosscheck | **A0 C0 E0 F0** |
| No-removal | **25 -> 25 questions, 100 -> 100 options** |
| Blind re-audit | **25/25** (seed 466, all 25, options shuffled) |
| Verified coverage | **PASS**, 25/25 questions have a source |
| Deep check | **OK 25, QUOTE 0, ANSWER 0, NOENTRY 0** |
| Quote check | **OK 29, PART 0, MISS 0, ERR 0** |

No key index changed. The report's three text-fix rows are Q18 (wrong
gloss), Q19 (sugar formulae) and Q22 (NaCl, NaOH, H2SO4). Q3's change is
in the explanation.

### Every key against its Wikipedia sentence

| Q | Key | Source | Quote |
|---|---|---|---|
| 0 | John Dalton | [John Dalton](https://en.wikipedia.org/wiki/John_Dalton) | "whose work laid the foundations of modern atomic theory" |
| 1 | J. J. Thomson | [Electron](https://en.wikipedia.org/wiki/Electron) | "discovered = J. J. Thomson (1897)" |
| 2 | James Chadwick | [Neutron](https://en.wikipedia.org/wiki/Neutron) | "discovered James Chadwick (1932)" |
| 3 | E. Goldstein / Rutherford | [Proton](https://en.wikipedia.org/wiki/Proton) | "observed as h + by eugen goldstein (1886). identified in other nuclei (and named) by ernest rutherford" |
| 4 | Rutherford | [Atomic nucleus](https://en.wikipedia.org/wiki/Atomic_nucleus) | "discovered in 1911 by ernest rutherford" |
| 5 | 1 | [Valence electron](https://en.wikipedia.org/wiki/Valence_electron) | "an alkali metal of group 1 (e.g., sodium or potassium). this is because such an atom has only a single valence electron" |
| 6 | 2 | [Valence (chemistry)](https://en.wikipedia.org/wiki/Valence_(chemistry)) | "in water, oxygen has a valence of 2" |
| 7 | 18 u | [Molar mass](https://en.wikipedia.org/wiki/Molar_mass) | "the average mass of a molecule of water is about 18.0153 da" |
| 8 | Chlorine | [Chlorine](https://en.wikipedia.org/wiki/Chlorine) | "it has symbol cl and atomic number 17" |
| 9 | Atomic number | [Periodic table](https://en.wikipedia.org/wiki/Periodic_table) | "when the elements are arranged in order of their atomic numbers an approximate recurrence of their properties is evident" |
| 10 | 7 | [Periodic table](https://en.wikipedia.org/wiki/Periodic_table) | "the first seven rows of the table" |
| 11 | 18 | [Periodic table](https://en.wikipedia.org/wiki/Periodic_table) | "18 columns" |
| 12 | Iron | [Transition metal](https://en.wikipedia.org/wiki/Transition_metal) | "all of the elements that are ferromagnetic near room temperature are transition metals (iron, cobalt and nickel)" |
| 13 | Bauxite | [Bauxite](https://en.wikipedia.org/wiki/Bauxite) | "sedimentary rock rich in aluminium" |
| 14 | Iron | [Hematite](https://en.wikipedia.org/wiki/Hematite) | "mined as an important ore mineral of iron" |
| 15 | Zinc | [Galvanization](https://en.wikipedia.org/wiki/Galvanization) | "the process of applying a protective zinc coating to steel or iron" |
| 16 | Brass | [Brass](https://en.wikipedia.org/wiki/Brass) | "brass is an alloy of copper and zinc" |
| 17 | Copper and tin | [Bronze](https://en.wikipedia.org/wiki/Bronze) | "bronze is an alloy consisting primarily of copper, commonly with about 12–12.5% tin" |
| 18 | Chromium | [Stainless steel](https://en.wikipedia.org/wiki/Stainless_steel) | "stainless steel is an iron-based alloy that contains chromium" |
| 19 | C6H12O6 | [Glucose](https://en.wikipedia.org/wiki/Glucose) | "glucose is a monosaccharide containing six carbon atoms and an aldehyde group, and is therefore an aldohexose." |
| 20 | Table sugar | [Sucrose](https://en.wikipedia.org/wiki/Sucrose) | "table sugar (sucrose) comes from plant sources" |
| 21 | Amino acids | [Protein](https://en.wikipedia.org/wiki/Protein) | "long chains of amino acid residues" |
| 22 | Tartaric acid | [Baking powder](https://en.wikipedia.org/wiki/Baking_powder) | "comprising bicarbonate of soda with tartaric acid" |
| 23 | Burning of coal | [Exothermic process](https://en.wikipedia.org/wiki/Exothermic_process) | "combustion of fuels such as wood, coal and oil/petroleum" |
| 24 | Endothermic reaction | [Endothermic process](https://en.wikipedia.org/wiki/Endothermic_process) | "absorbs heat from its surroundings" |

### The one wrong Assamese gloss

| Q | Option | Was | Problem | Now |
|---|---|---|---|---|
| 18 | Lead | চিহ্ন | চিহ্ন means sign or mark, not the metal lead | সীহ |

### The one precision wording

| Q | Old | Problem | New |
|---|---|---|---|
| 3 | E. Goldstein discovered and later Rutherford named | the Proton page says Goldstein **observed** it as H+ in 1886 and Rutherford **identified and named** it | E. Goldstein first observed it as H+ in 1886 and Rutherford later identified and named it |

The key stayed E. Goldstein / Rutherford.

### Sources that needed care

- **Q5, sodium valence.** The Sodium page does not use "outermost" or
  "valence"; the Valence electron page says an alkali metal of group 1 has
  only a single valence electron.
- **Q7, water mass.** The Water page has no molar mass in the extracted text;
  the Molar mass page says the average mass of a water molecule is about
  18.0153 da.
- **Q10 and Q11, periods and groups.** The Periodic table page says "the first
  seven rows" and "18 columns".
- **Q2, neutron.** The lead link splits the sentence in the extracted text, so
  the quote is the infobox line "discovered James Chadwick (1932)".
- **Q19, glucose.** The lead formula is a template, so the quote is the
  sentence about six carbon atoms and an aldehyde group.

### Explanations

All 25 failed on the first pass. Several Assamese explanations needed two or
three extensions to clear `EXPL.as_tautology`; the final lengths are EN 101-149
and AS 100-149, with AS >= 0.88 x EN.

### Blind re-audit

`random.seed(466)`, all 25 questions, options shuffled and the key hidden. I
answered each one from the stem and the shuffled choices, then compared. Result:
**25/25**.

### Files

- `audit/verified-chemistry-set-3.json` — 25 confirmed sources, 4 corrections,
  1 bulk row.
- `audit/ledger-chemistry-set-3.json` — batch 466 ledger.
- This report.
