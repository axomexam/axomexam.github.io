# Batch 95 — `data/content/gk/emergency-provisions.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **10** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 10 |
| Questions already correct (no change) | 15 |
| Questions removed | **0** |

## Explanations rewritten

10 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Under which Article can the National Emergency be d… | The National Emergency is proclaimed under Article 352 of the Constitution. | Article 352 lets the President proclaim a National Emergency when the security of India is threatened by war, external aggression… |
| 1 | Who declares the National Emergency? | The National Emergency is declared by the President of India. | The President issues the proclamation on the written advice of the Cabinet, which the 44th Amendment made mandatory so that a Pri… |
| 2 | On what grounds can the National Emergency be procl… | Article 352 allows a National Emergency on grounds of war, external aggression or armed rebell… | The grounds are war, external aggression and armed rebellion. The 44th Constitution Amendment Act of 1978 replaced the older word… |
| 3 | Who must approve the proclamation of National Emerg… | The proclamation must be approved by both Houses of Parliament within one month. | The proclamation must be approved by both Houses within one month, and after that it stays in force for six months at a time as l… |
| 6 | Under which Article can the President impose Presid… | President's Rule in a state is imposed under Article 356. | Article 356 allows President's Rule when the state government cannot run the state in line with the Constitution, and the Governo… |
| 7 | On what ground is President's Rule imposed in a sta… | President's Rule is imposed when the constitutional machinery of a state fails. | The Governor reports that the state cannot be governed under the Constitution, and on that report the President takes over the st… |
| 9 | Who approves the proclamation of President's Rule? | The proclamation of President's Rule is approved by both Houses of Parliament. | Both Houses must approve it within two months, and each approval lasts six months, so the state can stay under President's Rule o… |
| 10 | Under which Article can the Financial Emergency be … | The Financial Emergency is proclaimed under Article 360. | Article 360 covers a threat to the financial stability or credit of India, and it gives the Union power to direct state finances,… |
| 12 | Who proclaims the Financial Emergency? | The Financial Emergency is proclaimed by the President of India. | The President issues the Financial Emergency proclamation himself, and afterwards he can direct a state to follow the financial r… |
| 13 | How many times has the National Emergency been decl… | India has declared a National Emergency three times — in 1962, 1971 and 1975. | India has proclaimed a National Emergency three times, in 1962 during the China war, in 1971 during the Pakistan war and in 1975 … |

## Verification

```
python3 audit/audit_file.py data/content/gk/emergency-provisions.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
