# Deep scan 590 — Assam history sample (Assam Police)

File: `data/exams/assam-police/assam-history-geography-culture.json`
Questions: 1. Schema: `type: qa`, `questions[]` with `question_en/as`, `answer_en/as`, `explanation_en/as`; no options.

| Q | Key | Source and quote | Verdict |
|---|---|---|---|
| 0 | Sukapha | *Sukapha*: "reached Namrup (in the Brahmaputra Valley) in December 1228 ... the year he reached Namrup is considered as the year the Ahom kingdom was established." | Answer correct. Explanation over-claim fixed. |

## Defect and fix

- **Q0 over-claim:** the old explanation said "with its first capital at Charaideo". The Sukapha article records that he moved from place to place before building his capital city at Charaideo in 1253, and the Charaideo article calls it his first capital "on a permanent basis". The explanation now says "Charaideo became his first permanent capital" in both EN and AS. No answer or question text changed.

## Checks

- `audit_file.py --check`: **PASS 1/0**
- `crosscheck.py --file`: **A0 C0 E0 F0**
- `answer_positions.py`: **NOT APPLICABLE** (no multiple-choice index)
- `no_removal.py --base HEAD --file`: **1->1 question, 0->0 options**
- `verified_coverage.py --check`: **PASS, missing=[] extra=[]**
- `verify_quotes.py`: **2/2 OK**
- `deep_check.py`: **1/1 OK** after teaching it to read `answer_en` for qa/article files
- `dup_answers.py` scoped: **0 duplicate conflicts**
- `superlatives.py` scoped: none in this file
- Blind re-audit `random.seed(590)`: **1/1**
- `unverified_check.py`: no open claim in this file; the global backlog is unchanged
