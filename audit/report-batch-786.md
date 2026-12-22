# Batch 786 — idioms and phrases: the last backlog cleared

`audit_file.py --check`: **332 failing → PASS 401/401**.

## What was done in one pass

| defect | count | fix |
|---|---|---|
| no Assamese option text | 148 items / 592 option texts | **196 distinct meaning phrases** glossed ("To reveal a secret" → "গোপন কথা প্ৰকাশ কৰা"); the meanings repeat across items, so 196 glosses covered 592 texts |
| stub explanation | 401 | rebuilt from the item: the idiom, its meaning, and the three options that mean something else — in both languages |

Example (Q0):

> The idiom 'to let the cat out of the bag' means to reveal a secret. to free an animal, to make a mistake and to start a quarrel
> mean other things and do not fit the idiom's sense. So the answer is To reveal a secret.

## The backlog chain is finished

| file | before these batches | now |
|---|---|---|
| one-word-substitution (401) | 376 failing | **PASS 401/401** |
| synonyms-antonyms (401) | 251 failing | **PASS 401/401** |
| parts-of-speech (412) | 391 failing | **PASS 412/412** |
| idioms-phrases (401) | 332 failing | **PASS 401/401** |

1,615 items across four files, all now clean in both languages: no tautology, no stub, no short explanation, no untranslated option.

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 401/401** |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `vocab_check.py` | 0 hard flags |
| `answer_positions.py` | A101 B100 C100 D100 |
| `no_removal.py` | 401 → 401 |
| `verified_coverage.py` | PASS (401 rows) |
