# Project memory — axomexam question bank audit

## The one rule that matters
A wrong answer in a vocabulary item is almost always **a distractor that is itself correct**. Reading a file does not find it
reliably; a lexicon does. `audit/vocab_check.py` (T1–T10) is the mandatory first step on every vocabulary file, and it exits
non-zero when a hard test fires. Do not start a batch without running it.

## Numeric files (2026-12-30): recompute, then measure the prose
- Solve every row from its stem (`audit/{alpha,mens,boats,ci,lcm,ages}.py`), then write the working with
  `audit/gen_*.py`. Keys hold far more often than not; the defects are in the **options** (trailing `.0`, minus
  signs, invalid `0` as a divisor), the **stems** (duplicate rows, the answer printed in the stem, no integer
  solution) and the **prose** (one thin line, templated).
- Two standing gates: `audit/numtrace.py` re-evaluates every "expression = value" and every "N = prime factors"
  in the English text; `audit/skeleton.py` fails a file whose biggest digit-stripped skeleton covers >20% of rows.
- Prose rules that follow: write arithmetic with `=` (so it can be checked) but write algebra with the word
  "equals" (`4s + 6 = 3(s + 6)` makes the checker read "6 = 3"); name each wrong option by the quantity it equals;
  give Assamese its own working line, not just "the answer is X".
- Detail and per-batch numbers: `.openhands/memory/2026-12-30.md`.

## Tools built here
- `audit/vocab_check.py` — WordNet battery: distractor==key, one headword/two keys, reused option sets, distractor
  contains headword, two options in one synset, lemma bridge (`break` beside `demolish`), antonym keys without a
  link, answer printed in stem. Needs `nltk` + `wordnet` + `omw-1.4`.
- `audit/wp.py` / `audit/verify_quotes.py` — quote verification; both accept `wiktionary.org` URLs as well as wikipedia
  (`site` argument), which is required for word senses.
- `audit/scan_quality.py` — deep-scan sheets must have **6 columns** and a per-item reasoning cell of ≥6 words, or it fails.

## Facts that cost time to learn
- WordNet has no synset link between headword and key for roughly **60 %** of adjective/derived-form items, so the corpus cannot
  confirm those; the reading pass carries them and catches what the corpus cannot (`abrupt` → `steep`).
- `TAUT_MAX = 100` in `audit_file.py`: naming the answer is only safe if the explanation is long enough to also say why.
- A defect found in one file of a family (adre-grade-3 synonyms ↔ assam-police-combo synonyms-antonyms) is nearly always
  present in the siblings — grep the word pair across `data/` immediately.

## Vocabulary banks
Moved to `.openhands/memory/2026-12-30.md` (the batch-834 vocabulary banks). Read it there when a file needs
a region or festival vocabulary list.
## Explanation batches in the Gondi/Assamese-style literature files (added 2026-12-25)
- Write facts as **part modules**: `factsNNN.py` merges `fNNN_*.py` (`R`, `X`, `C`) at import.
  Shell heredocs of 40 long Assamese strings fail silently — use the file editor and pass parts.
- Compose, never hand-write, the rejection sentence: read the row's real wrong options so the text
  cannot desync from the option list; apply through `audit/render.py` and re-run `audit_file.py`.
- `verified_coverage.py` now tries `verified-<grade>-<exam>-<parent>-<base>.json` first; the exam
  folder alone is not unique (adre-grade-3 and adre-grade-4 collide).
- Rows built on a title no Wikipedia article carries (e.g. a "Phool" collection for Raghunath
  Choudhury) are wrong keys, not weak sources. as.wikipedia is good for Assamese book lists.
- Contested "first X" titles (Kaniyar Kirtan 1861 vs Ram Navami 1857 for the first Assamese drama)
  must leave the stem, not be explained away.

## Session 2026-12-25 (late) — batches 963, 964
- 963 government-schemes 206 q: 18 duplicate rows repaired in place (R59), 2 unverifiable amounts
  replaced by page-settled facts, 3 answer-in-stem stems. 224 corrections.
- 964 awards-honours 112 q: 1 duplicate, 1 loose stem, 2 answer-in-stem. 116 corrections.
- Push counter still 5/100 (wrong answers) — neither file had a wrong key.
- Reusable: close_NNN.py must be checked for P and VER paths after the sed copy (cost two reruns).

- Figure banks (974 pattern-completion, closed 25 Dec 2026): the rule matcher reads the explanation
  wording, so text and matcher must change together. One item per drawn figure; dots join the shape
  that encloses them, loose dots cluster in 2D at 16 px. `audit/gate.sh <file> <base> <batch>`.
- Writing the explanation and the proof must stay in lockstep: produce text by template that contains
  the exact words the matcher tests, then verify with the checker, then rebuild the scan.

## RRB NTPC authored sets

- Sets 16-18 (three uploaded papers) live in `tools/rrb-ntpc-extra2/p{2,3}_*.py`;
  generator concatenates modules, banks are 30/30/40 per paper, ids `rrb-ntpc-x2-<sec>-NNN`.
- `audit/audit_file.py`: explanations must exceed 100 chars (TAUT_MAX) in EN and AS when
  they contain the answer; identical bilingual options pass only without Latin letters.
- Never `git checkout --` a whole diff list to drop builder churn — it reverted an
  uncommitted generator patch and the banks. Filter by explicit paths.

## Gate-tool quirks (learned batch 1205, 2026-12-29)
- `no_removal.py --base` is a **git revision** (`origin/main`), never a snapshot path — a path
  prints "OK (new file)" and proves nothing.
- `verify_quotes.py` needs a **top-level `quote`** and `source` as the **URL string**; a missing
  top-level quote is silently skipped, so assert OK count == row count.
- `mkscan.py` reads `verified['questions']`; `verified_coverage.py` reads `confirmed`. Write both.
- `wp.article()` + `plain()` can drop whole sentences (templates/citations); numbers in Wikipedia
  often come from `{{cvt}}`. Join literal halves with `...` inside a quote rather than inventing text.
- Batch 1250 (2026-12-29): rrb-ntpc mathematics/decimals-fractions closed; 1 wrong key fixed (row 13).
- Batch 1288 (2026-12-29): dhs-dme-technical general-knowledge/assam-history closed; 1 wrong key (Bamuni Konwar = Sudangpha, not Rajeswar Singha), 4 rows reworded for lack of a source.
- GK batches: keep per-row (fact, contrast, check, url, quote) in `audit/factsNNNN.py`; the verified file, ledger and explanations all build from it.
- Gate quirks found: the answer word must match the option spelling exactly (Ratnapala vs Ratna Pala → EXPL.en_off_topic); a year-answer row must not name other years in the AS explanation (EXPL.as_year_conflict).
- `data/exams/dhs-dme-technical/general-knowledge/{assam-history,geography}/` are hub folders that also hold an unlisted question-001.json; the sync now skips such a bank with a warning. Publishing them is an owner decision.
- 2026-12-29/30: batches 1330-1335 closed locally (economics, geography, indian-history,
  analytical/non-verbal/verbal reasoning) — dhs-dme complete, 104 pending. Push held by owner.
- crosscheck A on relation/direction rows: reword the stem (male parent, top of the map,
  sunrise/pole-star), never move the key. answer_positions MAX_RUN=5, so a 6-block
  A,B,C,D rotation must be broken with one swap per block.
- Assamese words with apostrophes break single-quoted heredocs; emit data modules with %r.

## Question bank audit (axomexam)
- One file = one batch, smallest pending first. Per batch: verified-<slug>.json, ledger-<batch>.json, deep-scan-<batch>.md,
  report-batch-<batch>.md, one AGENTS.md row, then all gates, then commit locally (never push).
- Hand written explanation shards: audit/<pfx>N-<batch>.py holding R[int row] = (en, as); a small generator writes them
  into the JSON through audit/render.save. Assamese numerals must be translated with str.maketrans before writing.
- crosscheck A fires when the stem itself names the answer; repair the stem, never the key.
- Coverage truth comes from audit/coverage.py --check, not from globbing data/exams.
- 1373 (indian-history), 1374 (awards-honours) and 1375 (international-organizations, 327 q) closed 2026-12-30;
  1375 awaits the owner's push. Batch 1375 lessons are in the daily log: a bank with parallel sections repeats
  the same fact (34 rows), the Assamese stems can be mistranslations even when the explanations pass, and
  counts that change (ASEAN 11 since Oct 2025) must be re-read on Wikipedia.

## Embedded-figure banks (batch 1388, 2026-12-30)
A shape-in-a-drawing row is sound only when **exactly one** of its four option shapes can be traced. The check is
`audit/fig_shapes.py`: parse `<line>`/`<polygon>`, merge vertices (tol 1.2), split segments at crossings, enumerate
simple cycles of 3-6 edges, classify by side lengths + interior angles, then close the set (square ⇒ rectangle,
rhombus, parallelogram; rectangle ⇒ parallelogram). A row that offers two of those on one drawing has two answers.
Repair order that works: (1) re-point the key to a shape the drawing holds, (2) relabel colliding options to shapes
the drawing does not hold (`audit/fix-embedded.py`), (3) prune strokes, (4) rebuild the drawing as the key shape
woven into a 7/8-sided frame (`audit/weave-embedded.py` — carry two of the shape's sides out to the frame, or the
answer is obvious). Explanations are generated per row from measured facts (stroke count, crossings, side lengths,
position, option letter) — anything less fails `scan_quality` as a reused cell.
Trap: an option labelled `rhombus` drawn as a rotated square is really a **square**; 21 rows had that.
## axomexam audit (current)
- Live state 2026-12-30: 5 batches closed (1373b indian-history 629, 1374b awards-honours 315, 992b bihu 150,
  993b folk-dances 150, 995b sankardeva-madhabdeva 150). Open: **994b literature-awardees**, 50/150 done.
- Remaining queue: 32 template files, ~7,660 rows. Batch closes only when the whole file is clean.
- Gate traps worth remembering: (1) the Assamese danda `।` is U+0964, inside the Devanagari block — never scan
  `[\u0900-\u097F]`, use `script_check.py`; (2) `en_off_topic` fires when the explanation does not mention the
  option's exact spelling (Brajavali not Brajabuli) or omits a qualifier the stem names ("the Dhemaji area");
  (3) when two rows in one file contradict each other, one key is wrong — the other rows decide which.
- Push needs the owner's PAT (sandbox token 403s); remove it from the remote URL right after pushing.
