# Batch 1181 — `data/exams/dhs-dme-technical/technical-science/chemistry/water-solutions/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **30** |
| Questions corrected | **17** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 16 |
| Questions already correct (no change) | 13 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `options_as` | H2O / HO / H2O2 / OH | পানী (H2O) / অসমীয়া: HO / অসমীয়া: H2O2 / অসমীয়া: OH |
| 2 | `options_as` | CaO / CaCl2 / CaCO3 / Ca(OH)2 | অসমীয়া: CaO / অসমীয়া: CaCl2 / কেলচিয়াম কাৰ্বনেট (CaCO3) / কেলচিয়াম হাইড্ৰক্সাইড (Ca(OH)2) |
| 6 | `options_as` | NaCl / CO2 / N2 / ক্লৰিন | ছ'ডিয়াম ক্ল'ৰাইড (NaCl) / অসমীয়া: CO2 / অসমীয়া: N2 / ক্লৰিন |
| 20 | `options_as` | Ca(OH)2 / CaCl2 / CaCO3 / CaO | কেলচিয়াম হাইড্ৰক্সাইড (Ca(OH)2) / অসমীয়া: CaCl2 / কেলচিয়াম কাৰ্বনেট (CaCO3) / অসমীয়া: CaO |

## Explanations rewritten

16 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | The chemical formula of water is? | The chemical formula of water is H2O. | Water holds two hydrogen atoms joined to one oxygen atom, so the formula is H2O, and that ratio fixes its mass of eighteen units.… |
| 1 | Limewater turns milky due to? | Limewater turns milky because of carbon dioxide. | Carbon dioxide passed into limewater gives insoluble calcium carbonate, and that white suspension makes the liquid look milky. Ox… |
| 2 | The chemical formula of limewater is? | The chemical formula of limewater is Ca(OH)2. | Limewater is a clear solution of calcium hydroxide, Ca(OH)2, made by shaking slaked lime with water and filtering. Calcium carbon… |
| 3 | Hardness of water is due to salts of? | Hardness of water is due to salts of calcium and magnesium. | Hardness comes from calcium and magnesium ions dissolved in the water, which is why the same sample is hard everywhere in the dis… |
| 4 | Temporary hardness of water can be removed by? | Temporary hardness of water can be removed by boiling. | Boiling breaks down the bicarbonates of calcium and magnesium into insoluble carbonates, so the temporary hardness settles out. B… |
| 5 | Permanent hardness of water is due to? | Permanent hardness of water is due to chlorides and sulphates of calcium and magnesium. | Sulphates and chlorides of calcium and magnesium do not break down on boiling, so they cause permanent hardness and need ion exch… |
| 6 | Which of the following is used to purify water? | Chlorine is used to purify water. | Chlorine kills the germs in water and is cheap, so it is added at the treatment plant before the water is supplied. Alum only set… |
| 7 | The substance present in larger amount in a solutio… | The substance present in the larger amount in a solution is the solvent. | In a solution the component present in the larger amount is the solvent, and the one dissolved in it is the solute. Water is the … |
| 13 | The substance present in the smaller amount in a so… | The solute is dissolved and is present in the smaller amount, while the solvent is the medium.… | The component present in the smaller amount is the solute and it is the one that dissolves, as salt does in salt water. The solve… |
| 14 | Solubility of most solids in water generally increa… | Most solids dissolve more as the water warms, which is why sugar dissolves faster in hot tea. … | Most solids dissolve more as the water warms because the extra energy breaks the crystal lattice faster than it re-forms. Gases b… |
| 18 | The concentration of a solution expressed as the nu… |  |  |
| 22 | Which of the following is a true solution? | Sugar dissolves to single molecules and the mixture is homogeneous and clear. Milk, fog and pa… | Sugar dissolves completely in water to single molecules, leaving no particles to scatter light, so it is a true solution. Milk wo… |
| 23 | The process of adding chlorine to water is done to | Chlorination disinfects water by killing bacteria and viruses. It does not soften water or add… | Chlorination adds chlorine to kill disease causing bacteria, so the water is safe to drink; it does not soften the water. Check: … |
| 24 | Hard water is unsuitable for washing with soap beca… | Calcium and magnesium ions react with soap to form an insoluble scum, so much soap is wasted b… | Hard water holds calcium and magnesium ions, which react with soap to give an insoluble scum, so much soap is wasted before any l… |
| 25 | Which of the following methods gives distilled wate… |  |  |
| 26 | The solubility of a gas in water usually decreases … | Warm water holds less dissolved gas, which is why warm soda goes flat faster. Raising pressure… | A gas dissolves less as the water warms because the faster molecules escape into the air, which is why warm soda loses its fizz. … |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/technical-science/chemistry/water-solutions/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
