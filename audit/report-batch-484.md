# Batch 484 — `data/content/science/human-body.json`

## Summary

| | |
|---|---|
| Questions audited | **5** |
| Questions corrected | **5** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 5 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 2 | `answer_en` | 206 bones. | 206 |
| 2 | `answer_as` | 206টা হাড়। | 206 |
| 3 | `answer_as` | শ্বেত ৰক্তকণিকা (WBC / লিউক'চাইট)। | শ্বেত ৰক্তকণিকা (ডব্লিউ বি চি / লিউক'চাইট)। |
| 3 | `options_as` | ৰক্তকণিকা (RBC / ইৰিথ্ৰ'চাইট) / অণুচক্ৰিকা (থ্ৰম্ব'চাইট) / ৰক্ত প্লাজমা প্ৰ'টিন / শ্বেত ৰক্তকণিকা (WBC / লিউক… | ৰক্তকণিকা (আৰ বি চি / ইৰিথ্ৰ'চাইট) / অণুচক্ৰিকা (থ্ৰম্ব'চাইট) / ৰক্ত প্লাজমা প্ৰ'টিন / শ্বেত ৰক্তকণিকা (ডব্লি… |

## Explanations rewritten

5 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which is the largest organ of the human body? | The skin is the largest organ of the human body by surface area and weight. | The skin covers the whole body and is the largest organ in the human body, forming a protective barrier, so the answer is the ski… |
| 1 | Which is the largest gland of the human body? | The liver is the largest gland in the human body. | The liver weighs about 1.5 kg and is both the heaviest internal organ and the largest gland in the body, so the answer is the liv… |
| 2 | How many bones are there in an adult human body? | An adult human skeleton is made up of 206 bones. | At birth the skeleton has about 270 bones; many fuse as the body grows, leaving about 206 bones in an adult, so the answer is 206. |
| 3 | Which blood cells fight against infections? | White blood cells (leukocytes) defend the body against infections and foreign particles. | Leukocytes are immune cells that protect the body against infectious disease and foreign entities, so the answer is white blood c… |
| 4 | Which part of the brain controls balance and coordi… | The cerebellum controls balance, posture and coordination of voluntary movements. | The cerebellum fine-tunes motor activity, and damage to it causes disorders of equilibrium and posture, so the answer is the cere… |

## Verification

```
python3 audit/audit_file.py data/content/science/human-body.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Batch 484 analysis (first file outside the original 481-file scope)

### Result

| | |
|---|---|
| Questions scanned | 5 |
| Wrong keys | **0** |
| Unsourced claims | **1** (Q0, source moved) |
| Structural fixes | **1** (Q2 answer field) |
| Assamese fixes | **1** (Q3 WBC/RBC) |
| Explanations rewritten | **5** |
| Format | canonicalised (indent 2) |
| Rebalanced | 0 (A0 B2 C2 D1, report-only under 20 q) |
| Gate | **PASS 5/0** |
| Crosscheck | **A0 C0 E0 F0** |
| No-removal | **5 -> 5 questions, 20 -> 20 options** |
| Blind re-audit | **5/5** (seed 484, options shuffled) |
| Verified coverage | **PASS** (missing=[], extra=[]) |
| Deep check | **OK 5, QUOTE 0, ANSWER 0, NOENTRY 0** |
| Quote check | **OK 7, PART 0, MISS 0, ERR 0** |

### Every key against its Wikipedia sentence

| Q | Key | Source | Quote |
|---|---|---|---|
| 0 | The skin | [Artificial skin](https://en.wikipedia.org/wiki/Artificial_skin) | "the skin is the largest organ in the human body" |
| 1 | The liver | [Liver](https://en.wikipedia.org/wiki/Liver) | "It is both the heaviest internal organ and the largest gland in the human body." |
| 2 | 206 | [Human skeleton](https://en.wikipedia.org/wiki/Human_skeleton) | "It is composed of around 270 bones at birth ... around 206 bones by adulthood" |
| 3 | White blood cells | [White blood cell](https://en.wikipedia.org/wiki/White_blood_cell) | "cells of the immune system that are involved in protecting the body against both infectious disease and foreign entities" |
| 4 | The cerebellum | [Cerebellum](https://en.wikipedia.org/wiki/Cerebellum) | "contributes to motor coordination, precision, and accurate timing ... Cerebellar damage produces disorders in fine movement, equilibrium, posture, and motor learning in humans." |

### The one sourcing trap

`Human skin` says "The skin is the largest organ in the human body, comprising
roughly 16% of body mass." But that page has an unclosed `<ref>`, and
`verify_quotes.plain()` strips from it to the next `</ref>`, deleting the
sentence from the text the checker sees. The identical sentence survives on
`Artificial skin`, so the verified row cites that page and the note records why.
This is a tooling limit, not a false claim; do not "fix" it by paraphrasing.

### Structural and language fixes

- **Q2** `answer_en` "206 bones." -> "206" and `answer_as` "206টা হাড়।" -> "206".
  The answer field must equal the keyed option (`STRUCT.answer_en_ne_option`).
- **Q3** Assamese options and answer carried bare Latin `WBC` / `RBC`; now
  `ডব্লিউ বি চি` / `আৰ বি চি`. No Latin letters remain in Assamese fields.
- **Format** the inherited file was compact (`["English", "Assamese"]` on one
  line, option objects on one line), so `FORMAT.serialization_differs` failed
  before any content edit. Rewritten with `json.dumps(indent=2)`; content is
  unchanged apart from the fixes above.

### Explanations

All 5 failed first: 4 tautologies, 3 too short, shortest 61 chars. All 5
rewritten; final EN 130-147, AS 107-143.

### Blind re-audit

`random.seed(484)`, all 5 questions, options shuffled, key hidden: **5/5**.

### Backlog note

`unverified_check.py` still exits FAIL on 38 pre-existing open files
(`verified-yandabo-ahom-fall.json` and others); none of them is this file.
