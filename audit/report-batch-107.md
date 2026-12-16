# Batch 107 — `data/content/gk/green-revolution-msp-pds-subsidies.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **15** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 15 |
| Questions already correct (no change) | 20 |
| Questions removed | **0** |

## Explanations rewritten

15 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | In which decade did the Green Revolution take place… | The Green Revolution in India took place mainly in the late 1960s. | The new wheat and rice varieties came in from the mid 1960s, and the programme is dated from 1966, when the high-yielding seeds w… |
| 1 | Who is known as the father of the Green Revolution? | Norman Borlaug, an American agronomist, is known as the father of the Green Revolution. | Borlaug bred the dwarf wheat varieties at CIMMYT in Mexico, and that work is what the Green Revolution carried into Asia. |
| 2 | Who is called the father of the Green Revolution in… | Dr. M.S. Swaminathan is called the father of the Green Revolution in India. | Swaminathan led the Indian side, brought the Mexican wheat lines into the country and coordinated the trials with the state agric… |
| 3 | Which varieties of seeds were the main instrument o… | High Yielding Variety, HYV, seeds were the main instrument of the Green Revolution. | The high yielding varieties were short, stiff-stemmed plants that could carry heavy grain without falling over when given fertili… |
| 4 | Norman Borlaug was awarded the Nobel Peace Prize in… | Norman Borlaug was awarded the Nobel Peace Prize in 1970 for his contributions to the Green Re… | Borlaug received the 1970 Nobel Peace Prize for the wheat work, and the citation tied the award to feeding a hungry world. |
| 5 | Which two states were the primary beneficiaries of … | Punjab and Haryana were the primary beneficiaries of the Green Revolution in India. | Punjab and Haryana had assured canal and tubewell irrigation and flat land, so they took to the new seeds first and gave the larg… |
| 9 | Which agency is responsible for procuring food grai… | The Food Corporation of India, FCI, along with state agencies, procures food grains at MSP. | The Food Corporation of India buys at MSP and moves the grain to the states, and state agencies such as Markfed and Punjab Agro a… |
| 10 | On whose recommendation is the MSP fixed by the gov… | MSP is fixed on the recommendation of the Commission for Agricultural Costs and Prices, CACP. | The Commission for Agricultural Costs and Prices works out the cost of cultivation and recommends the price, and the Cabinet Comm… |
| 14 | The stock of food grains maintained by the governme… | The stock of food grains maintained by the government for emergency needs is called the buffer… | The buffer stock is the grain the state holds beyond the working stock, and it is released in a shortage and rebuilt in a good ha… |
| 15 | In which year was the Food Corporation of India (FC… | The Food Corporation of India was established in 1965. | The Food Corporation of India was founded on 14 January 1965, and its first job was to hold the grain that the new varieties were… |
| 18 | What is the subsidised issue price of wheat under t… | Under the NFSA 2013, the issue price of wheat is 2 rupees per kg. | A priority household pays two rupees a kilogram for wheat under the Act, which is far below what the same grain costs the Food Co… |
| 19 | What is the subsidised issue price of rice under th… | Under the NFSA 2013, the issue price of rice is 3 rupees per kg. | Rice is issued at three rupees a kilogram to priority households, and the gap between that and the procurement cost is the food s… |
| 20 | Which of the following is a major subsidy given by … | Fertiliser subsidy, food subsidy, power subsidy and irrigation subsidy are major subsidies pro… | Food, fertiliser and petroleum make up the bulk of the subsidy bill, and power and irrigation are given through the states rather… |
| 23 | In which year was the PM-KISAN scheme launched? | The PM-KISAN scheme was launched in February 2019. | The scheme was announced on 1 February 2019 in the interim budget, and the first instalments went out soon after, so the launch i… |
| 29 | Which of the following is the largest component of … | The difference between the MSP or cost of procurement and the subsidised issue price under the… | The food subsidy is the gap between the economic cost of the grain and the central issue price, multiplied by the quantity lifted… |

## Verification

```
python3 audit/audit_file.py data/content/gk/green-revolution-msp-pds-subsidies.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
