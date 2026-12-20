# Batch 602 deep scan — economy-banking/question-001.json

200 questions, all list-schema (no options). Every question was read; the high-risk
current-affairs rows were checked by name and date.

## Wrong keys (5)

| Q | Old key | New key | Source |
|---|---|---|---|
| 0 | Shaktikanta Das | Sanjay Malhotra | Google News, 17-19 Dec 2026: "RBI Governor Sanjay Malhotra." |
| 47 | ₹11.11 lakh crore (3.4% of GDP) | ₹12.22 lakh crore (FY 2026-27) | Indian Express, 2 Feb 2026: FY27 capex target Rs 12.22 lakh crore. |
| 48 | ₹7 lakh (₹7.75 lakh with standard deduction) | ₹12 lakh (₹12.75 lakh for salaried) | Budget 2025 Section 87A rebate; Upstox, 22 Jun 2026. |
| 65 | Madhabi Puri Buch | Tuhin Kanta Pandey | ANI, 8 Dec 2026: "SEBI Chairman Tuhin Kanta Pandey." |
| 99 | Fifth Largest Economy | Sixth Largest Economy | Fortune India, 11 Aug 2026: GDP $3.92 trillion in FY26, sixth position. |

## Stale explanation (1)

- **Q83:** the answer **Manila, Philippines** was correct, but the explanation named
  **Masatsugu Asakawa** as ADB President. Masato Kanda took over in February 2025 and began
  a new term in November 2026. The answer was left unchanged; the explanation was corrected.

## Structural defect (1)

- **Q129:** the stem called revenue deficit a "daily administrative deficit incurred for
  capital expenditure without creating assets." Revenue deficit is revenue expenditure minus
  revenue receipts. The stem now asks for that gap, and the key **Revenue Deficit** follows.

## Other repairs

- **Q124:** added Article 267 to the explanation so the answer's "267" is not read as a year;
  the ₹30,000 crore limit is unchanged.
- **Q168:** added 1956 to the explanation so the 245 insurers do not trigger a false year
  conflict with the 1 September 1956 answer.
- **114 explanations** rewritten or extended: 47 gate failures, 90 advisories, plus the
  key-fix rows. Every one now names the answer and clears the length floors.

## Checks

- Gate: **PASS 200/0**.
- Crosscheck: **A0 C0 E0 F0**.
- No removal: **200 -> 200 PASS**.
- Verified coverage: **PASS, missing=[] extra=[]**.
- Deep check: **78 OK, 0 ANSWER, 122 NOENTRY** (news/numeric rows).
- Quote check: **0 OK, 0 MISS** (no invented quotes for news rows).
- Blind sample: 20 questions drawn with `random.seed(602)`, all 20 keys matched the source.

## Not changed

- Q49 keeps "Below 4.5%" because the FY26 target was 4.4%, which is below the ceiling; the
  explanation now states 4.4% explicitly.
- Q75 Ajay Banga, Q76 Kristalina Georgieva, Q77 Gita Gopinath and Q81 Dilma Rousseff remain
  current as of December 2026.
