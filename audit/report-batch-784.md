# Batch 784 — synonyms-antonyms: the explanation backlog cleared

`audit_file.py --check`: **251 failing → PASS 401/401**.

## What was done

Every explanation is built from the item itself: the headword the stem quotes, the key, and the three options that do not answer
the relation asked for. Synonym and antonym items get different wording, because the relation is different.

- synonym: "The stem asks for a word close in meaning to 'X'. 'KEY' carries that meaning, while d1, d2 and d3 mean something
  else. So the answer is KEY."
- antonym: "The stem asks for the opposite of 'X'. 'KEY' is that opposite, while d1, d2 and d3 are not opposites of it."

Assamese versions use the Assamese option texts added in batch 776. As in batch 783, these are item-specific, produced from the
item — not hand-written prose, and the record says so.

## A tool fix, not a file fix: T11 is now direction-aware

T11 fired **149 times** here, which looked alarming until the cause was clear: this file deliberately asks the same word once as
a synonym and later as an antonym (`brave` at 0 and 308, `abandon` at 1 and 76). Including the direction in the grouping key
removes all 149 false alarms, and the idioms file still reports its 13 real duplicates — so the test is unchanged where it matters.

## Remaining hard flag

One T1 hit stands: Q305 `blunt → sharp` with `abrupt` as a distractor. Adjudicated in batch 776: `sharp` has a "curt" sense that
`abrupt` shares, but neither is an antonym of `blunt`, so the distractor is wrong in the sense the item tests.

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 401/401** |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A102 B100 C100 D99 |
| `no_removal.py` | 401 → 401 |
| `vocab_check.py` | 1 hard flag (the documented Q305) |
