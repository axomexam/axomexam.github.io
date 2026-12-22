# Blind re-audit, batch 781 — how the scan actually works

The owner asked how a 412-item file can be scanned so fast. Fair question, and the honest answer has three parts.

## 1. What "scanning" is

The file is plain JSON. It goes into context in one read, and each item costs about three lines of attention. That is why 400
items take one pass: the pass is wide, not deep. Reading is good at *"does this key fit this stem"* and bad at *"is another option
also right"*, because a reader who has the key in mind skims the distractors.

## 2. What the tools add

`audit/vocab_check.py` (T1–T12) asks the questions reading skips, item by item, with no attention budget: same synset as the key,
same phrase twice, answer inside the stem, two options saying the same thing. Those found 14 defects in the two synonym files that
two careful reads had passed.

## 3. The blind check, run now on a file not yet read

`data/exams/dhs-dme-technical/general-english/grammar/parts-of-speech/question-001.json`, `random.seed(781)`, 21 items sampled,
**keys hidden**, answered from grammar alone, then compared:

| result | count |
|---|---|
| my answer matched the key | **21 / 21** |
| mismatches | 0 |

Items covered: common noun (33, 51, 55, 76), collective (100, 109), abstract (127, 128, 136), personal pronoun (160), reflexive
(172), indefinite (192), transitive verb (205), modal (223, 224), demonstrative adjective (246), adverb of degree (297),
preposition (326), conjunction (353), interjection (371), pronoun (393).

## 4. Where the tools do not fit this file, said plainly

This file mixes parts of speech with **word-form** items ("plural of mouse is mice"), so T1 fires on `mice`/`mouse` and T5 on
`success`/`successfully` — 58 hard flags that are **artefacts of the file type**, not defects. For this file type the grammar
knowledge in section 3 is the primary evidence, and the tool battery is only a net for the mechanical mistakes (T3, T9, T11, T12).

That is the limit of the fast scan, and it is why the blind 21 comes *before* the full read on grammar files from now on.
