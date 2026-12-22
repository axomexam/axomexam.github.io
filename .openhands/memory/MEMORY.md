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
