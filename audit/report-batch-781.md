# Batch 781 — `data/exams/dhs-dme-technical/general-english/grammar/parts-of-speech/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **412** |
| Questions corrected | **1** |
| — answer / options / question text fixed | 1 |
| — explanation rewritten | 1 |
| Questions already correct (no change) | 411 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 314 | `correct` | 2 | 0 |

## Explanations rewritten

1 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 314 | In the sentence "We waited until the rain stopped."… | "until" is a preposition because it shows the relation of a noun or pronoun to another word. | "until" here introduces the clause "the rain stopped", so it is a subordinating conjunction, not a preposition; Q358 keys the sam… |

## Verification

```
python3 audit/audit_file.py data/exams/dhs-dme-technical/general-english/grammar/parts-of-speech/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — 412 items, one wrong key, and how it was found

### The blind sample came first

`random.seed(781)`, 21 items, keys hidden, answered from grammar alone: **21/21 matched**. That established that the reading which
followed was not guesswork (`audit/blind-reaudit-781.md`).

### The wrong key: Q314, `until`

| type | stem | key |
|---|---|---|
| 314 | "We waited **until** the rain stopped." | ~~Preposition~~ → **Conjunction** |
| 358 | "She waited **until** the bus arrived." | Conjunction |

The same word in the same structure, keyed twice in one file, with different keys. Wiktionary on *until*: "Up to the time that
(with a clause)" — a subordinating conjunction. Q314 is corrected, with a new explanation in both languages that names the clause.

### Tool fit, stated plainly

Options in this file are drawn from a closed label set, so the WordNet tests fire on word-form items (`mice`/`mouse`,
`success`/`successfully`) — 58 artefacts. Only T3, T9, T11 and T12 were used as gates here; the grammar reading carried the rest.

### Outstanding

**391 items fail the explanation gate** (392 tautologies, 339 too short). That is the next pass on this file.

## Gates

| Check | Result |
|---|---|
| keys | PASS 412/412 after the fix |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `scan_quality.py` | PASS — 412 rows, 0 duplicate cells |
| `answer_positions.py` | A101 B106 C103 D102, run 2 |
| `no_removal.py` | 412 → 412 |
| `verified_coverage.py` | PASS (412 rows) |
