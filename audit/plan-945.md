# Batch 945 work order — remaining rows

Goal: 355/355 explanations aligned to the real stems, every key sourced, then all gates.

## Rules that burned us
1. Never write an explanation before reading that row's real stem (`audit/stems945.txt`).
2. `audit_file.py --check` does NOT check facts. Alignment is checked by `audit/align945.py`;
   facts by `audit/verified-adre-grade-4-...-assamese-literature-question-001.json`.
3. Write modules with a python heredoc + `repr()`, never `printf` with quotes.

## Order
| step | rows | command |
|---|---|---|
| 1 | 250-259 |  sed -n '251,260p' audit/stems945.txt |
| 2 | 260-269 |  sed -n '261,270p' audit/stems945.txt |
| 3 | 270-279 |  sed -n '271,280p' audit/stems945.txt |
| 4 | 280-289 |  sed -n '281,290p' audit/stems945.txt |
| 5 | 290-299 |  sed -n '291,300p' audit/stems945.txt |
| 6 | 300-309 |  sed -n '301,310p' audit/stems945.txt |
| 7 | 310-319 |  sed -n '311,320p' audit/stems945.txt |
| 8 | 320-329 |  sed -n '321,330p' audit/stems945.txt |
| 9 | 330-339 |  sed -n '331,340p' audit/stems945.txt |
| 10 | 340-349 |  sed -n '341,350p' audit/stems945.txt |
| 11 | 350-354 |  sed -n '351,355p' audit/stems945.txt |
| 12 | 9, 63, 64 | alignment flagged, re-read and fix |
| 13 | closers | 17 short-AS rows in part D -> audit/extra945d.py |
| 14 | apply |  python3 audit/fix945.py |
| 15 | gates |  audit_file --check / crosscheck / answer_positions / no_removal / verified_coverage |
| 16 | close |  report.py, close_945.py, ledger-945.json, deep-scan-945.md, AGENTS row, batch_summary |

Each group: write to `audit/facts945d.py` (merged dict), then `python3 audit/align945.py` must fall by 10.

## Verified file
One row per question: `{q, answer, rule, source:{title,url,quote}, verdict}`.
Use `audit/wp.py "<article>" --grep <term>` for the quote; if a page does not state it,
`verdict: confirmed_by_rule` + `note`. Never invent a quote (R55).
