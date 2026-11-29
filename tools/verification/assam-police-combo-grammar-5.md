# Verification manifest — Assam Police Combo grammar (5 × 150 items)

Scope: five grammar banks under
`data/exams/assam-police-combo/general-english/grammar/`:

| Leaf | Items |
|---|---|
| `articles` | 150 |
| `tenses` | 150 |
| `subject-verb-agreement` | 150 |
| `active-passive-voice` | 150 |
| `direct-indirect-speech` | 150 |

Each bank has one sample plus 149 generated items. Every item has four
bilingual options, a correct index and an English + Assamese explanation.

## Source pools

- `articles`: 185 rows from `tools/gen-grammar-articles.py`.
- `tenses`: 160 rows from `tools/gen-grammar-tenses.py`.
- `subject-verb-agreement`: 160 rows from `tools/gen-grammar-agreement.py`.
- `active-passive-voice`: 160 rows from `tools/gen-grammar-voice.py`.
- `direct-indirect-speech`: 129 rows from the DHS narration bank plus 52
  newly authored items covering assertive, interrogative, imperative,
  exclamatory, optative and universal-truth sentences.

Rows were selected evenly across each source pool so every subtype block is
represented. Exact duplicate content and content matching the sample were
removed before selection.

## Corrections made during QA

- **Passive voice, plural objects.** The source generator used singular
  auxiliaries with `the clothes` and `the plants`. All eight tense forms were
  corrected to `are / were / have been` (e.g. "The clothes are washed by
  her.", "The plants were being watered by her.").
- **Option-letter references.** 80 DHS narration explanations said things
  like "That gives option D." After the options were shuffled, those letters
  were wrong. The sentences were removed; every explanation now ends with
  the explicit correct answer.
- **Sample stems.** The article, tense and narration samples were reworded so
  they do not duplicate questions in the ADRE and Assam Police banks.
- **Narration quoting.** Redundant outer single quotes around direct speech
  were stripped from the generated stems.
- **Sample explanations.** Repeated appended key sentences were removed so
  each sample explanation prints its key once.

## Checks run

`python3 tools/verify-combo-grammar-5.py`

- 750/750 items have four distinct English and Assamese options.
- 750/750 correct indices are valid and match the expected answer.
- 750/750 explanations print the correct option in both languages.
- 750/750 items have non-empty bilingual question and explanation text.
- 0 exact duplicate stems inside each bank.
- 0 exact duplicates anywhere else under `data/`.
- Key spread per bank: 38 / 37 / 38 / 37 (maximum minus minimum = 1).
- No explanation contains an option letter reference.

Page render: `python3 tools/render-grammar-5.py`. All ten pages (five EN, five
AS) contain 150 `qa-item` blocks and say "150 practice questions".

## Wikipedia checks

| Topic | Source quote | Link |
|---|---|---|
| Articles | "an article is any of a small set of words or affixes used with nouns to limit or give definiteness to the application" | [Article (grammar)](https://en.wikipedia.org/wiki/Article_(grammar)) |
| Tenses | "tense is a category that expresses time reference" | [Grammatical tense](https://en.wikipedia.org/wiki/Grammatical_tense) |
| Subject-verb agreement | "agreement or concord occurs when a word changes form depending on the other words to which it relates" | [Agreement (linguistics)](https://en.wikipedia.org/wiki/Agreement_(linguistics)) |
| Active voice | "Active voice is a grammatical voice prevalent in many of the world's languages." | [Active voice](https://en.wikipedia.org/wiki/Active_voice) |
| Passive voice | "In a clause with passive voice, the grammatical subject expresses the theme or patient of the main verb" | [Passive voice](https://en.wikipedia.org/wiki/Passive_voice) |
| Indirect speech | "speech or indirect discourse is a grammatical mechanism for reporting the content of another utterance without directly quoting it" | [Indirect speech](https://en.wikipedia.org/wiki/Indirect_speech) |

## Reproduce

```bash
python3 tools/gen-combo-grammar-5.py
python3 tools/verify-combo-grammar-5.py
python3 tools/render-grammar-5.py
```
