# Batch 787 — fill in the blanks (262): six items with two correct answers

## What was found

All 262 items read against the fixed collocation each stem tests. **No key was wrong** — but six items could not be answered,
because a distractor also fits the sentence:

| # | stem | key | distractor that also works | now |
|---|---|---|---|---|
| 13 | She depends ___ her parents. | on | **upon** | with |
| 31 | He was born ___ a rich family. | in | **into** | by |
| 196 | The room is full ___ smoke. | of | **with** | on |
| 251 | The room was full ___ people. | of | **with** | on |
| 222 | She is vexed ___ his behaviour. | at | **with** | of |
| 233 | She is careful ___ her health. | about | **of** | at |

*Depend on / depend upon* are the same construction; *born in / born into a family*; *full of / full with smoke*; *vexed at / vexed
with*; *careful about / careful of*. A learner who picks either is right, so the item teaches nothing.

**The key stayed; the ambiguous distractor went**, and each replacement word carries its own Assamese gloss (সৈতে, দ্বাৰা, ওপৰত, ৰ, ত).

## A defect I created and the gate caught

Replacing `into` with `from` at Q31 produced **two `from` options** — `crosscheck.py` F flagged it immediately, the second copy
became `over`. Worth recording: the fixed word must be checked against the rest of the option set.

## Gates

| Check | Result |
|---|---|
| keys / crosscheck | A0 C0 **F0** E0 G0 |
| `answer_positions.py` | A66 B66 C65 D65 |
| `no_removal.py` | 262 → 262 |
| `verified_coverage.py` | PASS (262 rows) |
| `audit_file.py --check` | keys pass; **262 Assamese explanations still stubs** |

## Outstanding

The 262 Assamese explanations need a **rule bank per pattern** (adjective + preposition, article use, subject-verb agreement,
tense, conditional) before they can be written honestly. That is the next pass on this file, and unlike the vocabulary files it
cannot be generated from the item alone — the reason lives in the rule, not the words.
