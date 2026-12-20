# Batch 615 deep scan — national-affairs/question-002.json

Three questions, list schema. All keys correct; one explanation needed the outlay figure for the year gate.

## Q0 — Estates Management Scheme

- **Stem:** Which scheme of the Department of Posts did the Union Cabinet continue on 25 November 2026 for the 16th Finance Commission cycle with an outlay of Rs 1,491 crore?
- **Key:** The Estates Management Scheme.
- PIB, 25 November 2026: “Cabinet approves continuation of Estates Management Scheme for Department of Posts with an outlay of Rs. 1,491 crore”. The scheme runs with the Postal Operations Scheme; the combined outlay is Rs 2,632 crore.
- **Verdict:** correct.

## Q1 — Capex Support Scheme for critical minerals

- **Stem:** What is the financial outlay of the Capex Support Scheme to Promote Critical Mineral Processing approved by the Union Cabinet?
- **Key:** Rs 2,814 crore over five years (FY 2026-27 to 2030-31).
- PIB, 4 November 2026: the Cabinet approved the scheme with an outlay of Rs 2,814 crore for lithium and nickel processing. It gives a 30 per cent capital subsidy for two lithium (minimum 30 kt each) and two nickel (minimum 50 kt each) plants, capped at Rs 500 crore and Rs 900 crore per beneficiary.
- **Verdict:** key correct. The explanation now repeats Rs 2,814 crore and the five-year window; the old text tripped the year gate because the regex read `814` inside `2,814` but the explanation only had `500` and `900`.

## Q2 — Bhupen Hazarika centenary closing

- **Stem:** Where was the closing ceremony of the birth centenary celebrations of Bharat Ratna Dr Bhupen Hazarika held on 29 November 2026?
- **Key:** In New Delhi.
- PIB and News On AIR, 29 November 2026: the closing ceremony was held in New Delhi; the Prime Minister attended and also delivered the 140th episode of Mann Ki Baat.
- **Verdict:** correct.

## Checks

- Gate: **PASS 3/0** (2 clean, 1 advisory).
- Crosscheck: **A0 C0 E0 F0**.
- No removal: **3 -> 3 PASS**.
- Verified coverage: **PASS, missing=[] extra=[]**.
- Deep check: **0 OK, 0 ANSWER, 3 NOENTRY** (all sources are PIB/news, not Wikipedia).
- Quote check: **0 quoted rows; 0 MISS/ERR**.
- Blind re-audit: **3/3**.
