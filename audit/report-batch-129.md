# Batch 129 — `data/content/gk/legal-officers-attorney-general-advocate-general.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **17** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 17 |
| Questions already correct (no change) | 8 |
| Questions removed | **0** |

## Explanations rewritten

17 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Who is the highest law officer of the Government of… | The Attorney General of India is the highest law officer of the Government of India. | The Attorney General is the first law officer of the Union, and the Constitution puts the office in Article 76 so that the govern… |
| 1 | Under which Article is the office of the Attorney G… | The office of the Attorney General of India is provided under Article 76. | Article 76 provides for a qualified legal officer to be appointed by the President to advise the Government of India, and the art… |
| 2 | Who appoints the Attorney General of India? | The Attorney General of India is appointed by the President. | The President appoints the Attorney General, and in practice the government picks a lawyer whose standing at the bar matches the … |
| 5 | Who is the highest law officer of a state? | The Advocate General is the highest law officer of a state. | The Advocate General is the highest law officer of a state, and the office mirrors the Attorney General at the state level under … |
| 6 | Under which Article is the office of the Advocate G… | The office of the Advocate General of a state is provided under Article 165. | Article 165 provides for an Advocate General for each state, appointed by the Governor, to advise the state government on legal m… |
| 7 | Who appoints the Advocate General of a state? | The Advocate General of a state is appointed by the Governor. | The Governor appoints the Advocate General, and the person must be qualified to be a judge of a High Court. |
| 9 | For how long does the Advocate General hold office? | The Advocate General holds office during the pleasure of the Governor. | The Advocate General holds office during the pleasure of the Governor, so there is no fixed term and the appointment can end at a… |
| 10 | What is the main function of the Attorney General o… | The main function of the Attorney General is to advise the Government of India on legal matter… | The Attorney General advises the Government of India on legal questions, appears for it in the courts and does the other legal du… |
| 11 | What is the main function of the Advocate General o… | The main function of the Advocate General is to advise the state government on legal matters r… | The Advocate General advises the state government, appears for it in the High Court and handles the legal work the Governor gives… |
| 12 | Does the Attorney General have the right to vote in… | The Attorney General has no right to vote in Parliament. | The Attorney General may speak in both Houses and take part in their proceedings, but he has no right to vote, so he cannot decid… |
| 14 | In which courts can the Attorney General of India a… | The Attorney General can appear in all courts of India, including the Supreme Court. | The Attorney General can appear in any court in India, from a district court to the Supreme Court, and he speaks for the Union wh… |
| 15 | Is the Attorney General a member of the Parliament? | The Attorney General is not a member of Parliament, but he has the right to speak in it. | The Attorney General is not a member of Parliament, but he is allowed to attend and speak in either House and in committees where… |
| 16 | What is the difference between the Attorney General… | The Attorney General is the law officer of the Union, while the Advocate General is the law of… | The Attorney General serves the Union and is appointed by the President, while the Advocate General serves a state and is appoint… |
| 19 | Who fixes the remuneration of the Advocate General? | The remuneration of the Advocate General is fixed by the Governor of the state. | The Governor fixes the remuneration of the Advocate General, just as the President fixes that of the Attorney General for the Uni… |
| 21 | Which law officer represents the Union Government i… | The Attorney General of India represents the Union Government in the Supreme Court. | The Attorney General represents the Union Government in the Supreme Court, and he is the officer the court expects to appear when… |
| 22 | Which law officer represents the state government i… | The Advocate General of the state represents the state government in the High Court. | The Advocate General represents the state government in the High Court, and he appears for the state in the cases that touch its … |
| 24 | What is the term of office of the Attorney General … | The Attorney General has no fixed term of office; he holds office during the pleasure of the P… | There is no fixed term for the Attorney General, and he holds office during the pleasure of the President, so he serves until the… |

## Verification

```
python3 audit/audit_file.py data/content/gk/legal-officers-attorney-general-advocate-general.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
