# Batch 74 — `data/content/gk/commercial-banking-npa-inclusion.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **9** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 9 |
| Questions already correct (no change) | 26 |
| Questions removed | **0** |

## Explanations rewritten

9 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | When was the first round of nationalization of 14 m… | The first round of nationalisation of 14 major commercial banks was carried out on 19 July 196… | The ordinance came on 19 July 1969 and covered the fourteen banks with deposits above fifty crore rupees, which between them held… |
| 2 | How many banks were nationalized in the second roun… | Six banks were nationalised in the second round in 1980. | The second round in 1980 took over six more banks with deposits above two hundred crore rupees, which is a smaller number than th… |
| 3 | What was the total number of banks nationalized in … | Fourteen banks were nationalised in 1969. | Fourteen banks were taken over in the first round, and the list was drawn by deposit size rather than by region or ownership. |
| 6 | What is a Non-Performing Asset (NPA)? | An NPA is a loan or advance whose interest or principal instalment remains overdue for a perio… | A loan turns non-performing once the interest or the instalment is overdue for more than ninety days, because that is when the ba… |
| 7 | After how many days of overdue does a loan become a… | A loan becomes an NPA if the interest or principal remains overdue for more than 90 days. | Ninety days is the line because a borrower who has missed a full quarter of payments is no longer merely late, and the bank must … |
| 14 | What is the minimum CRAR required for Indian banks … | The minimum Capital to Risk-Weighted Assets Ratio, CRAR, required for Indian banks is 9 percen… | Indian banks must hold nine per cent CRAR, one percentage point above the Basel minimum of eight, and the extra point is a buffer… |
| 17 | What is the slogan of the Pradhan Mantri Jan Dhan Y… | The slogan of the Pradhan Mantri Jan Dhan Yojana is Mera Khata, Bhagya Vidhata. | The slogan is Mera Khata, Bhagya Vidhata, my account, my fortune, and it was used to sell the idea that a bank account is the fir… |
| 26 | Under which Act were the Regional Rural Banks (RRBs… | Regional Rural Banks were established under the Regional Rural Banks Act, 1976. | The Regional Rural Banks Act of 1976 gave the RRBs their legal base, and the first one had already opened in 1975 at Prathama Ban… |
| 34 | What is the maximum amount of deposit a payment ban… | A payment bank can accept deposits up to 2 lakh rupees from an individual customer. | A payment bank may hold up to two lakh rupees per customer, raised from one lakh in 2021, and the cap is what keeps it a payments… |

## Verification

```
python3 audit/audit_file.py data/content/gk/commercial-banking-npa-inclusion.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
