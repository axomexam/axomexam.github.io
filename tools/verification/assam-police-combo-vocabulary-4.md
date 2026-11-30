# Verification manifest — Assam Police Combo vocabulary (spelling 150 + three 400+ banks)

Scope: four vocabulary banks under
`data/exams/assam-police-combo/general-english/vocabulary/`:

| Leaf | Items |
|---|---:|
| `spelling-correction` | 150 |
| `synonyms-antonyms` | 401 (202 synonyms + 199 antonyms) |
| `idioms-phrases` | 401 |
| `one-word-substitution` | 401 |

Total: 1353 bilingual items. Every item has four bilingual options, a
correct index and an English + Assamese explanation.

## How the 400+ banks were built

The original 150-item banks were kept. Each of the three non-spelling banks
was expanded with 251 unique items taken from existing QA-gated vocabulary
banks:

- ADRE Grade 3: `synonyms`, `antonyms`, `idioms-phrases`,
  `one-word-substitution`
- DHS DME Technical: `synonyms`, `antonyms`, `idioms-phrases`,
  `one-word-substitution`
- ADRE Grade 4: `synonyms-antonyms`, `idioms-phrases`,
  `one-word-substitution`
- Assam Police: `synonyms-antonyms`, `idioms-phrases`,
  `one-word-substitution`

Duplicates are removed by target word, idiom or one-word answer, not just by
the question stem. This prevents the same word or idiom appearing twice with
different wording.

## Corrections made during the first 150-item pass

- **Spelling variants.** Removed words where a distractor is also a valid
  spelling: `guerrilla/guerilla`, `rhyme/rhime`, and British/American pairs
  such as `counsellor/counselor`, `honourable/honorable`,
  `favourite/favorite`, `neighbour/neighbor`, `endeavour/endeavor`,
  `woollen/woolen`, `installment/instalment`. Removed the duplicate
  `receive` item so the sample is the only `receive` question.
- **Synonyms/antonyms.** Removed targets whose listed pair is weak or
  ambiguous: `forget`, `ancient`, `early`, `peace`, `proud`, `regular`,
  `tall`, `brave`, `popular`, `fail`. Distractors in the original 150 are
  three unrelated concrete nouns, so no distractor can also be a synonym or
  antonym.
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

- 1353/1353 items have four distinct English and Assamese options.
- 1353/1353 correct indices are valid.
- 1353/1353 explanations print the correct option in both languages.
- 1353/1353 items have non-empty bilingual question and explanation text.
- 0 duplicate stems inside each bank and across the four combo banks.
- 0 duplicate targets inside `synonyms-antonyms` (202 synonym targets and
  199 antonym targets), `idioms-phrases` (401 idiom targets) and
  `one-word-substitution` (401 answer words).
- Key spread: spelling 38/37/38/37; each 400+ bank 101/100/100/100
  (maximum minus minimum = 1).
- No explanation contains an option-letter reference.

Page render: `python3 tools/render-vocab-4.py`. All eight pages (four EN,
four AS) contain 150 `qa-item` blocks for spelling and 401 for each of the
other three topics. Meta descriptions say "150 practice questions" for
spelling and "400+ practice questions" for the rest.

The expanded items reuse the legacy ADRE/DHS/Assam Police vocabulary pools,
so they match those banks. The duplicate gate is scoped to the Assam Police
Combo book; within the combo book there are zero duplicates.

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
python3 tools/expand-combo-vocab.py
python3 tools/verify-combo-vocab-4.py
python3 tools/render-vocab-4.py
```
