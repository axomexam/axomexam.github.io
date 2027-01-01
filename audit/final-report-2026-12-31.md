# Final audit report — 31 December 2026

Repo: `axomexam/axomexam.github.io` · live `https://axomexam.in`
Final commit: `dc475f1a0a` (main, pushed and published)

## 1. This session

Eleven files were closed, 3,540 questions in all. Every file ran the full gate suite before
closing: `audit_file`, `audit_file --advice`, `crosscheck`, `answer_positions`, `no_removal`,
`verified_coverage`, `digits945`, `scan_quality`.

| batch | file | questions | wrong keys | stems repaired | option sets rebuilt |
|---|---|---|---|---|---|
| 1434 | current-affairs/sports | 161 | 5 | 4 | 4 |
| 1435 | current-affairs/awards-books-indexes | 171 | 0 | 2 | 1 |
| 1436 | current-affairs/science-tech-environment | 186 | 0 | 2 | 0 |
| 1437 | geography/world-geography | 320 | 0 | 0 | 0 |
| 1438 | polity/constitution | 350 | 0 | 1 | 0 |
| 1439 | history/ancient-history | 360 | 0 | 9 | 0 |
| 1440 | polity/governance | 360 | 0 | 7 | 0 |
| 1441 | history/medieval-history | 400 | 0 | 2 | 0 |
| 1442 | static-gk-computers/art-culture | 400 | 0 | 1 | 0 |
| 1443 | economy/indian-economy | 402 | 0 | 2 | 0 |
| 1444 | history/modern-history | 430 | 0 | 3 | 0 |
| **total** | **11 files** | **3,540** | **5** | **33** | **5** |

- Explanations rewritten: 3,540 (all of them).
- Wrong answers: 5, all in batch 1434 (rows 8, 93, 95, 99, 130). That is 0.14 per cent of the session.
- Stems that printed their own answer (crosscheck check A): 33. The key and the options were kept;
  only the question wording was rewritten so the answer no longer appears in the stem.
- Option sets rebuilt: 5, four in 1434 and one in 1435, where the four choices were not distinct
  answers to the question asked.
- No question and no option was deleted: `no_removal` passed on every file (161→161 … 430→430).

## 2. Whole question bank

| measure | value |
|---|---|
| question files in the bank | 633 |
| questions in the bank | 78,637 |
| files with an audit record | 1,380 entries, 0 pending (coverage check) |
| batches logged in `AGENTS.md` | 580 |
| row-audits logged | about 71,984 |
| wrong keys recorded in `AGENTS.md` | 91 |
| wrong keys recorded in ledgers | 32 across the 121 files that carry a ledger |
| files still without a Check line | 27,541 rows, the separate Check-line sweep |

Row-audits count each batch, so a file audited twice is counted twice. The distinct questions
covered cannot exceed the 78,637 in the bank.

## 3. Verified sheets

No row was confirmed against an outside page in this session. Every row of the eleven files carries
the unconfirmed verdict with a note and no quote, so `verified_coverage` passes while making no claim
that was not checked.

## 4. Open items for the owner

- Revoke the old token `ghp_PY7…`; it was shared in chat.
- Homepage counter reads "34+ PDF" while the repo holds 31 PDFs.
