# Batch 777 — the test battery: seven mechanical tests over both vocabulary files

The owner asked, twice, whether 400 questions can really hold only two wrong answers. This batch answers with tests, not with
faith: seven checks that ask a different question about **every** item, then a fixing pass on whatever they surface.

## The battery

| test | question it asks | synonym file (438) | antonym file (401) |
|---|---|---|---|
| T1 | is any distractor in the same synset as the **key**? | 1 (Q182 grief/grieve) | 1 (Q190 grief/grieve in the 401-item file) |
| T2 | same headword, same direction, different keys anywhere in the file? | 0 | 0 |
| T3 | any two items reusing a whole option set? | 0 | 0 |
| T4 | antonym keys with no WordNet antonym link (must be settled by reading) | n/a | 115 of 199 |
| T5 | does a distractor contain the headword itself? | 0 | 0 |
| T6 | in antonym items, do two options share a synset with each other? | n/a | 15 (all legitimate synonym-distractors) |
| T7 | does a distractor share a **lemma holder** with the headword? | 9 | 4 |

## What T7 found this time: `break`

`break` carries a destroy sense — Wiktionary: "**To destroy the strength, firmness, or consistency of**"; WordNet
`break.v.04` glosses it "**ruin completely**". So in a "synonym of destroy" item, `break` is a second correct answer beside
`demolish`. It sat in **both** files:

| file | item | was | now |
|---|---|---|---|
| adre-grade-3 synonyms | Q91 | break / **demolish** / imitate / damage | ignore / **demolish** / imitate / damage |
| assam-police-combo synonyms-antonyms | Q227 | break / build / create / **demolish** | ignore / build / create / **demolish** |

I had looked at this option in batch 773 and written "break is only partial damage" — that judgement was wrong, and the
lexicon is what corrected it.

The other eight T7 hits in the synonyms file and three in this one are lemma collisions that do not carry meaning
(`eager`/`bored` via *bore*, `early`/`late` via *former*, `fail`/`pass` via *die*, `faint`/`clear` via *light*,
`imply`/`demand` via *involve*, `light`/`dim` via *faint*, `wise`/`reckless` via *heady*, `early`/`late` again in the
401-item file). Each is recorded and dismissed with the reason.

## Running tally for these two files

| file | wrong answers found |
|---|---|
| adre-grade-3 synonyms (438) | **8** — give up, steep, build, fall, peace, harmony, grieve, break |
| assam-police-combo synonyms-antonyms (401) | **3** — steep, build, break |

Eleven wrong answers across 839 items, all of one species: **a distractor that is itself a correct answer**. That is 1.3 per
100 — the rate measured for mathematics, not for language files, because this species only shows itself when each option's
sense is checked separately.

## Gates after the fix

| file | `audit_file.py --check` | crosscheck | verify_quotes |
|---|---|---|---|
| synonyms | **PASS 438/438** | A0..G0 | OK 9 / MISS 0 |
| synonyms-antonyms | keys PASS, 251 explanation failures carried | A0..G0 | OK 4 / MISS 0 |
