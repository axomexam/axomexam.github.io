# Batch 1422 — national-international-news (151 q): BLOCKED, not closed

File: `data/exams/rrb-ntpc/general-awareness/current-affairs/national-international-news/question-001.json`

No ledger is written for this file, so `coverage.py` still counts it as pending. That is deliberate.

## Why it cannot be closed today

The bank is almost entirely **2026 current affairs**: state and national elections of 2026, the 2026 Iran war,
the 2026 Nobel Prizes, appointments and disasters of 2026. Checking those needs a dated source, and the web
search tool in this session returned `432 — plan usage limit exceeded`, so no source could be consulted.

Writing 151 explanations that assert those facts as checked would be fabrication, not audit. The batch stays open.

## What was fixed anyway (defects visible inside the file)

Five rows asked the same question twice; the second of each pair was rebuilt on a fact that does not depend on
the 2026 record:

| rows | was | now |
|---|---|---|
| 40 / 90 | both asked which country left OPEC in May 2026 (UAE) | row 90 asks which country joined BRICS in January 2025 (Indonesia) |
| 25 / 114 | both asked which country adopted the euro on 1 January 2026 (Bulgaria) | row 114 asks which country banned under-16 social media from December 2025 (Australia) |
| 39 / 89 | both asked about the April 2026 Hungarian election and Péter Magyar | row 89 asks who won the 2025 Polish presidential election (Karol Nawrocki) |
| 50 / 124 | both asked where the 2026 Commonwealth Games were held (Glasgow) | row 124 asks which country hosted the 2025 SEA Games (Thailand) |
| 52 / 141 | both asked which city hosted the 2026 Youth Olympics (Dakar) | row 141 asks where the 2025 FIFA Club World Cup final was played (New Jersey) |

Two further defects were found and **left for the source**, because repairing them needs a fact:

- **row 77** — "Which Indian city hosted the 2025 Men's FIH Hockey Junior World Cup?" is answered **"Lakhwani"**,
  which is not a city. The 2025 men's Junior World Cup was not held in India, so either the venue or the country
  in the stem is wrong.
- **row 103** — the stem asks for "majorities in both the ..." while the answer is a single chamber, "Senate".

## Rows that can be checked without the 2026 record (28)

0, 1, 5, 7, 12, 13, 14, 15, 24, 25, 27, 29, 30, 31, 32, 33, 43, 44, 49, 50, 51, 52, 75, 76, 85, 94, 100,
and the five rebuilt rows 89, 90, 114, 124, 141.

## What is needed to finish

A dated source for the 2026 items — a monthly current-affairs compendium, a news archive export, or access to a
working search tool. With that, the same method as batch 1421 applies: check each row against the record, replace
any row that cannot be supported with a checkable fact, then write the explanations.
