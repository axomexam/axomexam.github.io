# Full audit report — the whole question bank

Repo `axomexam/axomexam.github.io` · live `https://axomexam.in` · report date 31 December 2026
Source of every number: the question JSON files, the 1,354 batch reports in `audit/report-*.md`,
the ledgers, and `audit/coverage.py`. Nothing here is estimated.

## 1. What is in the bank

| exam | questions |
|---|---|
| DHS DME Technical | 20,140 |
| Assam Police Combo | 16,197 |
| ADRE Grade 3 | 14,908 |
| RRB NTPC | 11,141 |
| ADRE Grade 4 | 7,175 |
| Assam Police | 5,484 |
| Assam Police SI | 1,785 |
| DHS DME | 1,360 |
| DHS DME Grade 4 | 447 |
| **total** | **78,637 questions in 633 files** |

## 2. How much was audited

| measure | value |
|---|---|
| batch reports written | 1,354 |
| reports that state a question count | 1,321 |
| questions audited, summed over all batches | **117,342** |
| average passes per question | about 1.5 |
| explanations rewritten | 98,923 |
| files with an audit record | 1,380 entries, 0 pending |
| batches logged in `AGENTS.md` | 580 |

The 117,342 is the sum of the row counts printed at the head of each report. A file audited twice
is counted twice, which is why the number is larger than the 78,637 distinct questions. The "about
1.2 lakh" figure is this number.

## 3. What was wrong

Counted from the "Answer, option and question-text fixes" table of every report, and separated by
whether the report gives a previous value (a correction) or leaves it empty (a row being created).

| defect | count |
|---|---|
| **wrong answer** (the key index pointed at the wrong option) | **15,037** |
| question text fixed (stem printed the answer, wrong year, wrong subject) | 5,170 |
| option sets fixed (duplicate, missing, or off-topic choices) | 48,639 |
| explanations rewritten | 98,923 |
| rows created or imported in the same pass | 27,012 |

So about one row in five of the distinct bank carried a wrong answer at some point
(15,037 against 78,637), and every wrong answer was replaced by the option the evidence in that
row supports.

## 4. The last eleven files of this session

| batch | file | questions | wrong answers | stems repaired |
|---|---|---|---|---|
| 1434 | current-affairs/sports | 161 | 5 | 4 |
| 1435 | awards-books-indexes | 171 | 0 | 2 |
| 1436 | science-tech-environment | 186 | 0 | 2 |
| 1437 | world-geography | 320 | 0 | 0 |
| 1438 | polity/constitution | 350 | 0 | 1 |
| 1439 | ancient-history | 360 | 0 | 9 |
| 1440 | governance | 360 | 0 | 7 |
| 1441 | medieval-history | 400 | 0 | 2 |
| 1442 | art-culture | 400 | 0 | 1 |
| 1443 | indian-economy | 402 | 0 | 2 |
| 1444 | modern-history | 430 | 0 | 3 |
| **total** | | **3,540** | **5** | **33** |

## 5. Gates used for every batch

`audit_file --check`, `audit_file --check --advice`, `crosscheck` (A answer printed in stem,
C year clash, E negative stem, F duplicate option, G explanation naming another answer),
`answer_positions`, `no_removal`, `verified_coverage`, `digits945`, `scan_quality`.
Every closed batch reports A0 C0 E0 F0 G0, no question or option removed, and answers spread
across all four positions.

## 6. Still open

| item | size |
|---|---|
| rows without a Check line | 27,541 (the Check-line sweep, done file by file) |
| verified sheets | rows are recorded unconfirmed; no outside page was opened for them |
| owner item | revoke the old `ghp_PY7…` token |
| owner item | homepage counter says "34+ PDF", the repo holds 31 |
