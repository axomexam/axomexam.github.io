# Batch 779 — idioms and phrases: no wrong key, thirteen duplicated idioms

## Method

`audit/vocab_check.py` T1–T11 first, then all 401 items read. For idioms the lexicon tests (T1, T7) **cannot fire** — WordNet has
no synsets for phrases — so the reading is the primary evidence, and every key matched its idiom.

## The finding: 13 idioms asked twice

| idiom | at | replaced at | new idiom |
|---|---|---|---|
| let the cat out of the bag | 0 | 112 | bite the bullet |
| bird's eye view | 1 | 175 | cry wolf |
| drop in the ocean | 8 | 347 | castles in the air |
| hard nut to crack | 10 | 214 | a fair-weather friend |
| wet blanket | 21 | 315 | break new ground |
| cry over spilt milk | 61 | 279 | at the end of one's tether |
| have a finger in every pie | 91 | 283 | butterflies in one's stomach |
| move heaven and earth | 120 | 290 | kill the goose that lays the golden eggs |
| take a leaf out of someone's book | 143 | 298 | by the skin of one's teeth |
| take the bull by the horns | 144 | 299 | add insult to injury |
| last straw | 145 | 224 | hand over fist |
| turn a deaf ear | 147 | 301 | give the benefit of the doubt |
| wash one's hands of | 149 | 304 | once bitten, twice shy |

The pattern is mechanical: items 0–149 quote the idiom **bare**, items 150–400 quote it with **"to"**. Two generation passes, one
file, no cross-check — so 13 facts were taught twice.

Each replacement keeps its answer index, so the position spread did not move (A101 B100 C100 D100, run 5). The new items carry
Assamese stems, option glosses and explanations, so they add no parity debt.

## Why T11 exists now

T2 compares quoted phrases literally, so "last straw" and "the last straw" never collided. T11 normalises the phrase first —
drops a leading *to/the/a/an*, strips punctuation — then compares. That is what turned 0 into 13.

## Outstanding

148 items still have **no Assamese option text** and 297 Assamese explanations are stubs. Next pass on this file.

## Gates

| Check | Result |
|---|---|
| `vocab_check.py` | hard flags 0 (T1–T11) |
| `audit_file.py --check` | keys PASS; 297 Assamese explanation failures carried |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A101 B100 C100 D100, run 5 |
| `no_removal.py` | 401 → 401 |
| `verified_coverage.py` | PASS (401 rows) |
