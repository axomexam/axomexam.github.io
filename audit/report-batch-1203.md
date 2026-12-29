# Batch 1203 — `data/exams/dhs-dme-technical/technical-science/biology/general-biology/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **34** |
| Questions corrected | **8** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 8 |
| Questions already correct (no change) | 26 |
| Questions removed | **0** |

## Explanations rewritten

8 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which of the following is a primary consumer? | A deer, which eats plants, is a primary consumer. | A primary consumer is the first animal in a food chain, eating plants directly. The deer eats grass, so it sits at that first lev… |
| 1 | The protection and management of natural resources … | The protection and management of natural resources is called conservation. | Conservation means protecting and managing natural resources so that they last. Urbanisation builds cities, pollution spoils air … |
| 2 | The state tree of Assam is? | Hollong is the state tree of Assam. | Hollong, a tall dipterocarp of Assam's forests, is the state tree of Assam. The banyan, the peepal and the mango are well known I… |
| 3 | Meiosis occurs in? | Meiosis occurs in reproductive cells to form gametes. | Meiosis halves the chromosome number while forming gametes, so it happens in the reproductive cells of the gonads. Somatic cells … |
| 4 | Stethoscope is used to? | A stethoscope is used to listen to heart and lung sounds. | A stethoscope carries the sounds of the heart and lungs to the doctor's ears. A thermometer measures temperature, a sphygmomanome… |
| 5 | The scientific name of man is? | The scientific name of man is Homo sapiens. | Modern man is named Homo sapiens, a species name meaning wise man in Latin. Felis domestica is the cat, Homo erectus an extinct h… |
| 6 | The process of taking in oxygen and giving out carb… | Respiration is the process of taking in oxygen and giving out carbon dioxide. | Respiration takes in oxygen and releases carbon dioxide to free energy from food. Photosynthesis does the reverse in plants, tran… |
| 27 | Which of the following is not a characteristic of l… | Growth, reproduction, metabolism and response to stimuli are defining features of life. Crysta… | Response to stimuli, growth and reproduction are features every living organism shows. Crystallisation is not one of them: it is … |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/technical-science/biology/general-biology/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
