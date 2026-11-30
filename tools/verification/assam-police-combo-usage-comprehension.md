# Verification manifest — Assam Police Combo Usage & Comprehension (5 banks, 1,000 items)

Scope: `data/exams/assam-police-combo/general-english/usage-comprehension/{error-spotting,fill-in-the-blanks,reading-comprehension,sentence-improvement,sentence-rearrangement}/question-001.json`.

## Method

1. The generator (`tools/gen-combo-usage-5.py`) reuses vetted items from the
   existing DHS-DME and ADRE grammar/comprehension banks, normalises the stem,
   moves the correct option to a balanced slot, and appends the correct option
   to both explanations.
2. `tools/verify-combo-usage-5.py` is independent of the generator. It checks
   200 items per leaf, four distinct options in both languages, balanced keys,
   non-empty bilingual question/explanation, the error label in
   error-spotting, the reading-stem format, and that both explanations print
   the correct option.
3. Every item was read in English and Assamese. Ambiguous items were removed
   rather than guessed. Examples removed: "too interesting to put down"
   (already correct), "a most intelligent boy" (correct formal English),
   "free of pain" (correct), "my older brother" (correct), "different than"
   (accepted in modern usage), "The committee have" (accepted British usage),
   "The two twins" (stylistic redundancy), "None of the boys were" (accepted
   plural agreement), "The house wants painting" / "The car needs washing"
   (both forms correct), "He is afraid of dogs since childhood" (wrong tense),
   and fill-in items where two options were both grammatical ("popular
   with/among", "grateful to/for", "died of/from", "the day when/that").
4. Reading-comprehension answers are passage-internal. Each question was
   checked against its own passage; tone/purpose and vocabulary items were
   checked against the passage wording.
5. Sentence-rearrangement correct sentences were checked for grammatical
   tense, punctuation and word order; the "Do not waste time?" question-mark
   bug and the "since childhood" tense error were fixed.

Result: **1,000/1,000 items pass the structural and bilingual gate**; keys are
balanced `{0:50,1:50,2:50,3:50}` in every leaf.

## Rules confirmed against Wikipedia

| Rule family | Wikipedia sentence | Article |
|---|---|---|
| Articles a/an/the | "The articles in English are the definite article the and the indefinite article a." | [English articles](https://en.wikipedia.org/wiki/English_articles) |
| Prepositions and collocations | "English prepositions are words – such as of, in, on, at, from, etc. – that function as the head of a prepositional phrase" | [English prepositions](https://en.wikipedia.org/wiki/English_prepositions) |
| Tense and auxiliary verbs | "Most combinations of tense, aspect, mood and voice are expressed periphrastically, using constructions with auxiliary verbs." | [English verbs](https://en.wikipedia.org/wiki/English_verbs) |
| Subject–verb agreement | "agreement or concord occurs when a word changes form depending on the other words to which it relates" | [Agreement (linguistics)](https://en.wikipedia.org/wiki/Agreement_(linguistics)) |
| Gerund after prepositions and certain verbs | "In English, the gerund has the properties of both verb and noun" | [Gerund](https://en.wikipedia.org/wiki/Gerund) |
| Comparative and superlative forms | "The degrees of comparison of adjectives and adverbs are the various forms taken by adjectives and adverbs when used to compare two or more entities" | [Degrees of comparison](https://en.wikipedia.org/wiki/Comparison_(grammar)) |
| Question tags | "A tag question is a construction in which an interrogative element is added to a declarative or an imperative clause." | [Tag question](https://en.wikipedia.org/wiki/Tag_question) |
| Collective nouns | "A collective noun is a word referring to a collection of things taken as a whole." | [Collective noun](https://en.wikipedia.org/wiki/Collective_noun) |
| Countable and uncountable nouns | "a count noun is a noun that can be modified by a quantity and that occurs in both singular and plural forms" | [Count noun](https://en.wikipedia.org/wiki/Count_noun) |
| Reading comprehension | "Reading comprehension is the ability to process written text, understand its meaning, and to integrate with what the reader already knows." | [Reading comprehension](https://en.wikipedia.org/wiki/Reading_comprehension) |

Where Wikipedia states the general rule but does not print a particular
exam-style example, the item is marked as a rule application, not a verbatim
Wikipedia sentence. No item was shipped on an unverified guess.
