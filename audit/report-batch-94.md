# Batch 94 — `data/content/gk/eci-state-ec.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **20** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 20 |
| Questions already correct (no change) | 5 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 3 | `answer_en` | Six years or till the age of 65 years, whichever is earlier | Six years or till the age of 65 |
| 3 | `answer_as` | ছয় বছৰ বা 65 বছৰ বয়সলৈ, যিটো আগে হয় | ছয় বছৰ বা 65 বছৰ বয়সলৈ |
| 11 | `answer_as` | ৰাজ্যপাল | ৰাজ্যৰ ৰাজ্যপাল |

## Explanations rewritten

20 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Under which Article of the Constitution is the Elec… | The Election Commission of India is established under Article 324. | Article 324 vests the superintendence, direction and control of elections in an Election Commission, which is why every other pow… |
| 1 | Who appoints the Chief Election Commissioner of Ind… | The Chief Election Commissioner is appointed by the President of India. | The President appoints the Chief Election Commissioner, and the appointment is made on the advice of the Council of Ministers. |
| 2 | What is the composition of the Election Commission … | The Election Commission of India consists of the Chief Election Commissioner and two Election … | The Commission has had three members since 1993, one Chief Election Commissioner and two Election Commissioners, all with equal p… |
| 3 | For how long does the Chief Election Commissioner h… |  |  |
| 5 | Who conducts elections to the office of the Preside… |  |  |
| 6 | Who conducts elections to the Parliament and the St… | The Election Commission of India conducts elections to the Parliament and the State Legislatur… | Lok Sabha, Rajya Sabha and the state assemblies all fall to the national body, while the State Election Commission handles local … |
| 7 | Who is the first Chief Election Commissioner of Ind… | Sukumar Sen was the first Chief Election Commissioner of India. | Sukumar Sen headed the Commission from 1950 to 1958, and he ran the first general election of 1951-52. |
| 8 | When was the Election Commission of India establish… | The Election Commission of India was established on 25 January 1950. | It was set up on 25 January 1950, the day before the Constitution came into force, so that the first election could be organised. |
| 9 | Which day is celebrated as National Voters' Day in … |  |  |
| 10 | Under which Article is the State Election Commissio… | The State Election Commission is established under Article 243K. | Article 243K covers the State Election Commission for panchayats, and Article 243ZA does the same job for municipalities. |
| 11 | Who appoints the State Election Commissioner? | The State Election Commissioner is appointed by the Governor of the state. | The Governor makes the appointment, but the officer can be removed only through the same process used for a High Court judge, so … |
| 12 | What are the elections conducted by the State Elect… | The State Election Commission conducts elections to the Panchayats and Municipalities. | The State Election Commission runs the panchayat and municipal elections, while the national Commission handles Parliament and th… |
| 14 | When was the Electronic Voting Machine (EVM) first … | The EVM was first used experimentally in 1982 and on a large scale from 1999. | It was tried in a by-election in Kerala in 1982, and it was extended nationwide from 1999 onwards. |
| 15 | What is VVPAT? | VVPAT stands for Voter Verifiable Paper Audit Trail, which lets voters verify their vote. | The paper slip printed by the machine lets a voter see that the vote went to the candidate chosen, and it can be counted if a dis… |
| 16 | What is the minimum age of voting in India? | The minimum age of voting in India is 18 years. | The qualifying date is 1 January, and anyone who has reached 18 by then can be enrolled; the roll is revised every year to add ne… |
| 17 | Which Amendment lowered the voting age from 21 to 1… | The 61st Constitutional Amendment Act, 1988 lowered the voting age from 21 to 18 years. | The 61st Amendment Act of 1988 cut the age from 21 to 18, and it came into force in 1989 before the general election of that year. |
| 19 | Who allots election symbols to political parties? | The Election Commission of India allots election symbols to political parties. | Symbols are allotted by the Commission, which also decides which symbols are reserved for recognised parties and which stay free … |
| 22 | Who is responsible for the preparation of electoral… | The Election Commission of India is responsible for the preparation of electoral rolls. | The Commission prepares and revises the electoral rolls, and a voter can be enrolled once the qualifying age is reached. |
| 23 | What is the function of the Election Commission reg… | The Election Commission registers political parties and grants recognition to them. | It registers parties under Section 29A of the Representation of the People Act, and recognition as a state or national party foll… |
| 24 | Who is the Chief Election Commissioner who introduc… | M.S. Gill was the Chief Election Commissioner who introduced the large-scale use of EVMs. | M.S. Gill, who headed the Commission from 1996 to 2001, pushed the machine into nationwide use for the 1999 general election. |

## Verification

```
python3 audit/audit_file.py data/content/gk/eci-state-ec.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
