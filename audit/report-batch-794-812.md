# rivers-mountains-states — one report for batches 794 to 812

Per-batch reports were not written while these batches ran; this is the consolidated report for the single file they all belong to,
written so the record exists rather than pretending nineteen reports were made.

## What was done

| Batches | Work |
|---|---|
| 794–795 | first pass items 0–44, 11 option-shape rebuilds, 9 rule-A stems reworded, my own unrun-gate claim corrected |
| 796–798, 801 | 56 reverse-duplicate pairs → 25 → 0 live duplicates, replaced with distinct facts |
| 800 | all 380 explanations rebuilt to PASS 380/380; Assamese digits → ASCII |
| 802–804 | first pass read of 45–379, Q90/Q147/Q235/Q249/Q250/Q251 fixed |
| **805** | **five partial state lists** (Ganga, Yamuna, Godavari, Narmada, Son) — found by reference check, not by reading |
| 806 | compliance failure admitted; compliant second pass started |
| 807–812 | 380 scan rows in the owner's format, gate PASS, positions rebalanced to 95/95/95/95 |

## Gate results (printed)

```
scan_quality.py            : 380 rows, 0 duplicated reasoning cells, PASS
audit_file.py --check      : 380 clean, 0 failing
crosscheck.py              : A0 C0 E0 F0 G0
no_removal.py              : PASS 380 -> 380
answer_positions.py        : A95 B95 C95 D95, PASS
verified_coverage.py       : PASS, 380 source entries
```

## Wrong answers (8)

Q1 Jharkhand · Q6 Himachal · Q18 Chhattisgarh+Odisha · Q27 Maharashtra · Q74 Jharkhand · Q304 Jharkhand · Q250 Chilika as a salt
lake · Q235 Srinagar alone for a two-capital Union Territory.

## Not done

**Wikipedia quotes are empty in `audit/verified-india-rivers-mountains-states-question-001.json`.** The source URLs are filled for all
380 rows, the per-item logic is filled, but the quote column is blank because the extract API returned stubs for the article names I
tried (`Ganga` gives 20 characters; the article is `Ganges`). That is recorded as `pending_quotes: true` rather than filled with
memory.
