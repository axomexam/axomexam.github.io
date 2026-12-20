# Deep scan — batch 568, `data/content/science/botany.json`

300 questions in eight categories: Plant Classification and Morphology (40), Plant Anatomy and Tissues
(35), Photosynthesis (40), Plant Respiration and Nutrition (35), Plant Reproduction (40), Plant Hormones
and Growth (35), Medicinal Plants and Economic Botany (40), and Plant Diseases and Miscellaneous (35).

Every question was solved independently. Every answer was then checked against a Wikipedia article and
the exact quote was recorded in `audit/verified-science-botany.json` (300 rows, 314 quotes including the
14 corrections).

## Content corrections

| Q | Was | Now | Why |
|---|---|---|---|
| 26 | Cycas as the living-fossil gymnosperm | Ginkgo | *Ginkgo biloba*: "it is one of the best-known examples of a living fossil". The *Cycas* article does not use the label. |
| 29 | Phanerogams = "seed-bearing flowering plants" | "Seed-bearing plants (gymnosperms and angiosperms)" | *Phanerogam*: "is any plant that produces seeds … including the flowering plants and the gymnosperms". Gymnosperms are not flowering. |
| 80 | General equation = 6CO2 + 12H2O → C6H12O6 + 6O2 + 6H2O | 6CO2 + 6H2O → C6H12O6 + 6O2 | The simplified general equation is the net equation; the 12-water form is the complete equation. |
| 96 | CO2 = about 0.03% (300 ppm) | About 0.04% (about 430 ppm) | *Carbon dioxide in Earth's atmosphere*: "in 2026, the concentration … reached 432 ppm or 0.0432%". |
| 105 | "First sugar produced in photosynthesis" = glucose | "Main carbohydrate product … used for energy" = glucose | The first stable Calvin-cycle product is 3-PGA; glucose is the main sugar product. |
| 120 | Respiration equation with 38 ATP | … + energy (about 30-32 ATP) | *Cellular respiration*: newer sources give about 30-32 ATP, not 38. |
| 125 | 36 to 38 ATP molecules | About 30 to 32 ATP molecules | Same source; 36-38 is the older textbook estimate. |
| 158 | Cross-pollination to "another flower" | To a flower of "another plant" | *Pollination*: "another plant of the same species"; another flower on the same plant is not cross-pollination. |
| 217 | Thermoperiodism | Thigmotropism | No Wikipedia article supports thermoperiodism; *Thigmotropism* is a verifiable growth response. Key C→B. |
| 255 | "Queen of spices" label | Cardamom from dried green seed pods of Elettaria | The label is not on Wikipedia; the seed-pod fact is. |
| 257 | "Wonder drug tree" label | Neem used in traditional Indian medicine for centuries | The label is not on Wikipedia; the traditional-medicine fact is. |
| 264 | "King of Bitters" label | Kalmegh contains andrographolide | The label is not on Wikipedia; andrographolide is. |
| 266 | Fungus Phytophthora infestans | Oomycete (water mould) Phytophthora infestans | *Phytophthora infestans*: "is an oomycete or water mold", not a true fungus. |
| 283 | Tea rust caused by Hemileia | Coffee rust caused by Hemileia | *Hemileia vastatrix* causes coffee rust, not tea rust. |

## Structural fixes found by the gate

- **198 AS and 2 EN answer fields** did not match the keyed option text; all were aligned to the option.
- **Q1/Q143/Q200** chemical formulas and acronyms (NADPH, DNA, ATP, IAA, ABA) needed Assamese glosses.
- **Q96** Assamese explanation used Assamese digits; replaced with ASCII.
- **Q255** stem originally contained the answer "Cardamom"; reworded to "Elettaria".

## Checks that passed

- **Keys:** 286 of 300 questions had a correct key; the 14 corrections are listed above.
- **Explanations:** 260 were below the 90/70-character gate or tautological. All 300 were expanded in
  English and Assamese (minimum EN 148, AS 114).
- **Positions:** A66 B74 C86 D74 (22/25/29/25%), longest run 5.
- **Crosscheck:** A0 C0 E0 F0 after the Q255 stem fix.
- **Removal:** 300 → 300 questions, 1,200 → 1,200 options.
- **Quotes:** `verify_quotes.py` 314/314 OK; `verified_coverage.py` missing=[], extra=[].
- **Deep check:** 264 OK, 0 QUOTE, 36 ANSWER, 0 NOENTRY. The ANSWER rows are wording-overlap
  advisories, all backed by an exact quote and a logic note where needed.

## Numeric and definitional rows with explicit logic

- **Q26** Ginkgo is the documented living fossil; Cycas is ancient but the source does not use the label.
- **Q29** phanerogams include gymnosperms and angiosperms.
- **Q80** simplified equation 6CO2 + 6H2O → C6H12O6 + 6O2.
- **Q96** 432 ppm = 0.0432% ≈ 0.04%.
- **Q105** first stable Calvin product is 3-PGA; glucose is the main sugar.
- **Q120/Q125** newer ATP yield about 30-32 per glucose.
- **Q158** cross-pollination is to another plant.
- **Q217** thigmotropism is a directional response to touch.
- **Q266** Phytophthora is an oomycete.
- **Q283** Hemileia causes coffee rust.

## Categories checked

- **Classification and morphology:** algae, bryophytes, pteridophytes, gymnosperms, angiosperms, roots,
  stems, leaves, buds, inflorescence, venation, phyllotaxy.
- **Anatomy:** meristems, cambium, xylem, phloem, epidermis, cortex, endodermis, pericycle, stomata,
  trichomes, parenchyma/collenchyma/sclerenchyma, vascular bundles, periderm, heartwood/sapwood.
- **Photosynthesis:** chloroplast, pigments, light/dark reactions, photolysis, C3/C4/CAM, RuBisCO,
  PEP carboxylase, Kranz anatomy, compensation point, photorespiration.
- **Respiration and nutrition:** glycolysis, Krebs cycle, ETC, ATP yield, RQ, stomata/lenticels,
  macronutrients, nitrogen fixation, mycorrhiza, lichens, nitrification/denitrification, parasitism.
- **Reproduction:** flower parts, pollination, double fertilization, seed and fruit, germination,
  apomixis, polyembryony, vegetative propagation, alternation of generations.
- **Hormones and growth:** auxin, gibberellin, cytokinin, ABA, ethylene, tropisms, nastic movements,
  vernalization, photoperiodism, senescence, abscission.
- **Economic botany:** quinine, digitalis, morphine, reserpine, atropine, taxol, gums, fibres, tea,
  coffee, rubber, spices, cereals, medicinal plants.
- **Plant diseases:** late blight, rusts, smuts, mildews, canker, blight, mosaic virus, Panama disease,
  chlorosis, Khaira, tundu, crown gall, biological control.
