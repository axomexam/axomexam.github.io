# Batch 1175 — `data/exams/dhs-dme-technical/technical-science/chemistry/chemical-reactions/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **30** |
| Questions corrected | **18** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 18 |
| Questions already correct (no change) | 12 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `options_as` | NaOH / NaCl / HCl / H2SO4 | ছ'ডিয়াম হাইড্ৰক্সাইড (NaOH) / ছ'ডিয়াম ক্ল'ৰাইড (NaCl) / হাইড্ৰ'ক্ল'ৰিক এচিড (HCl) / ছালফিউৰিক এচিড (H2SO4) |
| 11 | `options_as` | FeO / FeCl3 / FeSO4 / Fe2O3·xH2O | আয়ৰন(II) অক্সাইড (FeO) / আয়ৰন(III) ক্ল'ৰাইড (FeCl3) / আয়ৰন(II) ছালফেট (FeSO4) / হাইড্ৰেটেড আয়ৰন(III) অক্স… |

## Explanations rewritten

18 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | The process of rusting of iron is an example of? | Rusting of iron is an example of oxidation. | Iron takes oxygen and water and forms hydrated iron oxide, so it loses electrons, which makes rusting an oxidation. A mere physic… |
| 1 | Soap is prepared by the reaction of fat with? | Soap is prepared by the reaction of fat with sodium hydroxide (NaOH). | Soap forms when a fat or oil is boiled with sodium hydroxide, which breaks the ester links and gives soap and glycerol. Using an … |
| 2 | The catalyst used in Haber process is? | Iron acts as the catalyst in the Haber process. | The Haber process joins nitrogen and hydrogen over finely divided iron, which brings the gases together without being consumed. A… |
| 3 | Which of the following is an exothermic process? | Burning of coal is an exothermic process as it releases heat. | Burning coal gives out heat to the surroundings, so the products carry less energy than the reactants and the process is exotherm… |
| 4 | A reaction in which heat is absorbed is called? | A reaction in which heat is absorbed is called an endothermic reaction. | A reaction that takes heat from its surroundings so that the mixture cools is endothermic, as in the decomposition of calcium car… |
| 5 | The law of conservation of mass was given by? | The law of conservation of mass was given by Lavoisier. | Lavoisier weighed the reactants and products and showed the total mass stays the same, which is the law of conservation of mass. … |
| 6 | Boyle's law relates? | Boyle's law relates pressure and volume at constant temperature. | Boyle's law states that at a fixed temperature the pressure of a gas varies inversely with its volume, so their product is consta… |
| 7 | Charles's law relates? | Charles's law relates volume and temperature at constant pressure. | Charles's law states that at constant pressure the volume of a gas grows in direct proportion to its absolute temperature. Pressu… |
| 8 | A catalyst? | A catalyst increases the rate of a reaction without being consumed. | A catalyst gives the reaction a lower energy path, so more collisions succeed and the rate rises, yet the catalyst is recovered u… |
| 9 | Oxidation is? | Oxidation is loss of electrons or gain of oxygen. | Oxidation means losing electrons, and in terms of oxygen it means gaining oxygen; both descriptions fit the same change. Gaining … |
| 10 | Reduction is? | Reduction is gain of electrons. | Reduction is the gain of electrons by a species, which lowers its oxidation number, as when copper ions become copper metal. Losi… |
| 11 | The chemical formula of rust is mainly? | Rust is mainly hydrated iron(III) oxide, Fe2O3.xH2O. | Rust is hydrated iron oxide with the formula Fe2O3·xH2O, the water of hydration being variable. Iron sulphide or carbonate would … |
| 12 | Which of the following is a physical change? | Melting of ice is a physical change. | Melting ice only changes the state of water; the molecules stay H2O, so the change is physical and can be reversed by freezing. B… |
| 13 | Which of the following is a chemical change? | Burning of magnesium is a chemical change. | Burning magnesium gives a white ash of magnesium oxide, a new substance with new properties, so the change is chemical. Cutting o… |
| 14 | In the reaction zinc plus copper sulphate giving zi… | Zinc loses electrons to become zinc ion, and loss of electrons is oxidation. Copper gains them… | Zinc loses two electrons to copper ions and becomes Zn2+, so zinc is the one oxidised and copper is reduced. Calling copper oxidi… |
| 24 | Which of the following is a redox reaction? | Zinc is oxidised and hydrogen ions are reduced to hydrogen gas, so electrons move. Neutralisat… | Zinc with dilute acid gives hydrogen gas, and the zinc is oxidised while the hydrogen ions are reduced, so this is a redox reacti… |
| 27 | In an exothermic reaction the temperature of the su… | An exothermic reaction releases heat to the surroundings, so the mixture and its container war… | An exothermic reaction releases heat, so the surroundings warm up and their temperature rises. It is the reactants, not the surro… |
| 29 | The substance that speeds up a reaction but is not … | A catalyst is recovered chemically unchanged at the end. An inhibitor does the opposite and sl… | A substance that speeds up a reaction and comes out chemically unchanged is a catalyst, as iron does in the Haber process. A reac… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/technical-science/chemistry/chemical-reactions/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
