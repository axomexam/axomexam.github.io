# Batch 189 — `data/content/gk/rbi-monetary-policy.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **14** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 14 |
| Questions already correct (no change) | 21 |
| Questions removed | **0** |

## Explanations rewritten

14 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | When was the Reserve Bank of India (RBI) establishe… | The Reserve Bank of India was established on 1 April 1935 under the Reserve Bank of India Act,… | The Reserve Bank opened on 1 April 1935 under the RBI Act of 1934, with its central office in Calcutta, which moved to Bombay in … |
| 1 | Under which Act was the RBI established? | The RBI was established under the Reserve Bank of India Act, 1934. | The Reserve Bank of India Act was passed in 1934 and the bank began work the next year, which is why the Act and the opening year… |
| 2 | When was the RBI nationalized? | The RBI was nationalized on 1 January 1949, when its ownership passed to the Government of Ind… | Nationalisation came on 1 January 1949, when the state took over the private shareholders, barely two years after independence. |
| 3 | Who was the first Governor of the RBI? | Sir Osborne Smith, 1935-37, was the first Governor of the RBI. | Sir Osborne Smith, an Australian banker, was the first Governor and served from 1935 to 1937, before Indian independence. |
| 4 | Who was the first Indian Governor of the RBI? | C. D. Deshmukh, 1943-49, was the first Indian Governor of the RBI. | C.D. Deshmukh was the first Indian to hold the post, from 1943 to 1949, and he later became Finance Minister of India. |
| 5 | Who is the present Governor of the RBI (as of 2026)? | Sanjay Malhotra is the present Governor of the RBI, having taken charge in December 2024. | Sanjay Malhotra took charge in December 2024, after Shaktikanta Das, and holds the office through 2026 unless extended. |
| 8 | What is CRR (Cash Reserve Ratio)? | CRR is the percentage of a bank's total deposits that must be kept with the RBI in the form of… | CRR money sits with the RBI and earns no interest, so raising it takes lendable cash out of the system without touching the polic… |
| 14 | Who is the Chairperson of the Monetary Policy Commi… | The Governor of the RBI is the ex-officio Chairperson of the Monetary Policy Committee. | The Governor chairs the committee, and in a tie the Governor has the casting vote, so the chair is not a mere formality. |
| 16 | Which committee recommended the adoption of flexibl… | The Urjit Patel Committee, 2014, recommended the adoption of flexible inflation targeting for … | The Urjit Patel Committee reported in 2014 and proposed a CPI target with a band, which the government and the RBI signed in 2015… |
| 18 | What is M1 in the measurement of money supply? | M1, the narrow money, is the sum of currency with the public and demand deposits held with ban… | M1 is the narrowest measure that counts as money for spending: notes, coins and current account balances that can be drawn at onc… |
| 20 | Which measure of money supply is called aggregate m… | M3 is called aggregate monetary resources. | M3 is called aggregate monetary resources because it is the widest measure the RBI watches when it talks of money supply. |
| 21 | What is M0 or reserve money? | M0 or reserve money is the sum of currency in circulation and the deposits of banks and others… | M0, or reserve money, is currency in circulation plus bankers' deposits with the RBI, the base on which bank credit is built. |
| 31 | Which Act governs the regulation of commercial bank… | Commercial banks in India are regulated by the RBI under the Banking Regulation Act, 1949. | Commercial banks are regulated under the Banking Regulation Act of 1949, while the RBI Act of 1934 sets up the central bank itsel… |
| 32 | Who appoints the Governor of the RBI? | The Governor of the RBI is appointed by the Government of India. | The Governor is appointed by the central government through the Appointments Committee of the Cabinet, for a term of up to five y… |

## Verification

```
python3 audit/audit_file.py data/content/gk/rbi-monetary-policy.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
