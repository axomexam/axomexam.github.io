# One file, one batch — the working rule

This is the operating rule for the question-bank audit. It is short on purpose: every line is something that has already
cost a session. `audit/RULES.md` stays the authority on content; this file is the procedure that keeps a batch honest.

---

## 1. The unit of work

**A batch is one file.** A file is finished when every condition in section 7 is true. Nothing else counts as progress.

- Never open a second file while one is open.
- **No chunks (owner's rule, 24 December 2026).** The 30-question chunk protocol is withdrawn. A file is taken once and
  audited in one pass, however many questions it holds and however long it takes.
- Never write "complete" in a commit, ledger or report unless section 7 passes in full. There is no "30 of 280 done": a file is
  complete or it is open.

## 2. The five phases of one batch

| phase | what happens | gate before moving on |
|---|---|---|
| 0. Pre-flight | read the file whole, count questions, run the duplicate scan, note the gate's current failures | file loads, schema known |
| 1. Scan | every question solved on its own: key derived, every option compared, stem checked for rule A/E, counts and dates checked | a scan row exists for every question |
| 2. Fix | wrong keys, structural defects, duplicate facts, explanations — in English **and** Assamese | `audit_file.py --check` clean |
| 3. Source | every item carries a Wikipedia passage, or is named as an open item | `verify_quotes.py` 0 MISS, `verified_coverage.py` PASS |
| 4. Close | positions, blind re-audit, ledger, verified file, deep scan, report, AGENTS counts, commit | all gates PASS |

## 3. No chunks — the order of work inside the one audit (owner's rule, 24 December 2026)

The chunk protocol is withdrawn. The file is audited end to end in one pass, and inside that pass the order is:

1. **Wrong answers first.** Derive every key independently and correct the wrong ones before any prose is touched.
2. **Verify every question and answer on Wikipedia** — `audit/wp.py`, `audit/wsearch.py`, `as.wikipedia.org` when the English
   page has no coverage. One row per question in `audit/verified-<stem>.json`; a claim with no page is an open logic entry, never
   a manufactured quote.
3. **Rewrite weak explanations at 35 words minimum, English and Assamese.** Tautology, stub, one-line answer and template text are
   all defects.
4. **Fix structural defects in the same pass** — answer in the stem, negative stem, duplicate option text, second true option,
   duplicate fact inside the file, missing Assamese gloss, answer positions.
5. Run the file-level gate set once, over the whole file, then close the batch.

## 4. Content conditions (per question)

**The answer**

- The key must be provable: maths recomputed, grammar rule named, science fact stated, Assam/CA claim date-stamped.
- A second option that is also true is a defect. Narrow the stem or change the distractor.
- A key that no page supports stays in the file only if it is a derivation (maths) — otherwise it is replaced.

**The stem**

- Rule A: the answer text must not appear in the stem. Not the word, not a substring, not another form of it.
- Rule E: no negative stem ("which is NOT") with a positive answer.
- No meta-stems ("in the above sentence", "according to the passage").
- Superlatives need a qualifier and a frame ("the largest **of Assam's** rivers" ≠ "the largest of these").
- State/district/science data carries a year or a qualifier when it can change.
- No question built on a popular epithet or label ("Manchester of Assam") unless the page prints that line.

**The options**

- Four options, always. Nothing is ever removed (R54).
- Option text changes only when: no option is correct, two options say the same thing, or an option duplicates the keyed
  value, or (new) the key must move because the present key is wrong.
- Counts are positive integers; no fractional or negative counts; no count larger than the total.

**Duplicates** — run this before calling a file clean:

```bash
python3 audit/dup_answers.py                       # whole site
# and the same-key stem-overlap scan (see section 9) for the file
```

- Same fact asked twice → replace one with a **same-type question on a new fact** (never delete, never just reword).
- Two different facts about one subject are fine (Gumrag and Murong ghar both Mishing).

## 5. Source conditions

- Every external fact carries a Wikipedia quote: `python3 audit/wp.py "Article" --grep "phrase"`; Assamese: `--lang as`.
- Quotes must not contain `=` (the verifier strips it).
- Four matchers, in order: exact key in page → keyword window → sentence-level match → hand-picked anchor.
- Page cache lives in `.wp-cache.json` in the repo. `/tmp` is wiped between sessions.
- A quote that stops reproducing is demoted to an open item — never left in to look green.
- Items whose subject has no article are either replaced with a sourced same-type question, or listed by number as open.
- Honest labels: "quote" = the page prints this line; "supporting passage" = the page is about the subject but does not print
  the key line. The ledger states which.

## 6. Language and explanation conditions

- English explanation **≥ 35 words** and Assamese **≥ 35 words** (owner's rule, 24 December 2026); the 90/70-character gate is
  only a floor. Check with `python3 audit/exp_length.py <file>`.
- **Tautology rule:** if the explanation contains the answer's core text and is under 100 characters, it fails. Name the
  answer *and* say something else about it.
- Explain the answer, then reject the wrong options **by name** (not "the others are wrong").
- Assamese uses ASCII digits (0–9). Bare Latin symbols fail the parity gate.
- No two options in one question may share the same Assamese gloss.
- Every content change is made in both languages in the same edit.
- No letters in explanations (`(a)`, `(ক)`) — write the value.

## 7. Definition of done (all must be true)

| # | condition | command |
|---|---|---|
| 1 | every question has a key and an explanation in both languages | `audit/audit_file.py F --check` → PASS |
| 2 | no duplicate option text, no negative stem, no answer in stem, no explanation naming another answer | `audit/crosscheck.py --file F` → A0 C0 E0 F0 G0 |
| 3 | answers spread: 100→25/25/25/25, 50→13/13/12/12, else ±1 | `audit/answer_positions.py F` |
| 4 | nothing removed | `audit/no_removal.py --base HEAD --file F` |
| 5 | every item has a source entry | `audit/verified_coverage.py F --check` |
| 6 | every quote reproduces | `audit/verify_quotes.py audit/verified-<slug>.json` → 0 MISS |
| 7 | one reasoned row per question, test cell ≥ 6 words | `audit/scan_quality.py audit/deep-scan-<N>.md` |
| 8 | duplicate scan re-run after the last repair | `audit/dup_answers.py` + overlap scan |
| 9 | blind re-audit run and its real result recorded | `random.seed(<N>)`, reshuffle, answer, compare |
| 10 | ledger, verified file, deep scan, report exist and match the file | `audit/report.py F --batch N` |

If any line fails, the batch is open. There is no "mostly done".

## 8. Blind re-audit (the honesty test)

1. `random.seed(<batch>)`; sample 30 for a large file, all for a small one.
2. Shuffle the four options, hide the key, answer each from knowledge only.
3. Write the real result: "27/30 match, three misses on the Karbi items".
4. Never write a number you did not produce. Batch 828 recorded a blind figure that was never run and had to be retracted.

## 9. The duplicate scan (run it, it found 29 where the eye found 1)

```python
# same key + stem token overlap >= 0.80  =>  the same fact asked twice
toks = lambda s: set(re.findall(r'[a-z]+', s.lower())) - STOP
if key_i == key_j and overlap(stem_i, stem_j) >= 0.80: report(i, j)
```

Batch 839 reported one duplicate from per-question reading and the scan found 29. Per-question reading cannot see a repeated
question.

## 10. Artifacts (names are strict)

- `audit/ledger-<N>.json` — summary must include: scanned, wrong_key, unsourced_claim, wrong_figure, structural,
  duplicate_fact, over_claim, defects_total, **factual_wrong**, structural_fixes, total_corrections, explanation_rewrites,
  rebalanced, blind_reaudit, gate, crosscheck, positions.before/after, removal.
- `audit/verified-<exam>-<topic>-<parent>-<base>.json` — one entry per question: 0-based `q`, source, quote or logic,
  `corrected` text for fixes. Never `q: "all"`.
- `audit/deep-scan-<N>.md` — one row per question: `| n | item | key | test | rejects | verdict |`.
- `audit/report-batch-<N>.md` — `python3 audit/report.py F --batch N`.
- `AGENTS.md` counts come from `python3 audit/progress.py` and `audit/index_reports.py` only.

## 11. Commit and push

- Commit locally at the end of each batch. Push only when the owner says so.
- Commit message states what was done and what was **not** done. If a message is wrong, `--amend` it immediately.
- Push sequence: `git fetch` → ancestor check → branch `audit/batches-X-Y` → push → PR (first body line: *This pull request
  was created by an AI agent (OpenHands) on behalf of the repository owner.*) → `merge-async` squash → poll → Pages build
  `success` → `reset --hard origin/main` → `git diff --stat <pre-merge head> HEAD` must be empty → `progress.py --mark-pushed`
  → AGENTS "Last push" row → record commit → `tools/safe-push.sh` → live `curl` check.
- Token: `GITHUB_TOKEN` 403s on this repo. Use the owner's PAT, never write it to disk, only in the command URL.

## 12. Stop conditions (say BLOCKED, do not improvise)

- `git merge-base --is-ancestor origin/main HEAD` fails → rebase first.
- The owner pushed since the last fetch → take the new tip.
- Two scripts disagree on counts → believe the script.
- The session's context is spent → commit what is real, write the open list with question numbers, stop. **A half-scanned
  file left open is safer than a padded one called complete.**

## 13. The five ways this has gone wrong before

1. **Repair created a new duplicate** (Q157 = Q104, Q3 = Q0, Q199 = Q19). Run the duplicate detector after every repair.
2. **A ledger claimed work that was not done** (batch 828). Never write an unrun number.
3. **A commit message claimed completion that was false.** Check the counter before writing the sentence.
4. **Bulk-padding explanations to pass the gate** — each explanation must name a fact, not restate the answer.
5. **Trusting per-question reading for duplicates** — always run the scan.

---

### One-line version

> Solve every question, prove every key on a page, split every duplicate into a new same-type fact, write both languages,
> run all ten gates, run the blind pass, write the ledger with the number you actually got, commit — and only then say done.
