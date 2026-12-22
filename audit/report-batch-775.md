# Batch 775 — synonyms, third pass: every one of the 1,752 option/headword pairs classified by WordNet

The owner's objection was fair: "438 questions, and not one more wrong answer — that cannot be." So this pass stops trusting
my reading and asks a **lexical database** about all 438 items, option by option.

## Method

Installed `nltk` with the Princeton **WordNet** corpus in the sandbox. For every item, each of the four options was classified
against the headword:

| label | meaning |
|---|---|
| **same synset** | the option sits in a synset that also holds the headword — a true synonym |
| **antonym** | WordNet records an antonym link, so it is a deliberate wrong option |
| **no synset link** | neither |

1,752 pairs = 438 keys + 1,314 distractors. An item is clean when **exactly one** option is "same synset".

## What it found: one more wrong answer

**Q362 — `sorrow`**: options `delight / celebrate / **grieve** / grief`, key `grief`.

- Wiktionary on *sorrow*: "**To feel or express grief**" — a verb sense.
- WordNet synset `grieve.v.01` holds **both** `grieve` and `sorrow`.

So `grieve` answered the item as well as the noun key `grief`. My manual read had passed it because the key and the distractor
differ in part of speech — but the **headword** carries both parts of speech, so both answers were defensible. `grieve` →
**success** (`সফলতা`).

That makes **7 wrong answers in this file**: 6 from reading (batch 773) + 1 from the corpus.

## Honest limit of the corpus

WordNet finds **no synset link between headword and key in 264 of 438 items**, because its adjective and derived-form coverage is
thin (`abundant`/`plentiful` sit in different synsets, `abrupt`/`sudden` too). For those items the corpus cannot confirm
anything; they rest on the reading pass. Conversely, the reading pass caught what the corpus cannot see (`abrupt` → `steep`,
because WordNet files that sense under a different lemma).

The two passes are complementary, and each clears what the other finds. Both are now recorded per item in
`audit/deep-scan-775.md` with the WordNet sense quoted for the key of every item.

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 438/438** |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `scan_quality.py` | PASS — 438 rows, 0 duplicate cells |
| `verified_coverage.py` | PASS (438 rows) |
| `verify_quotes.py` | **OK 8 / MISS 0** |
| `no_removal.py` | 438 → 438 |
| positions | A109 B111 C109 D109, unchanged (option text only) |
