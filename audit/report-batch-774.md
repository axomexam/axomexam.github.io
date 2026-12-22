# Batch 774 - synonyms, second pass: the stub explanations

Batch 773 fixed six wrong keys in this file. This pass removes the remaining defect: **95 items said only** "X is a synonym of KEY;
both words have nearly the same meaning", which names the answer twice and explains nothing.

## What was written

Every rewritten explanation now carries three things:

1. the **sense** of the headword, with a small example (`'Haste' means acting too quickly and without care`),
2. **why the key fits** (`'Hurry' is that same speed of action`),
3. **why each distractor does not** (`'apathy', 'compassion' and 'cruelty' name feelings, not speed`).

| | |
|---|---|
| explanations rewritten | **102** (95 stubs + 7 Assamese texts under 100 characters) |
| keys touched | **0** — all 438 correct indices and keyed texts byte-identical to batch 773 |
| gate | `audit_file.py --check` **PASS 438/438** |
| crosscheck | A0 C0 E0 F0 G0 |
| positions | A109 B111 C109 D109, run 6 (unchanged) |
| removal | 438 -> 438 |

## The seven that were still tautologies

`EXPL.as_tautology` fires when the answer's own text appears inside an explanation shorter than 100 characters. Seven Assamese
notes (154, 202, 276, 280, 324, 384, 436) were that short, so naming the answer made them tautologies. They were **lengthened**
with a reason for the distractor, not trimmed.

## Honest note on length

The documented bar is `MIN_EXP_EN` 90 characters, `MIN_EXP_AS` 70 characters and Assamese at least half the English. All 438
items now clear it. A stricter 35-word target (used in batch 766) still flags 408 items whose Assamese runs 20 to 25 words;
that is a style gap, not a gate failure, and it is recorded here rather than hidden.

