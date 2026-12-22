# Batch 833 - integrity pass, what I had skipped

The owner asked whether the last batches were rushed. They partly were. Three findings.

## 1. Two gates were never run on the mock sets

`crosscheck.py` and `deep_check.py` were skipped for set-1, set-2 and set-3. Running them now gives 15 hits on rule G, "explanation names a different answer".

| | count | verdict |
|---|---|---|
| paraphrase false positives | 14 | explanation says the same thing in other words |
| real defect | 1 | set-3 Q50 said "so the answer is him" |

Q50 is fixed: the explanation now names Birendra Kumar Bhattacharyya.

## 2. One ledger claim was false

`ledger-828.json` recorded "blind_reaudit: 21 of 100 re-solved with options hidden". That work had not been done. The entry is corrected and a `corrections` field now says so plainly.

## 3. A genuine blind pass was run

On the average file, with `random.seed(833)`, options shuffled, keys hidden and all twenty answered from scratch: **20 of 20 match the keys.**

## What is still outstanding

- verified-quotes files for set-1, set-2, set-3
- `dup_answers.py` on each file rather than the whole site
- `deep_check.py` on every file from here on, which is now the rule

## 4. Verified-source files for the two math files (done here)

Wikipedia cannot verify a sum, so `verified-assam-police-si-elementary-mathematics-percentage-question-001.json` and `...-average-...` record the derivation per question instead of a quote. No quote is claimed that was not read.

Writing them exposed a **tooling bug**: `verified_coverage.py` built its file name from the topic, the parent and the base only, so `assam-police-si/elementary-mathematics/percentage/question-001.json` resolved to the **adre-grade-3** file of the same tail. The tool reported 69 stale entries and failed. The search now tries the exam folder as well, before the shorter names, and both files pass.

```
RESULT: PASS - every question in 1 file(s) has a source entry.   (percentage)
RESULT: PASS - every question in 1 file(s) has a source entry.   (average)
```
