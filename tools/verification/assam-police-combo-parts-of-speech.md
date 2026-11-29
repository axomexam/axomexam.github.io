# Verification manifest — Assam Police Combo Parts of Speech (410 items)

Scope: `data/exams/assam-police-combo/general-english/grammar/parts-of-speech/question-001.json`
Pages: `exams/assam-police-combo/general-english/grammar/parts-of-speech/index.html`
and `as/exams/assam-police-combo/general-english/grammar/parts-of-speech/index.html`.

## What was built

- 410 bilingual items: 1 pre-existing sample + 409 generated.
- Source pool: 403 curated items in `tools/gen-parts-of-speech.py`.
- Two exact duplicate stems were removed (the same sentence and target appeared
  once under a narrow subtype and once under the coarse `verb` family).
- Eight new items were added: gardener, committee, quickly, brave, tomorrow,
  under, doctor, carefully.
- Coverage of the generated 409: noun 147, general part-of-speech 107,
  pronoun 45, adverb 42, adjective 39, verb 29.
- Four small source corrections: `until` changed from the conjunction sentence
  "We waited until the rain stopped." to the preposition sentence "We waited
  until noon."; `poverty` capitalised at the start of its sentence; `nowhere`
  changed to "They went nowhere."; `Pacific` changed to "The Pacific is the
  largest ocean."
- Key spread: 0 = 103, 1 = 102, 2 = 102, 3 = 103.

## Checks run

- `python3 tools/verify-parts-of-speech.py`
  - 410/410 items have four distinct English and Assamese options.
  - 410/410 correct indices are valid and match the expected label.
  - 410/410 English and Assamese explanations print the correct option.
  - 410/410 targets occur in their sentences.
  - 0 exact duplicate stems inside the bank.
  - 0 exact duplicate stems anywhere else under `data/`.
  - Key spread balanced (max - min = 1).
- NLTK `averaged_perceptron_tagger_eng` soft check: 48 warnings. Each was
  reviewed. They are tagger limitations, not answer errors: possessive
  pronouns tagged JJ/RB/NNS/VBN, interjections tagged NNP/NN/RB, predicate
  adjectives tagged RB/NN, nouns such as `rose` tagged VBD, and adverbs such
  as `tomorrow`/`yesterday` tagged NN. The only real correction found was the
  `until` item described above.
- Page render: `python3 tools/render-parts-of-speech.py`; both pages contain
  410 `qa-item` blocks, the heading says 410, and the meta description says
  410 practice questions.

## Wikipedia checks

| Claim | Source quote | Link |
|---|---|---|
| A part of speech is a word class with similar grammatical properties | "a part of speech or part-of-speech is a category of words that have similar grammatical properties" | [Part of speech](https://en.wikipedia.org/wiki/Part_of_speech) |
| A noun denotes an entity, quality or idea | "a noun is a word that denotes a concrete or abstract entity, like living creatures, places, actions, events, qualities, states of existence, and ideas" | [Noun](https://en.wikipedia.org/wiki/Noun) |
| A pronoun substitutes for a noun or noun phrase | "a pronoun is a word or a group of words that one may substitute for a noun or noun phrase" | [Pronoun](https://en.wikipedia.org/wiki/Pronoun) |
| A verb conveys action, occurrence or state | "A verb is a word that generally conveys an action, an occurrence, or a state of being." | [Verb](https://en.wikipedia.org/wiki/Verb) |
| An adjective describes or defines a noun | "An adjective is a word that describes or defines a noun or noun phrase." | [Adjective](https://en.wikipedia.org/wiki/Adjective) |
| An adverb modifies a verb, adjective, another adverb or a sentence | "An adverb is a word or an expression that generally modifies a verb, an adjective, another adverb, a determiner, a clause, a preposition, or a sentence." | [Adverb](https://en.wikipedia.org/wiki/Adverb) |
| A preposition expresses a spatial or temporal relation | "adpositions are a class of words used to express spatial or temporal relations or mark various semantic roles" | [Adposition](https://en.wikipedia.org/wiki/Preposition_and_postposition) |
| A conjunction connects words, phrases or clauses | "a conjunction is a part of speech that connects words, phrases, or clauses" | [Conjunction](https://en.wikipedia.org/wiki/Conjunction_(grammar)) |
| An interjection expresses a spontaneous feeling or reaction | "An interjection is a word or expression that occurs as an utterance on its own and expresses a spontaneous feeling, situation or reaction." | [Interjection](https://en.wikipedia.org/wiki/Interjection) |

## Reproduce

```bash
python3 tools/gen-combo-parts-of-speech.py
python3 tools/verify-parts-of-speech.py
python3 tools/render-parts-of-speech.py
```
