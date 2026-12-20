# Deep scan 591 — General Knowledge & Current Affairs sample (Assam Police)

File: `data/exams/assam-police/general-knowledge-current-affairs.json`
Questions: 1. Schema: `type: qa`, `questions[]` with `question_en/as`, `answer_en/as`, `explanation_en/as`; no options.

| Q | Key | Source and quote | Verdict |
|---|---|---|---|
| 0 | Article 51A | *Constitution of India*: "Part IVA – Fundamental Duties – Article 51A"; *Fundamental Rights, Directive Principles and Fundamental Duties of India*: "The Fundamental Duties were later added to the Constitution by the 42nd Amendment in 1976." | Correct. No change. |

## Checks

- `audit_file.py --check`: **PASS 1/0**
- `crosscheck.py --file`: **A0 C0 E0 F0**
- `answer_positions.py`: **NOT APPLICABLE** (no multiple-choice index)
- `no_removal.py --base HEAD --file`: **1->1 question, 0->0 options**
- `verified_coverage.py --check`: **PASS, missing=[] extra=[]**
- `verify_quotes.py`: **2/2 OK**
- `deep_check.py`: **1/1 OK**
- `dup_answers.py` scoped: **0 duplicate conflicts**
- `superlatives.py` scoped: none in this file
- Blind re-audit `random.seed(591)`: **1/1**
- `unverified_check.py`: no open claim in this file; the global backlog is unchanged

## Note

The Assamese explanation uses the constitutional label `Part IV-A` as a legal citation. It is not an untranslated option gloss. No question, answer or explanation text changed.
