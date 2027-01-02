# Question-bank audit rules

Single source of truth for the content audit of **axomexam** (`axomexam.github.io`).
This project runs for many days across many sessions. Read this file before doing
anything, and update the progress table at the bottom when a batch closes.

Repo root: the site repo. Working area: `audit/`.

---

## 1. Hard rules — never break these

| # | Rule |
|---|---|
| R1 | **One file = one batch.** A batch is not finished until the whole file passes the gate, however many questions it holds (largest file is 629). |
| R57 | **Full strict mode, zero wrong questions (owner rule, 19 December 2026).** Not one question may be wrong; take more time if needed. The gate passing is not the bar. For every question: (1) *mechanism test* — what does the page say causes the result? The key must name that mechanism, not merely a word that appears on the page (megaphone = impedance matching, not reflection); (2) *definition test* — does the unit or term measure the quantity the stem names? (decibel = sound level, sone = loudness); (3) *qualifier test* — all/solids/any/high/largest: the page must carry that scope, else add the qualifier (stretched string, iron, 20 °C, natural frequency, excessive); (4) *distractor test* — is a second option also true? (5) *figure test* — exact number and its condition (17.2 m, 5,120 m/s in iron, 65-70 dB conversation); (6) *duplicate test* — is the same fact already asked in the file? make this one cover a different sourced fact; (7) *explanation test* — states the mechanism, not the answer again, in EN and AS. If any item cannot be settled with a quoted sentence, the question is not done: search wider, then reword the stem to the fact the page carries. Never keep a textbook figure no page states. Batch 485 first passed with 1 wrong key and 33 wording rows; the strict pass found **4 wrong keys** (megaphone, loudness unit, concert-hall reverberation, shehnai) because the first pass only matched answer words. |
| R54 | **Nothing leaves the site. Correct, never delete.** A question, an option, a file or a count is never removed, and a defective stem is fixed in its own slot: same topic, same four options, same position. The old wording is not lost either, because every stem rewrite is written to `audit/verified-<stem>.json` under `corrections[]` with `was` and `now`. Prove it with `python3 audit/no_removal.py --base <rev>`, which fails if any file lost a question or an option. Batches 157-167: 11 files, 27 stems rewritten, 0 questions and 0 options lost. |
| R55 | **"Unverified" is not a resting place.** A claim parked as unverified is unfinished work, and parking it is how a wrong answer hides. Across batches 143-174, 99 claims were parked and, when they were finally checked, **8 of them were wrong answers**: Durjaya was Ratnapala's capital and not Brahmapala's (170, three questions), the Phulaguri peasants were taxed on betel leaf and areca nut and not on opium, the police did fire at Phulaguri on 19 October 1861, and the first tea garden at Chabua belongs to 1837 and not 1835. Every parked claim now carries a verdict in `audit/verified-<stem>.json`: `confirmed` with the source line, `corrected` with what it became, `attributed` where the explanation now calls the claim tradition or inference, or `dropped_from_key` where the slot asks something sourced instead. `python3 audit/unverified_check.py` fails while any claim is still open, and a batch is not reported as done while it does. |
| R56 | **A page title that does not load is not a missing fact.** `python3 audit/wp.py "<article>"` fails on a title that does not exist, and treating that as "no source" is what fed R55. `python3 audit/wsearch.py "<phrase>"` asks the full-text search API and names the article that carries the phrase, which is how the Kamarupa inscriptions table settled the Bargaon and Guwakuci grants in one call. Search the text before declaring a claim unsourced, and search the Assamese Wikipedia (`as.wikipedia.org`) for Assamese literature, where the English one has no coverage. |
| R2 | **No question is ever removed.** Do not delete a question, do not reduce the count, do not swap one question for an unrelated one. Fix in place. |
| R3 | **Answer and explanation are audited together.** A correct answer with a stale, tautological or wrong explanation is a failure. Never report a question as fixed if its explanation was not checked. |
| R4 | **Never push.** No `git push`, no PR, no remote write. Leave changes in the working tree. The owner pushes. |
| R5 | **Every batch ends with a report**: how many questions were audited, corrected, left alone, and removed (must be 0), plus a row per fix saying what was wrong and what it became. |
| R6 | **Push cadence is the owner's call.** He pushes after 100 **wrong answers** accumulate. Only a question whose answer or fact is wrong counts. Rewriting an explanation, aligning an answer with its option or fixing Assamese digits does not count, however many of them a batch needs. Do not push on his behalf. |
| R7 | **Both languages or nothing, on every file.** English and Assamese question, options, answer and explanation must all be present and **equally correct**. A fix made in one language and not the other is an unfinished fix, not a smaller one. Tested by R12. |
| R8 | **Source every factual change.** No correction without a citable source. If no source supports the claim, do not invent one — rewrite the explanation to say what is traditional and what is sourced, or ask the owner. |
| R9 | **Never change the file format.** Key order, indent, escaping and the trailing newline stay exactly as in git HEAD. The prerendered pages and Googlebot read these files. Content changes only. |
| R10 | **"Wrong" means factually wrong.** A short or tautological explanation is not a wrong question. Never report edited as wrong. Count factual errors separately from explanation quality, or the owner cannot trust the numbers. |
| R11 | **Order of work: answer first, explanation second.** Fix the answer if it is wrong, then make sure the explanation argues for *that* answer. The first sentence of an explanation states the claim of the stored correct answer. A wrong option may appear only as an explicit contrast ("Mula Gabharu, by contrast, fought the Mughals"). An explanation that is long, non-tautological and still describes a different option is a failure. Checked by `EXPL.*_year_conflict` (hard fail) and `--advice` (human review). |
| R12 | **Bilingual parity, every question, every file.** The `en` and `as` sides carry the same claim, the same facts and the same source. Assamese is written as Assamese, not as a shortened translation of the English. In every batch `EN changed` must equal `AS changed`; a mismatch means one side was skipped. Verify with the command in section 3.1, never from memory. |
| R13 | **No file and no question is skipped.** Every JSON file that holds questions ends up with exactly one ledger, and every question inside it is looked at — the gate walks the whole file, so `PASS` means all of them, never a sample. Pending work is never reported as done. |
| R15 | **High-risk answers are verified against a source, and the check is recorded.** An answer that is a year, a number, a proper noun, or a "first / largest / only / oldest" claim must be confirmed in a fetched source, not from memory. Write the result to `audit/verified-<file-stem>.json` with the URL and a one-line note. "It looked right" is not verification: batch 6 passed its first pass with 0 errors and then yielded 3 real ones once the 163 high-risk answers were actually checked. |
| R14 | **Check coverage before choosing a batch, and after closing one.** `python3 audit/coverage.py --next` names the next file; `--check` proves no file was audited twice, no ledger went stale and no file named by a ledger has vanished. Never re-audit a file that already has a ledger. If a second pass is genuinely needed, say why in the ledger and raise its batch number. |
| R22 | **A title, epithet or founder claim needs a source before it stays.** Two titles in `bhakti-sufi-movements.json` - "Sultan-ul-Tariqat" and "Malik-ul-Ulama" for Bahauddin Zakariya - appear in no source I could find, while the record shows Iltutmish gave him "Shaikh-ul-Islam". Sufi hagiography is full of invented titles, so a title that cannot be sourced is replaced with one that can, not kept on the assumption that an exam book once said it. The same applies to founders: Radhasoami was keyed to Tulsi Sahib, but the movement was founded by Shiv Dayal Singh in Agra in 1861. |
| R35 | **An estimate has a unit and a period.** `british-economic-land-policies.json` gave Naoroji's drain as 15 million pounds a year; his book gives 200 to 300 million in total. A total turned into an annual figure is a different claim, and a wrong one. |
| R42 | **A famous title usually belongs to one campaign.** Rajendra I was given Gangaikonda for the Sri Vijaya voyage; the title comes from the Gangetic expedition. When a king carries several titles, match each title to its own war. |
| R53 | **The Wikipedia API works and must be used. `python3 audit/wp.py "<article>" --grep <term>`.** It needs a `User-Agent` header, which is why an early attempt returned 403 and was mistaken for a blocked network. `prop=extracts` returns only the lead of a long page, so the helper fetches the full wikitext with `action=raw`; a fact buried in a table is invisible otherwise. Every high-risk answer must be fetched this way and the URL recorded in `audit/verified-<file-stem>.json`. Recording `"source": null` is not verification and breaks R15 and AGENTS.md. Batches 88 and 94 were first signed off without URLs and had to be retrofitted. |
| R52 | **Run `python3 audit/crosscheck.py` on every batch, not once in a while.** It carries memory-free rules, answer printed in the stem, stem year against answer year, negative stem with a positive answer, and two options word-for-word identical. The duplicate-option rule found 28 broken maths questions that a per-question read had passed, because each option looks reasonable on its own. Report its counts with every batch. |
| R51 | **Check the file's key shape before writing a fix.** Batch 92's cross-file repair added `question_en` keys to a file that uses nested `q.en`, which the format check caught at once. Read `list(q.keys())` against `git show HEAD:` first, then write. |
| R50 | **An unverifiable title is a defect, not a fact.** Fourteen questions in batch 90 rest on titles that are not in the canon, and six of the file's own answers already said the work may not exist. Writing a confident explanation around such a title would manufacture knowledge. List it as unverifiable and say so in the report. |
| R49 | **A contested figure is flagged, not silently kept or silently changed.** Bakhtiyar's cavalry is 1,000 in some accounts and 10,000 in others, and batch 89 recorded the uncertainty in the verification file instead of guessing. The ledger carries a `contested` count so the doubt is visible. |
| R48 | **Do not write long digit strings in an explanation.** The year check reads any four digits as a year, so `1,210,854,977` turns into the fragments 210, 854 and 977 and trips a false year conflict. Write `1.21 billion` instead. |
| R47 | **The answer field must equal the option text exactly.** A trailing full stop, a `।` in Assamese or a short paraphrase breaks the match, and thirty-nine questions in batch 87 failed on nothing else. The richer wording belongs in the explanation, never in the answer field. |
| R46 | **Read the question against its own answer.** Four of the five errors in batch 81 were questions that asked one thing and answered another. If the stem and the key do not describe the same thing, the question is wrong even when the fact in the key is true. |
| R45 | **A thing filed under the wrong category is a wrong answer.** The Gam Kharu sat in the neck-ornament list and in the bracelet question at once, a dance was offered as a craft, and brass was placed in a silk town. When two questions describe the same object differently, one of them is wrong. |
| R44 | **A count that changes must be re-read, not remembered.** `classical-languages-literature-india.json` still said six classical languages after five more were added in October 2024, which put Assamese, the language of this site, off its own list. Any question that counts a list has to be checked against the current list. |
| R43 | **A tribal dance name that appears in no source is a guess, not a fact.** Five answers in `classical-folk-dances-assam.json` carried dance names no article records, and one turned the goddess Maroi into a community. When a form cannot be found, rebuild the question on a documented form from the same article rather than leaving an invented name. |
| R41 | **A folk form described by its occasion can hide what it is.** `charyapada-folk-songs.json` called Kushan a song for grinding paddy, when Kushan is a Rajbongshi folk drama of the Ramayana. For a named folk form, find the form before the occasion: drama, work song, lullaby, lament. |
| R40 | **Earliest claims usually stop one author short.** `charit-puthis-early-prose.json` named the Katha Guru Charit as the first Assamese prose, but Gopala Charana Dwija's Bhaktiratnakar-katha came before it. A claim about the first anything needs the source to say "first", not just "early". |
| R39 | **An answer must not contradict its option.** On the named-key shape the gate compares answer to option and `cag.json` failed it three times, so those were aligned and the terse 'No' option was written out. On the letter-key shape the answer body is a fuller sentence and the gate compares the option to itself, so a longer answer is allowed, but every one must be read against its option: `capital-money-markets-sebi.json` has 35 such expansions and all 35 were checked. |
| R38 | **A coup read backwards flips two questions.** `burmese-invasions.json` had Chandrakanta deposed in 1819 when the Burmese had removed Purandar and put Chandrakanta back. One event, two questions wrong in opposite directions. When a sequence reverses who lost and who gained, check both sides. |
| R37 | **One wrong entity can be wrong in three ways.** The Tripura Buranji had the wrong author, the wrong century and the wrong purpose in the same question. When a question names a text, a person and a date, check all three: finding one error does not mean the rest are right. |
| R36 | **Some terms are invented.** Two entries in `british-economic-land-policies.json`, the Nij and Chukaniti tea leases and a Tanka revenue system, appear in no source at all. If a term cannot be found, it did not exist: replace the question rather than polishing it. |
| R34 | **A ruler is not a period.** `british-conquest-plassey-buxar.json` said one Burmese king fought all three Anglo-Burmese Wars; the three wars fell under three different reigns. Check that the person named was actually in power at each date the question covers. |
| R33 | **Count the true options, not just the keyed one.** `british-annexation.json` asked when Upper Assam came under British rule and offered both "later than 1828" and "after 1838", which were both true. A question with two true options is broken even when the key points at one of them. |
| R32 | **North and south bank are not interchangeable.** `brahmaputra-barak-valley.json` put the Manas on the south bank and said the north bank had fewer tributaries, when the Subansiri, Manas and Sankosh all enter from the north. For any river question, ask which bank before asking which river. |
| R31 | **A wrong number at one level feeds every total above it.** The Assam-Bangladesh border was given as 21 km, so the state's international total came out as 288 km. The real figures are 262 km and 529 km. Fix the input before you fix the sum. |
| R30 | **Check which committee did what.** Two questions credited the Tarapore Committee with current account convertibility. Its mandate was capital account convertibility, and India took on the current account in 1994 through the IMF Article VIII obligations. Committee names are the easiest thing in economics to attach to the wrong reform. |
| R29 | **Check the father against the son.** Five questions in `koch-kingdom.json` gave Biswa Singha the birth name Haria Mandal. Hariya Mandal was his father; the king was born Bisu. A name attached to the wrong generation survives because it looks like the right family. |
| R28 | **A story can survive in exam books while appearing in no source.** `kamata-khen-kingdom.json` had six questions on Hari Mandal killing the governor Danyal. Danyal is documented and so is his appointment; Hari Mandal appears nowhere, and the sourced account has Danyal's son succeeding him. When a cluster names a person no source mentions, the cluster is the defect. |
| R26 | **A right year can carry a wrong event.** `kachari-kingdom.json` was right that 1536 mattered, but it said the Ahoms killed the Kachari king that year. Khunkhara fled with his son; the king who died was Detchung, the vassal the Ahoms had installed and who then rebelled. Check what happened, not only when. |
| R27 | **When sources disagree on a date, ask about the part they agree on.** Krishnachandra is given as 1774-1813 in some places and 1790-1813 in others, so the two questions that used his reign now key on 1813, the end year, which every source gives. |
| R24 | **A name that only late manuscripts carry is not a fact.** `chutiya-kingdom.json` built nine questions on Nitipal, Ratnadhwajpal and Dharmadhwajpal, names from the Chutiyar Rajar Vamsavali, a text the sources call spurious. The Buranjis do not mention Nitipal and the last king attested by inscriptions is Dhirnarayan. Where a name survives only in late tradition, either ask what the tradition says (a true question about a text) or switch to the attested name. Never present the traditional name as the historical fact. |
| R25 | **A file can be built on a swapped-in fact.** Three questions in `chutiya-kingdom.json` gave the Chutiyas a descent from Bhima through Ghatotkacha, a claim that belongs to other royal families and appears nowhere in the Chutia sources. When a whole cluster of questions rests on one claim, check that claim before fixing the individual questions, because the cluster is the defect. |
| R23 | **A question whose own answer says "no such thing exists" is broken.** Q47 asked which saint was linked to the "Dasamukha" doctrine and the keyed answer read "No such doctrine is central". Q32 asked who composed the Hamzanama and the keyed answer described a collection instead of a person. Rewrite the stem so the keyed answer is a real answer to a real question. |
| R21 | **The answer statement must state the answer.** The `a` field is what a student reads after answering, so it must describe the correct option and must not describe a different option instead. Q33 of `software-os.json` keyed freeware while its `a` field read "Shareware is free to try, usually for a limited time", which teaches the wrong term. When the `a` field and the key disagree, decide which one the stem actually supports, then make the stem, the `a` field and the explanation agree. Do not flip the key to match a stray `a` field. |
| R58 | **One file, one audit, no chunks (owner rule, 24 December 2026).** The chunk protocol is withdrawn: a file is never split into 30- or 50-question chunks, and "30 of 280 done" is not a status worth reporting. Take the file, finish it in one sitting however long that takes, and inside that one pass the order is fixed: (1) wrong answers first — derive every key and correct the wrong ones; (2) verify every question and answer on Wikipedia, English first and Assamese where the English page has no coverage, one row per question in `audit/verified-<stem>.json`; (3) rewrite every weak explanation at **35 words minimum in English and 35 in Assamese** — a tautology, a stub or a template is a defect; (4) fix structural defects in the same pass (answer in the stem, negative stem, duplicate options, second true option, duplicate fact, missing Assamese gloss, answer positions). Only then the file-level gates, blind pass, ledger, verified file, deep scan and report. |
| R59 | **A duplicate is replaced, never removed (owner rule, 24 December 2026).** The question count of a file never falls: a duplicated fact is repaired in its own slot by rewriting the question into a **same-type question on a different fact**, taken from **another verified source**, so the site never shows the same fact twice. The new fact carries its own article and sentence in `audit/verified-<stem>.json`, and it must be free of error like any other key. Deleting the second question, dropping an option or shortening the file is not a repair. |
| R60 | **Every explanation names all three wrong options (owner rule, 29 December 2026).** A four-option row has one right option and three wrong ones, so an explanation that contrasts only two of them leaves the third unexplained and the student cannot tell why it fails. The shape is fixed: the rule or fact that decides the key, then each of the three wrong options with the meaning or claim it would carry instead, then a Check line. The owner caught this in batches 1243-1246, where the first pass named two, and every row in those four files was rewritten to name three. A template that says "the other options" without naming them all is a defect. |
| R20 | **An explanation that repeats the answer teaches nothing.** "Ctrl + S saves the file" is the question read back. A usable explanation says what the mechanism is and what the neighbouring option does instead: "Ctrl + S saves the current document, and if it has never been saved it opens Save As so a name and folder can be chosen." The gate enforces 90 characters English and 70 Assamese, and refuses an explanation that restates the answer while under 100 characters; R58 raises the bar to **35 words in each language**. Rewrite the explanation, do not pad it. |
| R19 | **A technical term in the Assamese field is written in Assamese script with the English kept in brackets.** "Antivirus" copied into `as` is not a translation. Write `এণ্টিভাইৰাছ (Antivirus)`, which satisfies the script rule and still names the technology exactly. A token that carries a digit and no spaces - `3G`, `F12`, `POP3`, `.mp3`, a sample password - is data, not prose, and is exempt from the check. Years stay in ASCII digits even inside Assamese text. |
| R18 | **A formula file is audited by recomputing it, not by reading it.** For a mathematics note, every worked example is evaluated in Python and every formula is checked against its standard form. The numbers and the formula tokens of the two languages are compared as well, because a translation can carry a wrong exponent while the prose still reads correctly. A batch with nothing to correct is a valid outcome and is recorded with zero corrections rather than with invented ones. |
| R17 | **Two file shapes exist and both must be audited.** A multiple-choice file stores `options` and `correct`, so the answer is one option and the checks compare the explanation against it. An article file stores only `q`, `a` and `explanation`, where `a` is a long body in both languages; there is no correct index, so the gate reads the body from `q.a`, skips the option checks, and R16 does not apply. Never add options to an article file to satisfy the gate, and never strip options from a bank. |
| R16 | **The correct answer must be spread across A, B, C and D.** A bank whose answer is always the same letter can be scored without knowing the subject. Every file audited **from batch 26 onward** is checked with `python3 audit/answer_positions.py <file>`, and the batch does not close until it passes: with 20 or more questions, no index may hold more than 40% of the answers, every index must hold at least 10%, and no index may repeat more than 5 times in a row. If a file fails, run `--rebalance`, which permutes the options of a question and moves `correct` to the new position of the same option text — the question, the answer text and the explanation never change, only the order of the choices. Article files carry no multiple-choice index at all, so the checker prints `NOT APPLICABLE` for them and they pass. Batches 1-25 were closed before this rule existed and are **not** reopened for it. |

---

## 2. Batch workflow

```bash
# 0. pick the next file from the registry, never from memory
python3 audit/coverage.py --next
python3 audit/coverage.py --check      # exit 1 if a file was done twice

# 1. see what is broken in the file
python3 audit/audit_file.py <path> --check

# 2. fix answers, options, explanations — in place, no deletions
#    write a small throwaway script in /tmp, run it, delete it

# 3. re-run the gate until it exits 0
python3 audit/audit_file.py <file> --check --advice

# 3b. answer positions must be spread (R16, batch 26 onward)
python3 audit/answer_positions.py <file>            # add --rebalance if it fails

# 3c. after a rebalance the gate must still pass
python3 audit/audit_file.py <file> --check

# 4. generate the report (diff against git HEAD, never hand-written)
python3 audit/report.py <path> --batch <N> > audit/report-batch-<NN>.md

# 5. verify the high-risk answers and record it (R15)
#    audit/verified-<file-stem>.json

# 6. write the ledger entry
#    audit/ledger-<file-stem>.json

# 7. update the progress table at the bottom of this file

# 8. prove the registry is still honest
python3 audit/coverage.py --check

# 9. prove nothing was removed (R54) — same file counts, same option counts
python3 audit/no_removal.py --file <path> --base HEAD

# 10. prove every question in the file has a source entry in its verified file
python3 audit/verified_coverage.py <path> --check

# 11. superlatives — note the --dir: the default tree is data/content/gk, not the
#     mock-test tree these batches live in
python3 audit/superlatives.py --dir data/mock-test/gk --glob '**/*.json'
```

Do not close a batch with the gate failing. Do not report a batch from memory —
the report must come from `report.py` so it matches the diff exactly.

---

## 3. The gate (`audit/audit_file.py`)

```bash
python3 audit/audit_file.py <file>          # report only
python3 audit/audit_file.py <file> --check  # exit 1 if anything fails
```

### Checks

| Code | Meaning |
|---|---|
| `STRUCT.options_N` | option count is not 4 |
| `STRUCT.option_as_missing` | an option has no Assamese text |
| `STRUCT.correct_unresolved` | `correct` index missing or out of range |
| `STRUCT.answer_en_ne_option` | `answer_en` does not equal the chosen option text |
| `STRUCT.answer_as_ne_option` | `answer_as` does not equal the chosen option text |
| `EXPL.en_missing` / `EXPL.as_missing` | explanation missing in that language |
| `EXPL.en_tautology` / `EXPL.as_tautology` | explanation restates the answer and is under 100 chars |
| `EXPL.en_too_short` | English explanation under 90 chars |
| `EXPL.as_too_short` | Assamese explanation under 70 chars |
| `EXPL.as_stub_of_en` | Assamese explanation under 50% of the English length |
| `EXPL.en_year_conflict` / `EXPL.as_year_conflict` | the explanation is dated differently from the answer |
| `EXPL.en_off_topic` | **advisory** — the explanation may not be about the answer |
| `EXPL.en_credits_wrong_option` | **advisory** — the explanation may be arguing for a wrong option |
| `LANG.question_en_missing` / `LANG.question_as_missing` | question text missing |
| `LANG.option_N_untranslated` | option Assamese is identical to English and is not numeric |
| `LANG.as_stray_matra_*` | a combining mark sits after a space (broken Assamese) |
| `LANG.as_non_ascii_digits` | Assamese text uses ০–৯ instead of ASCII 0–9 (owner rule) |
| `META.total_questions` | `total_questions` field disagrees with the real count |
| `FORMAT.serialization_differs` | indent, escaping or trailing newline differs from git HEAD |
| `FORMAT.top_level_keys` | top-level key order changed |
| `FORMAT.question_keys` | per-question key order changed |
| `FORMAT.option_keys` | option key order changed |

### Writing files back

Never `json.dump` with your own settings. Use the helper, which reuses the
indent and trailing newline the file already had:

```python
import sys
sys.path.insert(0, 'audit')
from write_json import write

doc = json.load(open(path, encoding='utf8'))
# ...edit doc['questions']...
write(path, doc)
```

### Advisory mode

Some questions are worth a human look but cannot decide pass or fail on their
own: a keyword test cannot tell "X, not Y" from "Y", and short answers like
`Rice` or `Ahom` have no distinctive word to match. Those two codes are
advisory. They never fail the gate; they print only when asked:

```bash
python3 audit/audit_file.py <file> --check --advice
```

Read that list by hand every batch and answer one question for each entry:
**does the explanation argue for the stored correct answer?** Batch 2 Q69 was
found this way — the answer was "secretary of the royal government" while the
explanation described "commander-in-chief".

A gate that cries wolf gets ignored, and then the real bug slips through. That
is why these are advisory and not failures.

### 3.1 Bilingual parity — run before closing any batch

Same condition, same correctness, both languages, every file. Two layers:

**Layer 1 — the gate.** It already fails on an Assamese explanation that is
missing, too short, a tautology or a stub of the English (`EXPL.as_*`), on an
untranslated option (`LANG.option_N_untranslated`), on a broken matra
(`LANG.as_stray_matra_*`), on Bangla digits (`LANG.as_non_ascii_digits`) and on
a year conflict (`EXPL.as_year_conflict`).

**Layer 2 — parity of the edit itself.** The gate cannot know whether a fix was
applied to both sides, because after a one-sided edit the untouched side may
still be valid. So measure it:

```bash
python3 - <<'EOF'
import json, subprocess
P = '<file>'
old = json.loads(subprocess.check_output(['git', 'show', f'HEAD:{P}']).decode())['questions']
new = json.load(open(P, encoding='utf8'))['questions']
en = sum(1 for o, q in zip(old, new) if o['explanation']['en'] != q['explanation']['en'])
as_ = sum(1 for o, q in zip(old, new) if o['explanation']['as'] != q['explanation']['as'])
print('EN changed', en, '| AS changed', as_,
      '| parity', 'OK' if en == as_ else 'BROKEN')
EOF
```

`parity BROKEN` means one language was left behind. Never close a batch on
BROKEN, and never report it as done.

An Assamese tautology is not a translation problem, it is a content problem:
the Assamese answer string is often nearly identical to a one-line Assamese
explanation, so a literal translation of a thin English sentence fails again.
Write the Assamese side with its own supporting fact. In batch 6, 14 questions
had to be fixed twice for exactly this reason, and only the Assamese check
caught it.

### 3.2 Coverage — no file skipped, no question skipped

The gate proves a *file* is finished. It says nothing about whether the file was
ever opened. That is what the registry is for, and it reads only the ledgers:

```bash
python3 audit/coverage.py             # audited vs pending, and the next files
python3 audit/coverage.py --done      # which files are closed, with batch numbers
python3 audit/coverage.py --next      # the next file to open
python3 audit/coverage.py --check     # exit 1 on duplicates or stale ledgers
```

A file counts as audited when a ledger names it **and** the ledger's question
count still matches the file. That second condition matters: if a file grows
after it was audited, the ledger goes `STALE` and the file returns to pending,
because the new questions were never looked at.

`--check` fails on three things, each of which has already caused a repeated or
missed batch somewhere:

| Problem | Why it matters |
|---|---|
| `DUPLICATE ledger` | two ledgers claim the same file — the batch was redone |
| `STALE ledger` | the file changed after the audit — questions were added unseen |
| `MISSING file` | a ledger points at a path that no longer exists |

Measured 2026-12-15:

```
audited files            174      8136 questions
pending files           1198    111719 questions
total question files    1372    119855 questions
```

The total matches the repo inventory in section 6, which is the check that the
registry is reading the whole library and not a corner of it.

### Wrong answers since the last push

The owner's rule: nothing is pushed per batch. One push carries every finished
batch once 100 wrong answers have piled up since the previous push.

```
wrong answers since the last push     0 of 100
batches waiting to be pushed          0   (pushed in batches 859 to 892, PR #144)
last push                             PR #144 (batches 859 to 892, 107 wrong answers)
previous push                         PR #143 (batches 840 to 858, 101 wrong answers)
```

### A good explanation

**Hard rule (from batch 742 onward, at the owner's instruction): an explanation is
never shorter than 35 words in English AND 35 words in Assamese.** The 90/70-character
gate in `audit_file.py` is only the floor; 35 words is the working standard, and the
prose must read like a teacher wrote it, not like a template filled in. Check with:

```bash
python3 audit/exp_length.py <file>          # reports every explanation under 35 words
```

What 35 words buys: the rule in words, the substitution with the actual numbers, what
each wrong option actually is (the leftover, the percentage read as a quantity, the
reversed ratio, the doubled answer), and the answer named at the end. Say why a
distractor is tempting, not merely that it is wrong.

State the reason, then a supporting fact the reader did not have. Example:

> Charaideo, near present-day Sibsagar, was built as the capital in 1253. Even
> after the Ahom kings shifted their capital many times, Charaideo stayed the
> symbolic centre of Ahom rule.

Not acceptable:

> Charaideo was the first capital of the Ahom kingdom.

---

## 4. Report (`audit/report.py`)

```bash
python3 audit/report.py <file> --batch <N> > audit/report-batch-<NN>.md
```

Diffs the working file against `git HEAD` and emits: summary counts, every
answer/option change, every explanation change with old and new text, and the
verification command. **`Questions removed` must always read 0.**

---

## 5. The batch report — fixed format

Every batch ends with this, in this order. No other shape.

```markdown
## Batch N — <file>

| | |
|---|---|
| Scanned | X questions |
| **Factual errors** | **Y** |
| Structural (answer ≠ option) | S |
| Explanations improved (quality only) | E |
| Questions edited | Y+S+E overlap |
| Already correct | Z |
| Removed | 0 |
| Bilingual parity | EN E / AS E — OK |

### What was wrong

| Problem | Count |

### What I fixed

| Q# | Was | Now | Source |

### Running total

SINCE LAST PUSH: T / 100     (wrong answers only)
```

Rules for the numbers:

- **Scanned** = every question in the file, always the full count.
- **Factual errors** = the answer or a stated fact was wrong. This is the only
  number the owner cares about, and the only one that counts toward the push.
- **Structural** = `answer_en`/`answer_as` did not equal the chosen option.
- **Explanations improved** = the fact was already right; the explanation was a
  tautology or too short. Useful work, but not an error.
- **Questions edited** = how many questions changed, whichever category. This is
  NOT the error count. Reporting it as "wrong" is the mistake that was made in
  batch 3.
- **Already correct** = passed the gate with no edit.
- **Removed** must be 0.
- **Bilingual parity** comes from the command in section 3.1. Both numbers must
  match. `BROKEN` means one language was left behind and the batch is not done.
- **SINCE LAST PUSH** comes from `python3 audit/progress.py`, never from memory.

Then close the batch:

```bash
python3 audit/progress.py      # shows the counter and the push reminder
```

### Push cycle

| Step | Action |
|---|---|
| 1 | `progress.py` prints `PUSH TIME` once the count of **wrong answers** passes 100. Structural repairs and explanation rewrites are printed for the record and never added to the counter. |
| 2 | Tell the owner to push. Do not push. |
| 3 | Owner pushes |
| 4 | `python3 audit/progress.py --mark-pushed` |
| 5 | Counter resets to 0, work continues with the next batch |

A batch already carried by a push stops counting toward the next threshold, so
the counter always shows only the work not yet pushed.

---

## 6. Repo facts (measured 2026-12-15)

| Library | Path | Files | Questions |
|---|---|---|---|
| Practice Q&A | `data/content` | 335 | 20,891 |
| Exam books | `data/exams` | 637 | 78,638 |
| Current affairs | `data/current-affairs` | 45 | 2,702 |
| Trending | `data/trending-topics` | 2 | 250 |
| Mock test | `data/mock-test` | 248 | 6,200 |
| Exam mock sets | `data/exam-mock-sets` | 105 | 11,174 |
| **Total** | | **1,372** | **119,855** |

Deduplicated site total: **107,762**.

### File size distribution

| Size | Files |
|---|---|
| 1–50 | 636 |
| 51–100 | 386 |
| 101–200 | 222 |
| 201–400 | 115 |
| 400+ | 13 |

Median 56, max 629 (`data/exams/adre-grade-4/social-studies/indian-history/question-001.json`).

### Five JSON shapes — the audit must handle all of them

| Shape | Where | Format |
|---|---|---|
| Flat | `data/content` (16,868) | `question_en/as`, `answer_en/as`, `options:[{en,as}]`, `correct: int` |
| Split | `data/content` (2,680) | `q{en,as}`, `a{en,as}`, `options:{en:[],as:[]}`, `correct:"a"` |
| Exam | `data/exams`, `data/mock-test`, `data/exam-mock-sets` (96,007) | `q{en,as}`, `options:[{en,as}]`, `correct: int`, **no answer field — the option at `correct` is the answer** |
| Reasoning | `data/content/reasoning` (1,481) | `options:[{option:"A",en,as}]`, `a:"A"` |
| Flashcard | `data/current-affairs` (2,702) | `question_en/as`, `answer_en/as`, no options |

Most files wrap the list: `{ title, subject, language_pair, total_questions, question_format, generated, questions: [...] }`.
**Preserve the wrapper when writing.** Only replace the `questions` array and update `total_questions`.

---

## 7. Sources

| Priority | Source |
|---|---|
| 1 | `en.wikipedia.org` via the API — `action=query&prop=extracts&explaintext=1` |
| 2 | `as.wikipedia.org` for Assamese-specific topics |
| 3 | Official sites (`assam.gov.in`), NCERT, Britannica |
| 4 | Owner-provided books or PDFs |

Notes:
- Tavily web search quota runs out. Wikipedia's API is free and unlimited — prefer it, and it gives an exact citable URL per fix.
- Assam-specific facts (Ahom history, Assamese literature) are thin on English Wikipedia. If a fact cannot be sourced, say so in the explanation instead of asserting it.

---

## 8. Assamese — mistakes made before, do not repeat

| Mistake | Correct |
|---|---|
| `সুকাফা ে` — e-kar detached after a space | `সুকাফাই` |
| Writing `১২২৮`, `১৯৯৬`, `১৮২৬` in Assamese text | ASCII digits everywhere: `1228`, `1996`, `1826`. Owner rule, see `AGENTS.md` |
| Changing English option text but leaving the old Assamese label | Always write **all four** Assamese option labels fresh when options change |
| Translating a proper noun inconsistently across a file | Pick one form and reuse it |
| Assamese explanation much shorter than the English one | Same facts in both, roughly the same length. `AS_RATIO` fails anything under half the English length |
| Editing the English explanation and leaving the Assamese one alone | Run the parity check in 3.1. `EN changed` must equal `AS changed` |
| Translating a thin English sentence literally into Assamese | A literal translation inherits the thinness and fails `EXPL.as_tautology` again. Give the Assamese side its own supporting fact |
| Translating an answer's spelling inconsistently (`Barbarua` / `Borbarua`, `হিউৱেন` / `হিউয়েন`) | Pick one form per file and reuse it in question, options, answer and explanation |

The gate now catches the stray-matra case. It cannot catch a wrong-but-valid
Assamese label, so **re-read every option pair after changing options**.

---

## 9. Things that already went wrong (avoid a repeat)

| What happened | Lesson |
|---|---|
| Replaced 5 questions instead of fixing them | Violates R2. Restored them; fix in place, always. |
| Wrote only the `questions` array and lost the file wrapper | Preserve the document wrapper. |
| Left 19 questions with tautological explanations and called the batch done | That is exactly what R3 exists for. Run the gate, not your memory. |
| Reported "batch complete" before running the gate | The report comes from `report.py`, never from memory. |
| Ran a heredoc that silently failed to create the script | Verify the script exists before trusting its output. |
| Used Assamese digits `১২২৮` in 25 rewrites, breaking the owner's numeral rule that was already in `AGENTS.md` | **Read `AGENTS.md` before editing content.** The gate now checks it too. |
| Added a trailing newline to every file rewritten, changing the byte layout Googlebot reads | Use `audit/write_json.py`. The gate now fails on any serialisation difference. |
| Batch 2 Q69 had a correct answer ("secretary of the royal government") but an explanation describing "commander-in-chief", a duty that was not even an option | R11. The agreement checks now flag it, and the explanation was rewritten to argue for the stored answer. |
| Reported "20 wrong out of 35" in batch 3 when only 4 answers were actually wrong; the other 16 were short or tautological explanations plus added dates | R10. Separate factual errors from explanation quality. The owner verified with Google and found 5, not 20, which destroyed trust in the whole report. |

---

## 10. Where things live

```
audit/
  RULES.md                  this file
  audit_file.py             the gate
  report.py                 report generator (git diff based)
  write_json.py             format-preserving writer — use this, never json.dump
  coverage.py               file registry: audited vs pending, no repeats
  progress.py               running counter between pushes
  progress.json             push cycle state (threshold, cycles, settled batches)
  ledger-<file-stem>.json   machine-readable record per file
  verified-<file-stem>.json high-risk answers checked against a source, with URLs
  report-batch-<NN>.md      human-readable report per batch
```

Ledger entry shape:

```json
{
  "batch": 1,
  "file": "data/content/gk/ahom-foundation.json",
  "questions": 70,
  "gate": "PASS (70/70)",
  "summary": {
    "scanned": 70,
    "wrong_found": 3,
    "fixed": 3,
    "already_correct": 6,
    "removed": 0,
    "factual_wrong": 3,
    "structural_fixes": 1,
    "question_level_fixes": 4,
    "explanation_rewrites": 63,
    "total_corrections": 64
  },
  "sources": ["https://en.wikipedia.org/wiki/Sukapha"]
}
```

---

## 11. Progress

| Batch | File | Q | Factual | Structural | Explan. | Removed | Gate | Parity | Report |
|---|---|---|---|---|---|---|---|---|---|
| 1 | `ahom-foundation.json` | 70 | 3 | 1 | 63 | 0 | PASS | OK 63/63 | `report-batch-01.md` |
| 2 | `ahom-administration.json` | 90 | 8 | 3 | 84 | 0 | PASS | OK 84/84 | `report-batch-02.md` |
| 3 | `ahom-dynasty-architecture-assam.json` | 35 | 4 | 0 | 20 | 0 | PASS | OK 20/20 | `report-batch-03.md` |
| 4 | `ahom-mughal-conflicts.json` | 70 | 1 | 0 | 63 | 0 | PASS | OK 63/63 | `report-batch-04.md` |
| 5 | `ancient-art-arch-lit.json` | 51 | 1 | 0 | 45 | 0 | PASS | OK 45/45 | `report-batch-05.md` |
| 6 | `ancient-assam.json` | 300 | 3 | 0 | 121 | 0 | PASS | OK 121/121 | `report-batch-06.md` |
| 7 | `ancient-cave-temple-architecture-india.json` | 30 | 3 | 0 | 26 | 0 | PASS | OK 26/26 | `report-batch-07.md` |
| 8 | `ancient-inscriptions.json` | 30 | 6 | 19 | 10 | 0 | PASS | OK 10/10 | `report-batch-08.md` |
| 9 | `ancient-society-admin.json` | 30 | 0 | 17 | 5 | 0 | PASS | OK 5/5 | `report-batch-09.md` |
| 10 | `ancient-sources.json` | 25 | 0 | 2 | 25 | 0 | PASS | OK 25/25 | `report-batch-10.md` |
| 11 | `ancient-india.json` | 350 | 0 | 0 | 295 | 0 | PASS | OK 295/295 | `report-batch-11.md` |
| 12 | `article-371b-assam-accord.json` | 25 | 1 | 3 | 22 | 0 | PASS | OK 22/22 | `report-batch-12.md` |
| 13 | `arunodoi-era-missionaries.json` | 43 | 1 | 0 | 16 | 0 | PASS | OK 16/16 | `report-batch-13.md` |
| 14 | `advent-of-europeans.json` | 50 | 2 | 0 | 50 | 0 | PASS | OK 50/50 | `report-batch-14.md` |
| 15 | `agriculture-tea-rice-jute-silk.json` | 26 | 0 | 0 | 24 | 0 | PASS | OK 24/24 | `report-batch-15.md` |
| 16 | `asam-sahitya-sabha-journals.json` | 35 | 1 | 12 | 33 | 0 | PASS | OK 33/33 | `report-batch-16.md` |
| 17 | `assam-act-east-border-trade.json` | 35 | 2 | 0 | 7 | 0 | PASS | OK 7/7 | `report-batch-17.md` |
| 18 | `assam-agriculture-horticulture.json` | 35 | 1 | 0 | 20 | 0 | PASS | OK 20/20 | `report-batch-18.md` |
| 19 | `assam-allied-primary-activities.json` | 35 | 4 | 0 | 13 | 0 | PASS | OK 13/13 | `report-batch-19.md` |
| 20 | `assam-budget-flagship-schemes.json` | 35 | 1 | 0 | 33 | 0 | PASS | OK 33/33 | `report-batch-20.md` |
| 21 | `assam-floods-erosion-ecology.json` | 35 | 0 | 0 | 31 | 0 | PASS | OK 31/31 | `report-batch-21.md` |
| 22 | `assam-macro-profile-demographics.json` | 35 | 3 | 0 | 21 | 0 | PASS | OK 21/21 | `report-batch-22.md` |
| 23 | `assam-manufacturing-msme-handloom.json` | 35 | 3 | 0 | 30 | 0 | PASS | OK 30/30 | `report-batch-23.md` |
| 24 | `assam-minerals-oil-gas-coal.json` | 35 | 6 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-24.md` |
| 25 | `assam-power-energy-sector.json` | 35 | 4 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-25.md` |
| 26 | `assam-tea-sericulture.json` | 35 | 4 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-26.md` |
| 27 | `assam-tourism-banking.json` | 35 | 2 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-27.md` |
| 28 | `assam-transport-logistics-nw2.json` | 35 | 4 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-28.md` |
| 29 | `assam-unemployment-industrial-lag.json` | 35 | 2 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-29.md` |
| 30 | `assamese-literature-buranjis-culture.json` | 35 | 9 | 0 | 35 | 0 | PASS | OK 35/35 | `report-batch-30.md` |
| 31 | `articles/computer.json` | 16 | 5 | 0 | 0 | 0 | PASS | OK 16/16 | `report-batch-31.md` |
| 32 | `articles/english.json` | 20 | 4 | 0 | 0 | 0 | PASS | OK 20/20 | `report-batch-32.md` |
| 33 | `articles/gk.json` | 26 | 18 | 0 | 0 | 0 | PASS | OK 26/26 | `report-batch-33.md` |
| 34 | `articles/math.json` | 14 | 0 | 0 | 0 | 0 | PASS | OK 14/14 | `report-batch-34.md` |
| 35 | `articles/reasoning.json` | 14 | 2 | 0 | 0 | 0 | PASS | OK 14/14 | `report-batch-35.md` |
| 36 | `articles/science.json` | 18 | 4 | 0 | 0 | 0 | PASS | OK 18/18 | `report-batch-36.md` |
| 37 | `computer/cyber-security.json` | 75 | 0 | 0 | 0 | 0 | PASS | OK 72/72 | `report-batch-37.md` |
| 38 | `computer/dbms-number-shortcuts.json` | 68 | 0 | 0 | 0 | 46 | PASS | OK 68/68 | `report-batch-38.md` |
| 39 | `computer/fundamentals-hardware.json` | 69 | 0 | 0 | 0 | 6 | PASS | OK 69/69 | `report-batch-39.md` |
| 40 | `computer/ms-office-suite.json` | 99 | 0 | 0 | 0 | 60 | PASS | OK 99/99 | `report-batch-40.md` |
| 41 | `computer/networking-internet.json` | 92 | 0 | 0 | 0 | 17 | PASS | OK 92/92 | `report-batch-41.md` |
| 42 | `computer/software-os.json` | 70 | 0 | 0 | 0 | 9 | PASS | OK 70/70 | `report-batch-42.md` |
| 43 | `gk/atmosphere-layers-winds-cyclones.json` | 30 | 0 | 0 | 0 | 30 | PASS | OK 29/30 | `report-batch-43.md` |
| 44 | `gk/bhakti-sufi-movements.json` | 50 | 3 | 0 | 0 | 14 | PASS | OK 50/50 | `report-batch-44.md` |
| 45 | `gk/bhauma-asura-dynasty.json` | 20 | 4 | 3 | 0 | 20 | PASS | OK 20/20 | `report-batch-45.md` |
| 46 | `gk/bihu-festival.json` | 4 | 1 | 3 | 0 | 1 | PASS | OK 4/4 | `report-batch-46.md` |
| 46 revisit | `gk/bihu-festival.json` | 25 | 0 | 0 | 4 | 0 | PASS | OK 25/25 | [Expansion](report-bihu-festival-expansion.md) |
| 47 | `gk/danava-dynasty.json` | 18 | 0 | 8 | 0 | 18 | PASS | OK 18/18 | `report-batch-47.md` |
| 48 | `gk/chutiya-kingdom.json` | 40 | 9 | 40 | 0 | 40 | PASS | OK 38/40 | `report-batch-48.md` |
| 49 | `gk/kachari-kingdom.json` | 40 | 8 | 40 | 0 | 40 | PASS | OK 39/40 | `report-batch-49.md` |
| 50 | `gk/kamata-khen-kingdom.json` | 40 | 11 | 40 | 0 | 40 | PASS | OK 40/40 | `report-batch-50.md` |
| 51 | `gk/koch-kingdom.json` | 60 | 8 | 60 | 0 | 60 | PASS | OK 59/60 | `report-batch-51.md` |
| 52 | `gk/bop-forex-reserves-india.json` | 35 | 2 | 35 | 0 | 35 | PASS | OK 32/35 | `report-batch-52.md` |
| 53 | `gk/borders-interstate-international-assam.json` | 26 | 8 | 26 | 0 | 26 | PASS | OK 26/26 | `report-batch-53.md` |
| 54 | `gk/brahmaputra-barak-valley.json` | 26 | 5 | 26 | 0 | 26 | PASS | OK 26/26 | `report-batch-54.md` |
| 55 | `gk/brahmaputra-river.json` | 50 | 0 | 50 | 0 | 50 | PASS | OK 50/50 | `report-batch-55.md` |
| 56 | `gk/british-annexation.json` | 50 | 2 | 50 | 0 | 50 | PASS | OK 50/50 | `report-batch-56.md` |
| 57 | `gk/british-conquest-plassey-buxar.json` | 70 | 1 | 70 | 0 | 70 | PASS | OK 70/70 | `report-batch-57.md` |
| 58 | `gk/british-economic-land-policies.json` | 70 | 6 | 1 | 0 | 5 | PASS | OK 69/70 | `report-batch-58.md` |
| 59 | `gk/buranjis-historical-chronicles.json` | 41 | 10 | 41 | 0 | 41 | PASS | OK 41/41 | `report-batch-59.md` |
| 60 | `gk/burmese-invasions.json` | 55 | 4 | 55 | 0 | 55 | PASS | OK 54/55 | `report-batch-60.md` |
| 61 | `gk/cag.json` | 25 | 0 | 25 | 0 | 25 | PASS | OK 25/25 | `report-batch-61.md` |
| 62 | `gk/capital-money-markets-sebi.json` | 35 | 0 | 35 | 0 | 35 | PASS | OK 35/35 | `report-batch-62.md` |
| 63 | `gk/central-flagship-welfare-schemes.json` | 35 | 0 | 35 | 0 | 35 | PASS | OK 35/35 | `report-batch-63.md` |
| 64 | `gk/charit-puthis-early-prose.json` | 37 | 2 | 37 | 0 | 37 | PASS | OK 37/37 | `report-batch-64.md` |
| 65 | `gk/charyapada-folk-songs.json` | 37 | 3 | 37 | 0 | 37 | PASS | OK 37/37 | `report-batch-65.md` |
| 66 | `gk/chola-south-kingdoms.json` | 59 | 3 | 59 | 0 | 59 | PASS | OK 59/59 | `report-batch-66.md` |
| 67 | `gk/citizenship.json` | 25 | 0 | 25 | 0 | 25 | PASS | OK 25/25 | `report-batch-67.md` |
| 68 | `gk/civil-disobedience-cunningham.json` | 45 | 0 | 45 | 0 | 45 | PASS | OK 45/45 | `report-batch-68.md` |
| 69 | `gk/classical-folk-dances-assam.json` | 35 | 5 | 35 | 0 | 35 | PASS | OK 35/35 | `report-batch-69.md` |
| 70 | `gk/classical-folk-dances-india.json` | 30 | 0 | 30 | 0 | 30 | PASS | OK 30/30 | `report-batch-70.md` |
| 71 | `gk/classical-languages-literature-india.json` | 30 | 1 | 30 | 0 | 30 | PASS | OK 30/30 | `report-batch-71.md` |
| 72 | `gk/climate-monsoon-floods-assam.json` | 26 | 0 | 26 | 0 | 26 | PASS | OK 26/26 | `report-batch-72.md` |
| 73 | `gk/climate-monsoon-soils-india.json` | 35 | 0 | 35 | 0 | 35 | PASS | OK 35/35 | `report-batch-73.md` |
| 74 | `gk/commercial-banking-npa-inclusion.json` | 35 | 0 | 0 | 0 | 9 | PASS | OK 35/35 | `report-batch-74.md` |
| 75 | `gk/constitutional-developments-acts.json` | 70 | 1 | 70 | 0 | 70 | PASS | OK 70/70 | `report-batch-75.md` |
| 76 | `gk/core-industries-make-in-india.json` | 35 | 1 | 35 | 0 | 26 | PASS | OK 35/35 | `report-batch-76.md` |
| 77 | `gk/court-scientific-literature.json` | 40 | 3 | 40 | 0 | 23 | PASS | OK 40/40 | `report-batch-77.md` |
| 78 | `gk/crafts-bell-metal-brass-cane-bamboo-assam.json` | 35 | 4 | 35 | 0 | 31 | PASS | OK 35/35 | `report-batch-78.md` |
| 79 | `gk/crops-kharif-rabi-cash-india.json` | 35 | 2 | 35 | 0 | 35 | PASS | OK 35/35 | `report-batch-79.md` |
| 80 | `gk/dams-river-projects-india.json` | 35 | 4 | 35 | 0 | 35 | PASS | OK 35/35 | `report-batch-80.md` |
| 81 | `gk/delhi-sultanate.json` | 52 | 5 | 52 | 0 | 33 | PASS | OK 52/52 | `report-batch-81.md` |
| 82 | `gk/demographics-hdi-census-india.json` | 35 | 0 | 0 | 0 | 20 | PASS | OK 35/35 | `report-batch-82.md` |
| 83 | `gk/demography-population-density-literacy-assam.json` | 26 | 0 | 0 | 0 | 24 | PASS | OK 26/26 | `report-batch-83.md` |
| 84 | `gk/digital-infrastructure-fintech-india.json` | 35 | 0 | 0 | 0 | 7 | PASS | OK 35/35 | `report-batch-84.md` |
| 85 | `gk/directive-principles-fundamental-duties.json` | 25 | 0 | 25 | 0 | 21 | PASS | OK 25/25 | `report-batch-85.md` |
| 86 | `gk/dwarf-planets-asteroids-comets-meteors.json` | 25 | 0 | 0 | 0 | 11 | PASS | OK 25/25 | `report-batch-86.md` |
| 87 | `gk/early-anti-british-revolts.json` | 45 | 0 | 39 | 39 | 45 | PASS | OK 45/45 | `report-batch-87.md` |
| 88 | `gk/demography-census-sexratio-literacy-india.json` | 35 | 0 | 0 | 0 | 35 | PASS | OK 35/35 | `report-batch-88.md` |
| 89 | `gk/early-invasions.json` | 40 | 0 | 27 | 27 | 24 | PASS | OK 40/40 | `report-batch-89.md` |
| 90 | `gk/early-modern-novels-poems-drama.json` | 37 | 1 | 0 | 1 | 25 | PASS | OK 37/37 | `report-batch-90.md` |
| 91 | `gk/early-poets-translations.json` | 37 | 0 | 0 | 0 | 34 | PASS | OK 37/37 | `report-batch-91.md` |
| 92 | `gk/earth-layers-plates-volcanoes.json` | 30 | 0 | 0 | 0 | 30 | PASS | OK 30/30 | `report-batch-92.md` |
| 93 | `gk/earth-rotation-revolution-seasons.json` | 25 | 0 | 3 | 3 | 12 | PASS | OK 12/12 | `report-batch-93.md` |
| 94 | `gk/eci-state-ec.json` | 25 | 0 | 2 | 2 | 20 | PASS | OK 20/20 | `report-batch-94.md` |
| 95 | `gk/emergency-provisions.json` | 25 | 0 | 0 | 0 | 10 | PASS | OK 10/10 | `report-batch-95.md` |
| 96 | `gk/energy-renewable-nonrenewable-india.json` | 35 | 4 | 0 | 2 | 35 | PASS | OK 35/35 | `report-batch-96.md` |
| 97 | `gk/executive-president-governor-pm-cm.json` | 25 | 0 | 0 | 0 | 22 | PASS | OK 22/22 | `report-batch-97.md` |
| 98 | `gk/fairs-festivals-intangible-heritage-india.json` | 30 | 0 | 0 | 0 | 30 | PASS | OK 30/30 | `report-batch-98.md` |
| 99 | `gk/fall-of-kamarupa.json` | 15 | 2 | 4 | 2 | 12 | PASS | OK 12/12 | `report-batch-99.md` |
| 100 | `gk/freedom-struggle.json` | 30 | 0 | 0 | 0 | 1 | PASS | OK 1/1 | `report-batch-100.md` |
| 101 | `gk/finance-commission-state-fc.json` | 25 | 2 | 0 | 2 | 25 | PASS | OK 25/25 | `report-batch-101.md` |
| 102 | `gk/foreign-trade-fdi-wto-imf-wb.json` | 35 | 2 | 0 | 3 | 35 | PASS | OK 35/35 | `report-batch-102.md` |
| 103 | `gk/forest-types-area-assam.json` | 26 | 4 | 0 | 4 | 26 | PASS | OK 26/26 | `report-batch-103.md` |
| 104 | `gk/fundamental-rights.json` | 25 | 0 | 19 | 19 | 25 | PASS | OK 25/25 | `report-batch-104.md` |
| 105 | `gk/gandhian-era-movements.json` | 71 | 3 | 0 | 7 | 41 | PASS | OK 71/71 | `report-batch-105.md` |
| 106 | `gk/grasslands-agricultural-belts-world.json` | 30 | 2 | 0 | 2 | 30 | PASS | OK 30/30 | `report-batch-106.md` |
| 107 | `gk/green-revolution-msp-pds-subsidies.json` | 35 | 0 | 0 | 0 | 15 | PASS | OK 35/35 | `report-batch-107.md` |
| 108 | `gk/grouping-scheme-bordoloi.json` | 50 | 1 | 23 | 27 | 50 | PASS | OK 50/50 | `report-batch-108.md` |
| 109 | `gk/gupta-empire.json` | 50 | 0 | 0 | 0 | 33 | PASS | OK 50/50 | `report-batch-109.md` |
| 110 | `gk/handlooms-silk-textiles-assam.json` | 35 | 4 | 0 | 5 | 35 | PASS | OK 35/35 | `report-batch-110.md` |
| 111 | `gk/handlooms-textiles-crafts-india.json` | 30 | 0 | 0 | 0 | 30 | PASS | OK 30/30 | `report-batch-111.md` |
| 112 | `gk/hills-karbi-dima-hasao.json` | 26 | 2 | 0 | 4 | 26 | PASS | OK 26/26 | `report-batch-112.md` |
| 113 | `gk/historical-background-making-sources.json` | 25 | 0 | 26 | 0 | 25 | PASS | OK 25/25 | `report-batch-113.md` |
| 114 | `gk/historical-temple-architecture-assam.json` | 35 | 5 | 0 | 7 | 35 | PASS | OK 35/35 | `report-batch-114.md` |
| 115 | `gk/india-agriculture-cropping-patterns.json` | 35 | 1 | 2 | 3 | 21 | PASS | OK 35/35 | `report-batch-115.md` |
| 116 | `gk/india-allied-sectors-dairy-fisheries.json` | 35 | 2 | 0 | 2 | 35 | PASS | OK 35/35 | `report-batch-116.md` |
| 117 | `gk/indigenous-tribal-traditions-customs-assam.json` | 35 | 4 | 0 | 5 | 35 | PASS | OK 35/35 | `report-batch-117.md` |
| 118 | `gk/indus-valley-civilization.json` | 53 | 0 | 0 | 0 | 43 | PASS | OK 53/53 | `report-batch-118.md` |
| 119 | `gk/industrial-belts-borders-frontiers-india.json` | 70 | 2 | 0 | 3 | 70 | PASS | OK 70/70 | `report-batch-119.md` |
| 120 | `gk/industrial-policies-1991-reforms.json` | 35 | 1 | 1 | 3 | 17 | PASS | OK 35/35 | `report-batch-120.md` |
| 121 | `gk/industries-refineries-tea-gardens.json` | 26 | 0 | 0 | 0 | 23 | PASS | OK 26/26 | `report-batch-121.md` |
| 122 | `gk/inflation-price-indices-cpi-wpi.json` | 35 | 1 | 1 | 2 | 13 | PASS | OK 35/35 | `report-batch-122.md` |
| 123 | `gk/international-border-lines-world.json` | 30 | 3 | 0 | 3 | 30 | PASS | OK 30/30 | `report-batch-123.md` |
| 124 | `gk/jainism-buddhism.json` | 55 | 0 | 0 | 0 | 55 | PASS | OK 55/55 | `report-batch-124.md` |
| 125 | `gk/jonaki-era-romantic-movement.json` | 38 | 6 | 1 | 7 | 26 | PASS | OK 38/38 | `report-batch-125.md` |
| 126 | `gk/judiciary-supreme-court-high-courts-subordinate.json` | 25 | 2 | 0 | 2 | 21 | PASS | OK 25/25 | `report-batch-126.md` |
| 127 | `gk/later-mughals-regional-states.json` | 51 | 8 | 0 | 8 | 40 | PASS | OK 51/51 | `report-batch-127.md` |
| 128 | `gk/latitudes-longitudes-equator-idl.json` | 25 | 0 | 0 | 0 | 15 | PASS | OK 25/25 | `report-batch-128.md` |
| 129 | `gk/legal-officers-attorney-general-advocate-general.json` | 25 | 0 | 0 | 0 | 17 | PASS | OK 25/25 | `report-batch-129.md` |
| 130 | `gk/legislature-parliament-state-legislature.json` | 25 | 1 | 0 | 1 | 21 | PASS | OK 25/25 | `report-batch-130.md` |
| 131 | `gk/line-system-immigration.json` | 50 | 4 | 38 | 4 | 50 | PASS | OK 50/50 | `report-batch-131.md` |
| 132 | `gk/literary-awards-jnanpith-sahitya-akademi.json` | 20 | 1 | 0 | 1 | 20 | PASS | OK 20/20 | `report-batch-132.md` |
| 133 | `gk/mahajanapadas-magadha.json` | 50 | 0 | 0 | 0 | 41 | PASS | OK 50/50 | `report-batch-133.md` |
| 134 | `gk/major-ahom-rulers.json` | 70 | 2 | 11 | 7 | 70 | PASS | OK 70/70 | `report-batch-134.md` |
| 135 | `gk/major-festivals-fairs-assam.json` | 35 | 0 | 0 | 0 | 32 | PASS | OK 35/35 | `report-batch-135.md` |
| 136 | `gk/major-religions-philosophies-india.json` | 30 | 0 | 1 | 1 | 29 | PASS | OK 30/30 | `report-batch-136.md` |
| 137 | `gk/manuscript-paintings-mask-making-assam.json` | 35 | 3 | 0 | 5 | 26 | PASS | OK 35/35 | `report-batch-137.md` |
| 138 | `gk/maratha-empire-peshwas.json` | 51 | 4 | 0 | 7 | 41 | PASS | OK 51/51 | `report-batch-138.md` |
| 139 | `gk/mauryan-empire.json` | 51 | 0 | 0 | 0 | 37 | PASS | OK 51/51 | `report-batch-139.md` |
| 140 | `gk/medieval-assam.json` | 300 | 1 | 92 | 1 | 245 | PASS | OK 300/300 | `report-batch-140.md` |
| 141 | `gk/medieval-india.json` | 350 | 0 | 3 | 2 | 152 | PASS | OK 350/350 | `report-batch-141.md` |
| 142 | `gk/medieval-indo-islamic-structures.json` | 30 | 0 | 0 | 0 | 30 | PASS | OK 30/30 | `report-batch-142.md` |
| 143 | `gk/minerals-iron-coal-petroleum-bauxite-india.json` | 35 | 2 | 1 | 1 | 35 | PASS | OK 35/35 | `report-batch-143.md` |
| 144 | `gk/minerals-oil-belts-sea-routes-world.json` | 30 | 1 | 0 | 1 | 30 | PASS | OK 30/30 | `report-batch-144.md` |
| 145 | `gk/minerals-oil-gas-coal-limestone.json` | 26 | 3 | 2 | 1 | 26 | PASS | OK 26/26 | `report-batch-145.md` |
| 146 | `gk/moamoria-rebellion.json` | 55 | 5 | 20 | 3 | 55 | PASS | OK 55/55 | `report-batch-146.md` |
| 147 | `gk/modern-architecture-unesco-sites-india.json` | 30 | 5 | 0 | 7 | 30 | PASS | OK 30/30 | `report-batch-147.md` |
| 148 | `gk/modern-assam.json` | 300 | 6 | 0 | 1 | 300 | PASS | OK 300/300 | `report-batch-148.md` |
| 149 | `gk/modern-literature-major-writers.json` | 36 | 21 | 0 | 27 | 36 | PASS | OK 36/36 | `report-batch-149.md` |
| 150 | `gk/moon-phases-eclipses-tides.json` | 25 | 0 | 0 | 0 | 2 | PASS | OK 25/25 | `report-batch-150.md` |
| 151 | `gk/mountain-peaks-passes-india.json` | 35 | 5 | 0 | 6 | 35 | PASS | OK 35/35 | `report-batch-151.md` |
| 152 | `gk/mountains-deserts-islands-earthquakes.json` | 30 | 1 | 0 | 1 | 30 | PASS | OK 30/30 | `report-batch-152.md` |
| 153 | `gk/mountbatten-partition-independence.json` | 71 | 1 | 0 | 3 | 71 | PASS | OK 71/71 | `report-batch-153.md` |
| 154 | `gk/msme-handloom-psus-india.json` | 35 | 0 | 0 | 2 | 35 | PASS | OK 35/35 | `report-batch-154.md` |
| 155 | `gk/mughal-empire-admin.json` | 54 | 1 | 0 | 5 | 54 | PASS | OK 54/54 | `report-batch-155.md` |
| 156 | `gk/music-folk-instruments-assam.json` | 35 | 0 | 1 | 2 | 35 | PASS | OK 35/35 | `report-batch-156.md` |
| 157 | `gk/music-traditions-classical-folk-india.json` | 30 | 2 | 1 | 4 | 30 | PASS | OK 30/30 | `report-batch-157.md` |
| 158 | `gk/mythological-rulers.json` | 22 | 0 | 7 | 3 | 22 | PASS | OK 22/22 | `report-batch-158.md` |
| 159 | `gk/national-income-gdp-gnp-nnp.json` | 35 | 1 | 2 | 4 | 35 | PASS | OK 35/35 | `report-batch-159.md` |
| 160 | `gk/national-parks-wls-assam.json` | 26 | 3 | 0 | 4 | 26 | PASS | OK 26/26 | `report-batch-160.md` |
| 161 | `gk/national-parks-wls-biosphere-india.json` | 35 | 1 | 0 | 4 | 35 | PASS | OK 35/35 | `report-batch-161.md` |
| 162 | `gk/national-parks.json` | 60 | 0 | 0 | 0 | 60 | PASS | OK 60/60 | `report-batch-162.md` |
| 163 | `gk/nationalism-inc-formation.json` | 71 | 0 | 1 | 2 | 71 | PASS | OK 71/71 | `report-batch-163.md` |
| 164 | `gk/nebulae-blackholes-supernovae.json` | 25 | 0 | 0 | 2 | 25 | PASS | OK 25/25 | `report-batch-164.md` |
| 165 | `gk/neo-vaishnavite-movement.json` | 90 | 1 | 24 | 6 | 90 | PASS | OK 90/90 | `report-batch-165.md` |
| 166 | `gk/non-cooperation-assam.json` | 45 | 0 | 31 | 4 | 45 | PASS | OK 45/45 | `report-batch-166.md` |
| 167 | `gk/oceans-currents-trenches-rivers-lakes.json` | 30 | 0 | 0 | 2 | 30 | PASS | OK 30/30 | `report-batch-167.md` |
| 168 | `gk/origin-names-assam.json` | 20 | 0 | 13 | 3 | 20 | PASS | OK 20/20 | `report-batch-168.md` |
| 169 | `gk/paintings-murals-miniatures-india.json` | 30 | 1 | 0 | 2 | 30 | PASS | OK 30/30 | `report-batch-169.md` |
| 170 | `gk/pala-dynasty.json` | 35 | 2 | 26 | 8 | 35 | PASS | OK 35/35 | `report-batch-170.md` |
| 171 | `gk/panchayati-raj-municipalities.json` | 25 | 0 | 18 | 0 | 25 | PASS | OK 25/25 | `report-batch-171.md` |
| 172 | `gk/partition-bengal-swadeshi.json` | 70 | 1 | 0 | 11 | 70 | PASS | OK 70/70 | `report-batch-172.md` |
| 173 | `gk/partition-sylhet-referendum.json` | 50 | 0 | 40 | 3 | 50 | PASS | OK 50/50 | `report-batch-173.md` |
| 174 | `gk/peasant-uprisings.json` | 45 | 0 | 39 | 3 | 45 | PASS | OK 45/45 | `report-batch-174.md` |
| | **Total** | **8136** | **369** | **1905** | **3126** | **1006** | **174/174** | **OK 7625/7635** | |
| 1188 | `dhs-dme-technical/technical-science/physics/general-physics/question-001.json` | 30 | 1 explanatory fact, 0 wrong keys | 14 | 30 | 0 | PASS | OK 30/30 | `report-batch-1188.md` |
| 1189 | `dhs-dme-technical/technical-science/physics/gravitation/question-001.json` | 30 | 2 | 16 | 30 | 0 | PASS | OK 30/30 | `report-batch-1189.md` |
| 1190 | `dhs-dme-technical/technical-science/physics/heat-thermodynamics/question-001.json` | 30 | 5 | 24 | 30 | 0 | PASS | OK 30/30 | `report-batch-1190.md` |
| 1191 | `dhs-dme-technical/technical-science/physics/light-optics/question-001.json` | 30 | 2 | 24 | 30 | 0 | PASS | OK 30/30 | `report-batch-1191.md` |
| 1192 | `dhs-dme-technical/technical-science/physics/modern-nuclear-physics/question-001.json` | 30 | 8 | 19 | 30 | 0 | PASS | OK 30/30 | `report-batch-1192.md` |
| 1193 | `dhs-dme-technical/technical-science/physics/pressure-fluids/question-001.json` | 30 | 2 | 21 | 30 | 0 | PASS | OK 30/30 | `report-batch-1193.md` |
| 1194 | `dhs-dme-technical/technical-science/physics/simple-machines/question-001.json` | 30 | 5 | 13 | 30 | 0 | PASS | OK 30/30 | `report-batch-1194.md` |
| 1195 | `dhs-dme-technical/technical-science/physics/sound-waves/question-001.json` | 30 | 7 | 16 | 30 | 0 | PASS | OK 30/30 | `report-batch-1195.md` |
| 1196 | `dhs-dme-technical/technical-science/physics/units-measurement/question-001.json` | 30 | 5 | 10 | 30 | 0 | PASS | OK 30/30 | `report-batch-1196.md` |
| 1197 | `dhs-dme-technical/technical-science/physics/work-energy-power/question-001.json` | 30 | 4 | 20 | 30 | 0 | PASS | OK 30/30 | `report-batch-1197.md` |
| 1198 | `dhs-dme-technical/technical-science/physics/motion-force/question-001.json` | 32 | 4 | 23 | 32 | 0 | PASS | OK 32/32 | `report-batch-1198.md` |
| 1199 | `dhs-dme-technical/technical-science/physics/electricity-magnetism/question-001.json` | 43 | 6 | 21 | 43 | 0 | PASS | OK 43/43 | `report-batch-1199.md` |
| 1200 | `dhs-dme-technical/technical-science/chemistry/acids-bases-salts/question-001.json` | 31 | 9 | 19 | 31 | 0 | PASS | OK 31/31 | `report-batch-1200.md` |
| 1220 | `dhs-dme-technical/technical-science/nursing-paramedical/community-health-nursing/question-001.json` | 50 | 8 | 14 | 50 | 0 | PASS | OK 50/50 | `report-batch-1220.md` |
| 1221 | `dhs-dme-technical/technical-science/nursing-paramedical/first-aid-emergency/question-001.json` | 50 | 13 | 20 | 50 | 0 | PASS | OK 50/50 | `report-batch-1221.md` |
| 1222 | `dhs-dme-technical/technical-science/nursing-paramedical/fundamentals-nursing/question-001.json` | 50 | 11 | 16 | 50 | 0 | PASS | OK 50/50 | `report-batch-1222.md` |
| 1223 | `dhs-dme-technical/technical-science/nursing-paramedical/health-programmes-assam/question-001.json` | 50 | 10 | 17 | 50 | 0 | PASS | OK 50/50 | `report-batch-1223.md` |
| 1224 | `dhs-dme-technical/technical-science/nursing-paramedical/hospital-infection-control/question-001.json` | 50 | 13 | 18 | 50 | 0 | PASS | OK 50/50 | `report-batch-1224.md` |
| 1225 | `dhs-dme-technical/technical-science/nursing-paramedical/lab-technology/question-001.json` | 50 | 11 | 20 | 50 | 0 | PASS | OK 50/50 | `report-batch-1225.md` |
| 1226 | `dhs-dme-technical/technical-science/nursing-paramedical/medical-surgical-nursing/question-001.json` | 50 | 39 | 0 | 50 | 0 | PASS | OK 50/50 | `report-batch-1226.md` |
| 1227 | `dhs-dme-technical/technical-science/nursing-paramedical/maternal-child-health/question-001.json` | 50 | 36 | 2 | 50 | 0 | PASS | OK 50/50 | `report-batch-1227.md` |
| 1228 | `dhs-dme-technical/technical-science/nursing-paramedical/medical-terminology/question-001.json` | 50 | 50 | 6 | 50 | 1 | PASS | OK 50/50 | `report-batch-1228.md` |
| 1229 | `dhs-dme-technical/technical-science/nursing-paramedical/pharmacology/question-001.json` | 50 | 42 | 2 | 50 | 0 | PASS | OK 50/50 | `report-batch-1229.md` |
| 1230 | `dhs-dme-technical/technical-science/nursing-paramedical/physiotherapy-rehabilitation/question-001.json` | 50 | 40 | 2 | 50 | 0 | PASS | OK 50/50 | `report-batch-1230.md` |
| 1231 | `dhs-dme-technical/technical-science/nursing-paramedical/radiography-imaging/question-001.json` | 50 | 50 | 0 | 50 | 0 | PASS | OK 50/50 | `report-batch-1231.md` |
| 1232 | `dhs-dme-technical/technical-science/biology/human-physiology/question-001.json` | 58 | 51 | 2 | 58 | 0 | PASS | OK 58/58 | `report-batch-1232.md` |
| 1233 | `rrb-ntpc/reasoning/verbal-reasoning/alphabet-series/question-001.json` | 65 | 65 | 0 | 65 | 0 | PASS | OK 65/65 | `report-batch-1233.md` |
| 1234 | `rrb-ntpc/reasoning/verbal-reasoning/analogy/question-001.json` | 65 | 62 | 0 | 65 | 0 | PASS | OK 65/65 | `report-batch-1234.md` |
| 1235 | `rrb-ntpc/reasoning/verbal-reasoning/classification-odd-one-out/question-001.json` | 65 | 65 | 2 | 65 | 0 | PASS | OK 65/65 | `report-batch-1235.md` |
| 1236 | `rrb-ntpc/reasoning/verbal-reasoning/coding-decoding/question-001.json` | 65 | 65 | 3 | 65 | 0 | PASS | OK 65/65 | `report-batch-1236.md` |
| 1237 | `rrb-ntpc/reasoning/verbal-reasoning/number-series/question-001.json` | 65 | 65 | 0 | 65 | 0 | PASS | OK 65/65 | `report-batch-1237.md` |
| 1238 | `rrb-ntpc/reasoning/non-verbal-reasoning/embedded-figures/question-001.json` | 70 | 70 | 0 | 70 | 0 | PASS | OK 70/70 | `report-batch-1238.md` |
| 1239 | `rrb-ntpc/reasoning/non-verbal-reasoning/figure-series/question-001.json` | 70 | 70 | 9 | 70 | 0 | PASS | OK 70/70 | `report-batch-1239.md` |
| 1240 | `rrb-ntpc/reasoning/non-verbal-reasoning/mirror-water-image/question-001.json` | 70 | 70 | 50 | 70 | 0 | PASS | OK 70/70 | `report-batch-1240.md` |
| 1241 | `rrb-ntpc/reasoning/non-verbal-reasoning/paper-cutting-folding/question-001.json` | 70 | 70 | 70 | 70 | 0 | PASS | OK 70/70 | `report-batch-1241.md` |
| 1242 | `rrb-ntpc/reasoning/non-verbal-reasoning/pattern-completion/question-001.json` | 70 | 70 | 17 | 70 | 0 | PASS | OK 70/70 | `report-batch-1242.md` |
| 1243 | `rrb-ntpc/reasoning/verbal-reasoning/alphabet-test/question-001.json` | 72 | 72 | 71 | 72 | 0 | PASS | OK 72/72 | `report-batch-1243.md` |
| 1244 | `dhs-dme-technical/general-english/vocabulary/homonyms-confusables/question-001.json` | 218 | 218 | 218 | 218 | 0 | PASS | OK 215/215 meaning | `report-batch-1244.md` |
| 1245 | `dhs-dme-technical/general-english/vocabulary/idioms-phrases/question-001.json` | 219 | 219 | 219 | 219 | 0 | PASS | OK 216/216 idiom | `report-batch-1245.md` |
| 1246 | `dhs-dme-technical/general-english/vocabulary/one-word-substitution/question-001.json` | 220 | 220 | 220 | 220 | 0 | PASS | OK 220/220 | `report-batch-1246.md` |
| 1247 | `dhs-dme-technical/general-english/vocabulary/phrasal-verbs/question-001.json` | 229 | 229 | 229 | 229 | 0 | PASS | OK 229/229 | `report-batch-1247.md` |
| 1248 | `dhs-dme-technical/general-english/vocabulary/spelling/question-001.json` | 349 | 349 | 349 | 349 | 0 | PASS | OK 349/349 | `report-batch-1248.md` |

**Running total: 106 factual errors + 57 structural = 163 counted. 1,302 explanations improved, all in both languages.**
The first 100 target is met. Batches 1-22 are pushed, and batches 23-30 went in with PR #88.
The counter restarted at 0 after that push and stands at 67 with batches 23 to 37, so 33 more
corrections are needed before the next push. Batch 37 fixed 119 bilingual defects and rebalanced
55 answers but no factual or structural error, so it does not move the counter.

**R16 (answer positions), added at batch 26 and not applied to batches 1-25:**
batch 26 passes without a rebalance — A=10, B=8, C=9, D=8, longest run 2.
batch 27 passes without a rebalance — A=9, B=9, C=9, D=8, longest run 2.
batch 28 passes without a rebalance — A=9, B=9, C=9, D=8, longest run 2.
batch 29 passes without a rebalance — A=9, B=9, C=9, D=8, longest run 2.
batch 30 passes without a rebalance — A=11, B=10, C=8, D=6, longest run 3.
batch 31 is an article file, so the checker reports NOT APPLICABLE.
batch 32 is an article file too, so the checker reports NOT APPLICABLE.
batch 33 is an article file too, so the checker reports NOT APPLICABLE.
batch 34 is an article file too, so the checker reports NOT APPLICABLE.
batch 35 is an article file too, so the checker reports NOT APPLICABLE.
batch 36 is an article file too, so the checker reports NOT APPLICABLE. The `articles` folder is now finished.
batch 37 is the first multiple-choice file since batch 30, and it failed R16 badly: A held 74 of 75 answers with a run of 54. It was rebalanced to A=19, B=19, C=18, D=19.
batch 38 was worse still: all 68 answers sat at A. Rebalanced to 17 per option. It also needed 96 options translated and 46 explanations rewritten in both languages.
batch 39 repeated batch 38 exactly: all 69 answers at A, 256 options in English, 6 explanations rewritten. The whole `computer` folder is coming from one generator with these three defects and clean facts.
batch 40 is the largest file so far, 99 questions, and it held the same three defects: all 99 answers at A with a run of 99, 206 options in English, 60 explanations rewritten. Four files, 311 questions, zero factual errors and 674 options translated.
batch 41 added the fifth computer file, 92 questions, with 294 options translated and 69 answers rebalanced. It also carried one corrupted English stem at Q84 that asked nothing, which was repaired. Five files, 403 questions, 968 options translated, still zero wrong answers.
batch 53 is a reminder that geography files are not automatically safe. It gave the Assam-Bangladesh border as 21 km against a real 262 km, which pushed the state total from 529 down to 288, and named Hailakandi for a Tripura border that belongs to Karimganj.
batch 52 was the cleanest file in the run: two errors in 35 questions, and both the same one, the Tarapore Committee credited with the wrong account. Economics files hold up far better than history files, which is worth remembering when choosing what to audit next.
batch 51 was a father and son swap: five questions called Haria Mandal the birth name of Biswa Singha, when Hariya Mandal was the father and the king was born Bisu. It also turned three questions that described the 1562 Ahom campaign as a plundering raid into the Treaty of Majuli, which is what the sources record.
batch 50 moved the founding date of the Kamata kingdom by thirty years, from 1228 to about 1257, and found a six question cluster built on a person who appears in no source. 1228 is the year the Ahoms arrived, which is how the error slipped in.
batch 49 is the companion piece to batch 48 and the two together settle where the Bhima descent claim belongs: kachari-kingdom carries it correctly, chutiya-kingdom carried a copy of it. The file also showed that a correct year can still hide a wrong event, which is now R26.
batch 48 was the worst file so far: 9 factual errors in 40 questions, including a nine-question cluster built on names from a manuscript the sources call spurious. It also exposed two tool gaps: `audit_file.py` could not read the flat shape and reported all 40 explanations missing, and `report.py` could not diff it, so the first report undercounted the explanation rewrites as zero. Both tools now handle every shape in the repo.
batch 47 is the counter-example to batch 45. danava-dynasty sits in the same folder, in the same shape, on the same legend, and has no factual error at all: the five king list, the Ghataka succession and the Sakta setting all match the sources. Its defects were eight answer fields carrying an alias and fifteen thin explanations. Assam history is not uniformly wrong, so each file still has to be read rather than assumed bad.
batch 46 cleared the four question bihu-festival file, a stub rather than a damaged file: it covers the three Bihus and Uruka, which is the minimum, and the only factual slip was Kati Bihu being tied to transplantation instead of the growing season.
batch 45 confirmed the pattern. Assam history files carry wrong facts, not wrong formats: four stems made claims no source supports, including a fourteen generation count, a land grant attributed to the Kalika Purana, Vajradatta as the last king when the article names Suparna, and Bhagadatta as Duryodhana's friend when the epic makes him Indra's friend and Duryodhana's war ally. The gk folder now has two history files with 7 factual errors between them and two geography files with none.
batch 44 is the first file in the whole run with real factual defects: 3 wrong facts, 2 unanswerable questions and 1 spelling, which produced rules R22 and R23. It also exposed a tool bug: `answer_positions.py` could not read banks that store the key as a letter, so it reported 0/0/0/0 on a file that was actually spread 13/13/12/12. The tool now handles both key shapes.
batch 43 opened the `gk` folder, which holds 221 files and 9,900 questions with 30 files already audited. Its first file, atmosphere-layers-winds-cyclones, looked nothing like the computer folder: the answer key was already spread 8/8/7/7 and the options were already in Assamese, so the only work was rewriting 30 one-line explanations. Two folders, two different generators. The computer folder needed shape repair, the gk folder needs teaching value and, where facts are wrong, correction.
batch 42 closed the `computer` folder. It held the same shape defects, all 70 answers at A and 220 options in English, plus one question whose `a` field contradicted its key, which became rule R21. The folder finished with 473 questions, zero wrong answer keys, 1,188 options translated and every answer key spread across A, B, C and D.
Batch 16 shows the same Arunodoi confusion as batch 13, from the other side: there
Bronson was given Brown's dictionary, here Bronson was given Brown's editorship.
It also held twelve questions asking who founded a journal that does not exist
(Satsori, Bordoi, Chatra, Jyoti, Bijuli, Usha, Arogya, Ami, Koli). Those were
replaced, not deleted, with documented questions about Jonaki and the Sabha, so the
file still has 35 questions with the same keys in the same order.
Two batches in a row turned up an answer that was not merely imprecise but wrong on a
point a candidate would be marked on. Batch 12 moved the signing of the Assam Accord
from Raj Bhavan, Guwahati to New Delhi. Batch 13 removed a dictionary from Nathan
Brown's record and gave it back to Miles Bronson, where it belongs.
Batch 11 is the largest file audited and the first with no wrong answer at all: all
350 answers were right, and 295 explanations only restated them. That is 295 pieces
of real work and zero movement on the push counter, which measures wrong answers and
structural defects, not weak prose.
Batch 10 was the worst explanation set so far: all 25 explanations repeated their
own answer, so a student learned nothing from them. Rewriting all 25 counts as
quality work only, not as corrections, so the push counter barely moved.
The 100-correction threshold measures wrong answers and structural defects, not
weak prose, and these two batches show the two can come apart.

Batch 8 was the first file where the structural defect outnumbered the factual
ones: 19 answers paraphrased their own option instead of copying it, so the answer
a student saw did not read like the option they had clicked. It also produced six
real errors, including the earliest copper plate of Assam being Dubi rather than
Nidhanpur, and the Umachal cave being built for Balabhadra rather than for a god
Mahendra.

Batch 7 found no wrong answer, but three broken questions: Q21 asked which temple
is at Rishikesh when every option was somewhere else, Q19 claimed the world record
for Srirangam when its Rajagopuram is the second tallest, and Q10 carried a stray
clause about Sanchi in its answer. A gate that only compares the answer with the
options passes all three, which is why the file is read by hand as well.

Batch 6 carries 3 factual errors, not 0. Its first pass reported zero because most
answers were judged from memory; a second pass over the 163 high-risk answers
found three (Q186, Q294, Q157). The record is in `audit/verified-ancient-assam.json`:
163 high-risk answers, 148 confirmed against a source, 3 corrected, 12 with no
source found and left as they were.
Run `python3 audit/progress.py` for the live number, never count from memory.

### Bilingual coverage of the six closed batches

Measured on 2026-12-15. Every figure is per question, and every file covers both
languages completely.

| File | Q | AS explanation present | AS/EN min ratio | Untranslated option | EN-only edits |
|---|---|---|---|---|---|
| ahom-foundation | 70 | 70/70 | 0.73 | 0 | 0 |
| ahom-administration | 90 | 90/90 | 0.63 | 0 | 0 |
| ahom-dynasty-architecture-assam | 35 | 35/35 | 0.54 | 0 | 0 |
| ahom-mughal-conflicts | 70 | 70/70 | 0.71 | 0 | 0 |
| ancient-art-arch-lit | 51 | 51/51 | 0.67 | 0 | 0 |
| ancient-assam | 300 | 300/300 | 0.60 | 0 | 0 |
| **Total** | **616** | **616/616** | **0.54** | **0** | **0** |

An option with no Assamese text is allowed only when it carries no words — a
year like `1639`, or `(iv), (ii), (i), (iii)`. Those are language neutral and the
gate skips them. Any option holding real English words must be translated.

### Explanation is always about the stored correct answer

Measured with the gate's `mentions()` helper, which matches a distinctive word,
a 6-character stem, or the digits of the answer:

| File | Explanation names the correct answer |
|---|---|
| ahom-foundation | 69/70 |
| ahom-administration | 83/90 |
| ahom-dynasty-architecture-assam | 35/35 |
| ahom-mughal-conflicts | 70/70 |
| ancient-art-arch-lit | 51/51 |
| ancient-assam | 295/300 |
| **Total** | **603/616 (97.9%)** |

The remaining 13 are spelling and synonym variants, each checked by hand and
confirmed to describe the correct answer: `Barbarua`/`Borbarua`, `Hilly
tracts`/`hills`, `Taxes`/`tax`, `The military`/`army`, `13`/`thirteen`,
`Yoni (womb)`/`yoni`. No question argues for a wrong option.

### Coverage status (measured 2026-12-15)

| | Files | Questions |
|---|---|---|
| Audited (has a ledger) | **174** | **8,136** |
| Pending (no ledger) | **1198** | **111,719** |
| Total | **1372** | **119,855** |

`python3 audit/coverage.py --check` must print `PASS` before a batch is opened
and again after it is closed. The audited count only goes up: a file that has a
ledger is never opened again unless its ledger goes `STALE`.

### Next batch

Continue alphabetically through `data/content/gk/`. After `ahom-*`, the next
stems in the same folder follow the same pattern. `python3 audit/coverage.py
--next` prints the pending file with the smallest question count; use it rather
than guessing. Check the size first:

```bash
python3 -c "
import json,sys
d=json.load(open(sys.argv[1],encoding='utf8'))
print(len(d['questions'] if isinstance(d,dict) else d))" <file>
```

### Decisions already made by the owner

- Duplicates across exam books are normal and expected — do not chase them.
- Do not remove questions.
- One file per batch, complete regardless of size.
- Report per batch with counts and details.
- The owner pushes, not the agent.

## Independent recomputation (from batch 920 on)

A batch is not closed on my own arithmetic. `python3 audit/recheck_920_923.py` re-solves every row of the batch straight
from its stem — money, rate, years and ratios are parsed by role, not by position — and compares the result with the
keyed option. The ledger may only say `PASS` once that script prints `mismatch 0` for the batch, or once every row it
cannot parse is listed in the ledger as hand-checked with the working shown.

Parser rules learned the hard way:

* read a quantity by its role (`₹` amount, `%` rate, `year`, ratio pair), never by the order it appears,
* strip commas for money but keep the raw stem for lists like `5, 15, x and 45`,
* convert number words (`three times`, `twice`, `Ten years ago`) before matching,
* a loss answer is a magnitude, so compare `abs`,
* test the narrow pattern (three-way split, mark-up then discount) before the broad one (divide, discount).
