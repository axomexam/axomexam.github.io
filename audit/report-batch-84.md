# Batch 84 — `data/content/gk/digital-infrastructure-fintech-india.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **7** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 7 |
| Questions already correct (no change) | 28 |
| Questions removed | **0** |

## Explanations rewritten

7 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | When was the Digital India programme launched? | The Digital India programme was launched on 1 July 2015 by the Government of India. | Digital India was launched on 1 July 2015, and it was built around broadband as a utility, mobile as an identity and banking as a… |
| 5 | In which year was UPI launched in India? | UPI was launched on 11 April 2016 by the Reserve Bank of India and NPCI. | UPI went live on 11 April 2016, and it was built by NPCI on top of the IMPS rails that were already running. |
| 16 | When was the Direct Benefit Transfer scheme launche… | The Direct Benefit Transfer scheme was launched on 1 January 2013 by the Government of India. | DBT began on 1 January 2013, and the first schemes moved their payments straight into beneficiary accounts instead of through loc… |
| 20 | Which ministry launched the DigiLocker platform? | The Ministry of Electronics and Information Technology, MeitY, launched the DigiLocker platfor… | DigiLocker was built by MeitY, and it lets a citizen pull a document such as a licence or a mark sheet straight from the issuer. |
| 21 | How many pillars does the Digital India programme h… | The Digital India programme is built on nine pillars of growth areas. | The programme rests on nine pillars, from broadband highways and universal mobile access to e-governance and electronic manufactu… |
| 23 | Which is the nodal agency for cyber security in Ind… | CERT-In under the Ministry of Electronics and Information Technology is the nodal agency for c… | CERT-In is the nodal cyber security agency, and it sits under MeitY and handles incident reporting for the whole country. |
| 27 | Which is the parent company of the fintech Paytm? | Paytm is operated by One97 Communications Ltd, a leading Indian fintech company. | Paytm is run by One97 Communications Ltd, which listed on the stock exchange in 2021 and holds the payments bank licence separate… |

## Verification

```
python3 audit/audit_file.py data/content/gk/digital-infrastructure-fintech-india.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
