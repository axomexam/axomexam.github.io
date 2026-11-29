# Verification manifest — Assam Police Combo vocabulary (4 × 150 items)

Scope: four vocabulary banks under
`data/exams/assam-police-combo/general-english/vocabulary/`:

| Leaf | Items |
|---|---|
| `spelling-correction` | 150 |
| `synonyms-antonyms` | 150 (75 synonyms + 74 antonyms + 1 sample) |
| `idioms-phrases` | 150 |
| `one-word-substitution` | 150 |

Each bank has one sample plus 149 generated items. Every item has four
bilingual options, a correct index and an English + Assamese explanation.

## Source pools

- `spelling-correction`: 357 rows from `tools/gen-vocab-spelling.py`; 346 after
  removing ambiguous British/American variant pairs and duplicate stems.
- `synonyms-antonyms`: 200 synonym/antonym rows from
  `tools/gen-vocab-syn-ant.py`; 75 synonym and 74 antonym items selected.
- `idioms-phrases`: 200 rows from `tools/gen-vocab-idioms.py`.
- `one-word-substitution`: 200 rows from `tools/gen-vocab-oneword.py`; 198
  after removing two multi-word answers.

## Corrections made during QA

- **Spelling variants.** Removed words where a distractor is also a valid
  spelling: `guerrilla/guerilla`, `rhyme/rhime`, and British/American pairs
  such as `counsellor/counselor`, `honourable/honorable`,
  `favourite/favorite`, `neighbour/neighbor`, `endeavour/endeavor`,
  `woollen/woolen`, `installment/instalment`. Removed the duplicate
  `receive` item so the sample is the only `receive` question.
- **Synonyms/antonyms.** Removed targets whose listed pair is weak or
  ambiguous: `forget`, `ancient`, `early`, `peace`, `proud`, `regular`,
  `tall`, `brave`, `popular`, `fail`. Distractors are now three unrelated
  concrete nouns, so no distractor can also be a synonym or antonym.
- **Idioms.** Added equivalence groups so near-identical meanings cannot
  appear together: speak/say plainly, at the last moment/just in time,
  from hand to mouth/live from hand to mouth, get wind of/hear through the
  grapevine, break the ice/set the ball rolling, take a leaf/follow suit,
  kick the bucket/die in harness, hornet's nest/in a fix, lay down the law/
  put one's foot down, above board/fair and square, apple of discord/bone of
  contention, fall flat/make a poor impression, and mare's nest/troublesome
  situation. The `A mare's nest` item was skipped entirely.
- **One-word substitution.** Added conflict pairs so a distractor cannot also
  be correct: herd/flock, geographer/geologist/seismologist,
  astronomer/cosmologist, archaeologist/palaeontologist,
  pharmacist/chemist, optician/oculist, vegetarian/vegan,
  swarm/colony, myth/legend/fable, pride/pack/gang, bank/vault. Removed
  `garment factory` and `tea factory` because they are not one-word answers.
  Removed the duplicate `a person who writes books` item so the sample is the
  only one.

## Checks run

`python3 tools/verify-combo-vocab-4.py`

- 600/600 items have four distinct English and Assamese options.
- 600/600 correct indices are valid.
- 600/600 explanations print the correct option in both languages.
- 600/600 items have non-empty bilingual question and explanation text.
- 0 duplicate stems inside each bank and across the four combo banks.
- Key spread per bank: 38 / 37 / 38 / 37 (maximum minus minimum = 1).
- No explanation contains an option-letter reference.

Page render: `python3 tools/render-vocab-4.py`. All eight pages (four EN,
four AS) contain 150 `qa-item` blocks and say "150 practice questions".

The generated items intentionally reuse the legacy DHS vocabulary pools, so
they match those legacy banks. The duplicate gate is scoped to the Assam
Police Combo book; within the combo book there are zero duplicates.

## Wikipedia checks

| Topic | Source quote | Link |
|---|---|---|
| Spelling | "Spelling is a set of conventions for written language regarding how graphemes should correspond to the sounds of spoken language." | [Spelling](https://en.wikipedia.org/wiki/Spelling) |
| Synonyms | "A synonym is a word, morpheme, or phrase that has a similar or identical meaning to another word, morpheme, or phrase in a given language." | [Synonym](https://en.wikipedia.org/wiki/Synonym) |
| Antonyms | "In lexical semantics, opposites are words lying in an inherently incompatible binary relationship." | [Opposite (semantics)](https://en.wikipedia.org/wiki/Opposite_(semantics)) |
| Idioms | "An idiom is a phrase or expression that largely or exclusively carries a figurative or non-literal meaning, rather than making any literal sense." | [Idiom](https://en.wikipedia.org/wiki/Idiom) |
| Vocabulary | "A vocabulary is a set of words, typically the set in a language or the set known to an individual." | [Vocabulary](https://en.wikipedia.org/wiki/Vocabulary) |

## Reproduce

```bash
python3 tools/gen-combo-vocab-4.py
python3 tools/verify-combo-vocab-4.py
python3 tools/render-vocab-4.py
```
