# Project memory — axomexam question bank audit

## The one rule that matters
A wrong answer in a vocabulary item is almost always **a distractor that is itself correct**. Reading a file does not find it
reliably; a lexicon does. `audit/vocab_check.py` (T1–T10) is the mandatory first step on every vocabulary file, and it exits
non-zero when a hard test fires. Do not start a batch without running it.

## Tools built here
- `audit/vocab_check.py` — WordNet battery: distractor==key, one headword/two keys, reused option sets, distractor contains
  headword, two options in one synset, lemma bridge (this is how `break` beside `demolish` was found), antonym keys without a
  link, answer printed in stem, second antonym. Needs `nltk` + `wordnet` + `omw-1.4` (already installed in this sandbox).
- `audit/wp.py` / `audit/verify_quotes.py` — quote verification; both accept `wiktionary.org` URLs as well as wikipedia
  (`site` argument), which is required for word senses.
- `audit/scan_quality.py` — deep-scan sheets must have **6 columns** and a per-item reasoning cell of ≥6 words, or it fails.

## Facts that cost time to learn
- WordNet has no synset link between headword and key for roughly **60 %** of adjective/derived-form items, so the corpus cannot
  confirm those; the reading pass carries them and catches what the corpus cannot (`abrupt` → `steep`).
- `TAUT_MAX = 100` in `audit_file.py`: naming the answer is only safe if the explanation is long enough to also say why.
- A defect found in one file of a family (adre-grade-3 synonyms ↔ assam-police-combo synonyms-antonyms) is nearly always
  present in the siblings — grep the word pair across `data/` immediately.
- Several vocabulary files copy the English word into the Assamese field; `LANG.option_0_untranslated` catches it, duplicate-option
  tests do not.

## Vocabulary banks (updated 2026-12-23, batch 834)
- `audit/vocab_check.py` needs `nltk` + wordnet; in a fresh sandbox install it (`pip install nltk`,
  `nltk.download('wordnet')`). It is the only check that catches a distractor sitting in the key's own synset
  (nursery/greenhouse) and a reused option set with two keys (T3).
- Definition banks: a key that no dictionary attests is a wrong key even when the idea is right
  (gigantocide→giganticide, hippocide→equicide). Then grep the spelling across the file: it is usually in
  other questions as a distractor.
- Use `wp.article(word, site='wiktionary')` and quote the entry's own definition line; `verify_quotes.py` accepts
  wiktionary URLs. `deep_check.py` only inspects wikipedia.org URLs, so a wiktionary-sourced bank reports NOENTRY —
  that is expected, not a defect.
- `verified_coverage.py` names verified files `<exam>-<topic>-<parent>-<base>` where exam is the folder three levels
  above the question file (general-english here), not the top exam folder.
- `report.py` diffs against HEAD; after the batch is committed, rebuild with `--base <pre-batch rev>`.
- Rearrangement items (`options` are index codes like `4-1-2-3`): the distractors are rotations of the key, so
  prove a key by composing *all four* orders. Two recurring defects there: the sentence-final full stop / danda
  attached to one fixed part (lands mid-sentence), and explanations that only restate the code. `vocab_check` T3
  fires on the whole file as a false positive (the option set is the 24 permutation codes).
