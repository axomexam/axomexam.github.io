
## Analysis

### No wrong key — every item checked twice, by the rule and by the tempting misreading

| family | examples | result |
|---|---|---|
| order of operations | 12 + 3×4 − 6÷2 = **21**; 8÷2×3 + 4 = **16**; 36÷6×2 = **12** | the left-to-right misreading (24, 14, 3) is exactly the distractor offered ✔ |
| nested brackets | 15 − [3 + {4 − (6 − 5)}] = **9**; 48÷(2×3) + 4 = **12** | innermost first ✔ |
| fraction add/subtract | 2/3 + 3/4 − 1/6 = 15/12 = **5/4**; 9/10 − 2/5 = **1/2**; 1/4 + 1/5 = **9/20** | common denominators ✔ |
| fraction multiply/divide | 5/6 ÷ 10/9 = **3/4**; 4/5 ÷ 8/15 = **3/2**; 3/4 × 8/9 = **2/3** | reciprocal turned and cancelled ✔ |
| mixed numbers | 2½ + 1¾ = **4¼**; 5 − 2⅓ = **2⅔**; 11/4 − 1½ = **1¼**; 9½ ÷ 3⅙ = **3** | carry and borrow handled ✔ |
| decimals | 0.4×0.02 = **0.008**; 0.125×8 = **1**; 0.75÷0.25 = **3**; 1.2×1.2 − 0.44 = **1** | decimal places counted ✔ |
| powers and roots | √144 + √81 = **21**; 2⁴÷2² = **4**; 5² − 4² = **9** | index subtraction ✔ |
| percentages | 12½% of 96 = **12**; 25% of 80 + 50% of 40 = **40** | ✔ |

### The one real option defect

**Q42** `3/7 × 14/9` = 42/63 = **2/3**, and the options held **14/21**, which *is* 2/3 written large. Two options answered the
question. `14/21` is now `7/9`.

### Assamese

Two stems printed **`sqrt(144)` and `sqrt(1.44)`** in Latin — the parity gate wants `বৰ্গমূল`. Both transliterated, and the letter `x` used as a
multiplication sign in the Assamese became `×`.

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | PASS 64 clean / 0 failing |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A16 B16 C16 D16, longest run 1 |
| `no_removal.py` | 64 → 64 |
| `exp_length.py` | 0 under 35 words |
| `verified_coverage.py` | PASS (64 rows) |
| `deep_check.py` | NOENTRY 64 — correct, computed from the stem |
| `verify_quotes.py` | MISS 0 |
| Assamese Latin / digits | 0 |
| blind re-audit | 64/64 solved first, 21/21 on seed 751 |
