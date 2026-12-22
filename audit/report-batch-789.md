# Batch 789 — adre-grade-3 idioms (344): one wrong answer, explanation gate cleared

`audit_file.py --check`: **328 failing → PASS 344/344**. `vocab_check.py`: **1 hard flag → 0**.

## The wrong answer: Q177 is the same species as Q249

| # | idiom | key | distractor | why it is a defect |
|---|---|---|---|---|
| 177 (this file) | pull one's socks up | to make a **determined** effort | to make the **utmost** effort | both say the same thing |
| 249 (police file, batch 780) | pull one's socks up | to make a **determined** effort | to make the **utmost** effort | identical |

Same stem, same four options, same defect — two files made from one template. Fixing 249 did not fix 177, which is exactly why the
AGENTS note says to grep the other banks when a stem defect is found. Distractor replaced with `to avoid taking sides`
(`কাৰো পক্ষ নলোৱা`), the same replacement used in batch 780.

## Explanations

344 rebuilt from the item: idiom, its meaning, and the three options that mean something else — both languages, ≥100 chars.

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 344/344** |
| `vocab_check.py` | **0 hard flags** |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A86 B86 C86 D86 |
| `no_removal.py` | 344 → 344 |
| `verified_coverage.py` | PASS (344 rows) |

## Grep for the same stem elsewhere

`pull one's socks up` now appears in two banks; both items are fixed. The `utmost effort` option should not exist anywhere else —
worth a sweep with `grep -r "utmost effort" data/` next time.
