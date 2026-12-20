# Batch 575 deep scan — `data/content/science/industrial-chemistry.json`

250 questions, 8 categories, 1,000 options. Every question was solved from the
stem and options before the key was compared with a Wikipedia source. The file
uses the standard `options` / `correct` shape, so `deep_check.py` applies.

## Categories

| Category | Questions |
|---|---|
| Chemical Processes | 40 |
| Petroleum and Refining | 30 |
| Cement, Glass and Ceramics | 30 |
| Soaps and Detergents | 30 |
| Fertilizers | 30 |
| Plastics, Rubber and Synthetic Fibres | 30 |
| Metallurgy and Alloys | 30 |
| Paper, Sugar and Miscellaneous Industries | 30 |

## Key result

One key was wrong: Q147 keyed (NH4)3PO4 as ammonium phosphate, but the common
fertilizer is diammonium hydrogen phosphate, (NH4)2HPO4. The key moved C to B
and option C became Ca3(PO4)2. Five more questions had a second true option, a
wrong mechanism or a stem leak.

## Content corrections

| Q | Problem | Fix |
|---|---|---|
| 147 | Key C (NH4)3PO4 is not the common ammonium phosphate fertilizer | Key B (NH4)2HPO4; option C now Ca3(PO4)2 |
| 123 | Explanation said the hydrophobic part remains ionised | Answer now says no insoluble scum with Ca/Mg ions |
| 87 | Copper oxide can also colour glass, so two options were true | Copper oxide replaced by lead oxide |
| 121 | Amylases are also added to detergents, so two options were true | Stem now names protein and fat stains |
| 115 | Non-ionic detergents described as esters of alcohols | Option now says ethoxylated alcohols |
| 169 | Stem contained polystyrene, printing the answer Styrene | Stem now uses PS |

## Source-wording alignments

Nineteen answers were reworded to the exact formula, unit or definition used by
the cited page: Q2, Q4, Q14, Q29, Q31, Q43, Q109, Q111, Q113, Q118, Q128, Q150,
Q151, Q160, Q168, Q186, Q205, Q228, Q244 and Q247. These are not new facts; they
make the answer text verifiable against the source.

## Structural and language work

- 250/250 explanations were below the gate and were expanded with a
  category-specific mechanism sentence.
- 193 Assamese answer fields and 4 English answer fields were aligned to the
  keyed option.
- Assamese transliterations: HCl, NaOH, CaO, KCl, ZnS, CuO, ZnO, NaCl, KOH.
- Positions stayed A73 B60 C54 D63 (29/24/22/25%), longest run 4.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A73 B60 C54 D63, longest run 4
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no industrial-chemistry entry
```

The 250 verified rows use 61 Wikipedia articles. No question is parked as
unverified.


## Second pass (same batch)

A second full pass found four more problems that the first pass had accepted:

| Q | Problem | Fix |
|---|---|---|
| 232 | Option said saccharin is about 550 times sweeter; Wikipedia says about 500 times | Option now About 500 times |
| 29 | Bleaching powder is a mixture, so asking for one chemical formula was ambiguous | Stem asks for the main active ingredient; answer Calcium hypochlorite |
| 69 | Stem said heavy oils are heated under pressure, which describes thermal cracking, but the key was Catalytic cracking | Stem now says a catalyst is used |
| 205 | Bauxite is a mixture, so it has no single chemical formula | Stem asks for gibbsite, Al(OH)3 |

After these fixes: 7 factual wrong, 1 wrong figure, 1 wrong key, 37 structural
fixes, 10 defects total. All gates still pass.
