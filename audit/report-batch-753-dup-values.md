# Batch 753 — sweep: equal-valued options across every audited file

**Question from the owner:** the wrong answers had dried up for many batches. Why?

## Answer 1 — the last nine batches were the wrong *kind* of file

The alphabetical walk has been moving through `data/exams/adre-grade-3/elementary-mathematics/`, a set of
**generated formula drills** whose keys are computed by the same formula as the stem:

| slice | questions | wrong keys | rate |
|---|---|---|---|
| adre-grade-3 elementary-mathematics (20 files) | 1,626 | 23 | **1.4 / 100** |
| the last four of them (749-752) | 307 | 0 | **0 / 100** |
| exam-mock-sets/assam-police-si | 1,000 | 65 | **6.5 / 100** |
| exam-mock-sets/assam-police | 1,000 | 38 | **3.8 / 100** |
| content/english (tenses, agreement, articles, parts of speech) | 1,425 | 136 | **9.5 / 100** |
| current-affairs/obituaries | 163 | 42 | **25.8 / 100** |

The wrong answers are concentrated in **language, current-affairs and mock-set** files. All of those are
still ahead: of the 77,212 remaining questions, the great majority is GK, English and reasoning.

## Answer 2 — the older batches were audited to a *weaker* battery, and today's tools find defects in them

Measured now, over the 762 files already signed off:

- **6,332 of 7,932 explanations** in the audited maths files are **under 35 words**, in **95 files**. Most
  of them are the 120-question `assam-police-combo/elementary-mathematics` set, signed off before the
  owner's 35-word instruction existed.
- Running the **current** battery over those files found **12 real defects** (below) in 6 files that had
  been marked clean.

## Answer 3 — one check was missing altogether

`crosscheck.py` compares option **text**; `deep_check.py` compares the key with the stem. **Neither looks
at whether two options mean the same number.** So `2√3` beside `6/3`, or `1/2` beside `2/4`, passed every
gate while offering the student **two correct answers**.

New tool: **`audit/dup_values.py`** parses every option to an exact value — integers, decimals, fractions,
mixed numbers, percentages and surds such as `2√3` — and flags questions where two options carry the same
value. It also knows that a stem asking for the **simplest / lowest form** makes the *unsimplified twin* a
deliberate distractor: 12 such questions (e.g. "√72 in its simplest radical form", options `6√2` and
`√72`) are correct as they stand and were left alone.

## What the sweep found: 12 questions, 6 files

### A. Four wrong keys — the radicand was divided instead of rationalised

`data/exams/assam-police-combo/elementary-mathematics/surds-indices/question-001.json`

| Q | stem | key was | truth | now |
|---|---|---|---|---|
| 69 | 6/√3 | **2** | 6√3/3 = **2√3 = 3.4641** | `2√3` is an option and is keyed |
| 76 | 10/√5 | **2** | 10√5/5 = **2√5 = 4.4721** | `2√5` keyed |
| 83 | 8/√2 | **4** | 8√2/2 = **4√2 = 5.6569** | `4√2` keyed |
| 90 | 12/√6 | **2** | 12√6/6 = **2√6 = 4.8990** | `2√6` keyed |

In all four the true value was **not among the options** — every option was wrong, and the "explanations"
repeated the wrong number ("Multiply numerator and denominator by √3: 2. Correct answer: 2."). The
duplicate `6/3` (= 2) was the giveaway that the generator had simply divided 6 by 3.

### B. Three questions where a second option was *also correct*

`data/exams/rrb-ntpc/mathematics/decimals-fractions/question-001.json` — the stems ask for **the value** of
a product, so the unsimplified twin was a correct answer too:

| Q | stem | key | second correct answer | now |
|---|---|---|---|---|
| 32 | 2/3 × 3/4 | 1/2 | `2/4` | `1/4` |
| 33 | 4/5 × 5/8 | 1/2 | `4/8` | `4/5` |
| 36 | 2/9 × 3/8 | 1/12 | `6/72` | `1/24` |

### C. Five questions with two distractors carrying the same value

| file | Q | pair | replaced by |
|---|---|---|---|
| decimals-fractions | 18 | `4/10` = `2/5` | `4/45` |
| decimals-fractions | 29 | `4/6` = `2/3` | `3/5` |
| decimals-fractions | 31 | `5/10` = `1/2` | `5/7` |
| assam-police simplification-fractions | 20 | `5 1/6` = `31/6` | `33/6` |
| dhs-dme arithmetic | 12 | `8/12` = `2/3` | `3/8` |
| surds-indices (combo) | 1 | `2√3/4` = `√3/2` | `√3/3` |

## Gates on the six touched files

| Check | Result |
|---|---|
| `crosscheck.py` | A0 E0 F0 G0 on every file |
| `dup_values.py` (all audited files) | **0 hard defects**, 12 form-only pairs left on purpose |
| `no_removal.py` | 6/6 PASS |
| `audit_file.py` | surds-indices still fails on 116 short explanations — pre-existing, queued |

## Priority queue for the next batches

1. **Re-audit the 95 weak files** with today's full battery (6,332 explanations under 35 words). Start with
   `assam-police-combo/elementary-mathematics/*` (120 q each), where this sweep found the wrong keys.
2. Then the mock sets (6.5 and 3.8 wrong per 100) and the language / current-affairs files (9.5 and 25.8
   per 100).
3. `dup_values.py` joins the per-batch checklist for good.
