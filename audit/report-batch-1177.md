# Batch 1177 — `data/exams/dhs-dme-technical/technical-science/chemistry/fuels-combustion/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **30** |
| Questions corrected | **16** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 15 |
| Questions already correct (no change) | 14 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 24 | `options_as` | গোবৰ পিঠা / LPG / জুইকাঠ / কয়লা | গোবৰ পিঠা / যৌগ: LPG / জুইকাঠ / কয়লা |

## Explanations rewritten

15 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which of the following is a fossil fuel? | Coal is a fossil fuel formed from the remains of ancient plants. | Coal formed from buried plant matter over millions of years, so it is a fossil fuel, while wood, biogas and hydrogen are not mine… |
| 1 | The process of burning a substance in the presence … | Combustion is the burning of a substance in oxygen with the release of heat and light. | Burning needs oxygen and gives out heat and light, and that chemical change is called combustion. Rusting also uses oxygen but is… |
| 2 | Which of the following is considered the cleanest f… | Hydrogen is considered the cleanest fuel because it burns to form only water. | Hydrogen burns to water only, so it leaves no carbon dioxide, ash or sulphur, and that makes it the cleanest fuel. Coal leaves as… |
| 3 | The calorific value of a fuel is usually expressed … | The calorific value of a fuel is expressed in kilojoules per kilogram (kJ/kg). | Calorific value is the heat set free by burning unit mass of a fuel, so it is quoted in kilojoules per kilogram. Litres would mea… |
| 4 | Which solid residue is left behind after the destru… | Coke is the solid residue left after the destructive distillation of coal. | Destructive distillation heats coal without air and drives off the volatile matter, leaving coke as the porous carbon residue. Co… |
| 5 | Which petroleum product is used in making candles? | Paraffin wax obtained from petroleum is used in making candles. | Paraffin wax is the petroleum fraction of higher boiling point that is hard at room temperature, so it is used to make candles. P… |
| 6 | The gas that supports combustion is? | Oxygen is the gas that supports combustion. | Oxygen makes up about a fifth of air and combines with the fuel, so combustion cannot continue without it. Nitrogen is present bu… |
| 7 | The main constituent of natural gas is? | The main constituent of natural gas is methane. | Natural gas is mostly methane, CH4, which burns with a clean blue flame and gives more heat per gram than coal. Butane belongs to… |
| 8 | LPG mainly contains? | LPG mainly contains butane and propane. | LPG is a mixture of propane and butane liquefied under pressure, and these gases turn liquid at modest pressure, which makes cyli… |
| 9 | The chemical used as a refrigerant in older refrige… | Freon (CFC) was used as a refrigerant in older refrigerators. | Freon, a chlorofluorocarbon, was the refrigerant in older refrigerators, but it damages the ozone layer and has been replaced. Am… |
| 10 | Petroleum is a mixture of? | Petroleum is a mixture of hydrocarbons. | Petroleum is a mixture of many hydrocarbons of different chain lengths, and that is why it can be separated into fractions by boi… |
| 11 | The process of separating petroleum into fractions … | The process of separating petroleum into fractions is called fractional distillation. | Fractional distillation separates petroleum because each hydrocarbon boils at its own temperature, so lighter fractions come off … |
| 12 | CNG stands for? | CNG stands for Compressed Natural Gas. | CNG is compressed natural gas, natural gas stored at high pressure, and it is mostly methane. LPG would be liquefied under pressu… |
| 18 | The fraction of petroleum used as fuel for jet airc… |  |  |
| 27 | The residue left after the destructive distillation… |  |  |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/technical-science/chemistry/fuels-combustion/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
