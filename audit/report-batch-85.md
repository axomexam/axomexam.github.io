# Batch 85 — `data/content/gk/directive-principles-fundamental-duties.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **21** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 21 |
| Questions already correct (no change) | 4 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 5 | `answer_en` | Socialist, Gandhian and Liberal-Intellectual principles | Socialist, Gandhian and Liberal-Intellectual |
| 5 | `answer_as` | সমাজবাদী, গান্ধীবাদী আৰু উদাৰ-বুদ্ধিবাদী নীতি | সমাজবাদী, গান্ধীবাদী আৰু উদাৰ-বুদ্ধিবাদী |

## Explanations rewritten

21 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | In which Part of the Constitution are the Directive… | The Directive Principles of State Policy are contained in Part IV, Articles 36 to 51. | The Directive Principles sit in Part IV, from Article 36 to Article 51, and they set out what the State should aim at rather than… |
| 1 | From the Constitution of which country were the DPS… | The DPSP were borrowed from the Constitution of Ireland. | The idea was borrowed from the Irish Constitution, which itself took it from the Spanish, so the Directive Principles have a Euro… |
| 2 | Are the DPSP enforceable in a court of law? | The DPSP are non-justiciable and cannot be enforced by courts. | They are non-justiciable, which means a citizen cannot go to court to force the State to carry them out, though courts can use th… |
| 4 | By what name are the DPSP often called? | The DPSP are often called an 'instrument of instructions' or a cheque payable at the convenien… | They are called an instrument of instructions because they read like a set of directions handed to the government of the day. |
| 5 | How are the DPSP classified? | The DPSP are classified into Socialist, Gandhian and Liberal-Intellectual principles. | They are grouped three ways, socialist principles such as Articles 38 and 39, Gandhian ones such as 40 and 47, and liberal ones s… |
| 6 | Which Article deals with the welfare state and a ju… | Article 38 deals with the welfare state and a just social order. | Article 38 asks the State to promote the welfare of the people and to reduce inequalities of income, status and opportunity. |
| 7 | Which Article provides for 'equal pay for equal wor… | Article 39 provides for 'equal pay for equal work' for both men and women. | Article 39 lists several goals, and clause (d) is the one that directs the State towards equal pay for equal work for men and wom… |
| 8 | Which Article provides for free legal aid to the po… | Article 39A provides for free legal aid to the poor. | Article 39A was inserted by the 42nd Amendment in 1976, and it directs the State to give free legal aid so that poverty does not … |
| 9 | Which Article provides for the organisation of vill… | Article 40, a Gandhian principle, provides for the organisation of village panchayats. | Article 40 directs the State to organise village panchayats, and this is the constitutional root of the Panchayati Raj system. |
| 10 | Which Article deals with securing a living wage for… | Article 43 deals with securing a living wage for workers. | Article 43 asks for a living wage, decent conditions of work and social security for workers, going beyond a bare minimum wage. |
| 11 | Which Article provides for the participation of wor… | Article 43A provides for the participation of workers in the management of industries. | Article 43A was added by the 42nd Amendment, and it directs the State to secure the participation of workers in the management of… |
| 12 | Which Article deals with the Uniform Civil Code? | Article 44 deals with the Uniform Civil Code. | Article 44 asks the State to secure a uniform civil code across the country, and it remains the most debated of the Directive Pri… |
| 14 | Which Article promotes the educational and economic… | Article 46 promotes the educational and economic interests of the SCs, STs and weaker sections. | Article 46 directs the State to promote the educational and economic interests of the Scheduled Castes, Scheduled Tribes and the … |
| 15 | Which Article provides for the prohibition of intox… | Article 47 provides for the prohibition of intoxicating drinks and drugs injurious to health. | Article 47 puts prohibition of intoxicating drinks and drugs on the State, and links it to public health and nutrition. |
| 16 | Which Article provides for the prohibition of the s… | Article 48 provides for the prohibition of the slaughter of cows and improvement of animal hus… | Article 48 covers agriculture and animal husbandry, and it asks for the prohibition of cow, calf and other milch cattle slaughter. |
| 17 | Which Article deals with the protection and improve… | Article 48A, added by the 42nd Amendment, deals with the protection and improvement of the env… | Article 48A was added by the 42nd Amendment, and it directs the State to protect and improve the environment, forests and wildlif… |
| 18 | Which Article provides for the separation of the ju… | Article 50 provides for the separation of the judiciary from the executive. | Article 50 asks for the separation of the judiciary from the executive in the public services of the State. |
| 19 | Which Article promotes international peace and secu… | Article 51 promotes international peace and security. | Article 51 directs the State to promote international peace and security, and to respect international law and treaty obligations. |
| 21 | By which Constitutional Amendment Act were the Fund… | The Fundamental Duties were added by the 42nd Constitutional Amendment Act, 1976. | The 42nd Amendment Act of 1976 added Part IVA, and this is the amendment that also wrote socialist and secular into the Preamble. |
| 22 | On whose recommendation were the Fundamental Duties… | The Fundamental Duties were added on the recommendation of the Swaran Singh Committee. | The Swaran Singh Committee recommended the duties, and the government accepted the advice and wrote them into the 42nd Amendment … |
| 23 | In which Part and Article are the Fundamental Dutie… | The Fundamental Duties are contained in Part IVA, Article 51A. | The Fundamental Duties are in Part IVA under Article 51A, and they are addressed to citizens rather than to the State. |

## Verification

```
python3 audit/audit_file.py data/content/gk/directive-principles-fundamental-duties.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
