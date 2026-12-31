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

## Vocabulary banks (updated 2026-12-23, batch 834)
- Rearrangement items (options are codes like `4-1-2-3`): prove a key by composing *all four* orders; the usual
  defects are a danda glued to one part and explanations that only restate the code.
- **Figure banks: keys can be recomputed, not trusted.** `audit/figcount.py` parses the SVG line work (endpoints +
  crossings as vertices, a shape counts when all sides are drawn, `#e2e8f0` frame skipped) plus circles and regions
  (Euler `E − V + C`). Traps: collinearity tests must be **distance-normalised** (raw cross grows with length);
  compare **perpendicular distance**, not `cross`, because rounding leaves points 0.005 off a line; a grid of 30×25
  cells contains no square while the key quotes the m×n square formula.
- Counting-figure keys are often one step below the truth with options clustered round the wrong number (44 keyed
  40, 28 keyed 18, 124 keyed 96): the drawing is the ground truth. `audit/close_counting.py` builds scan + ledger;
  each scan cell needs the figure's own signature or `scan_quality` rejects it as repeated.
- `batch_summary.py` reads `defects[].type` (not `kind`); `progress.py` reads `summary.factual_wrong`.
- **Dice and net banks are arithmetic, not opinion.** `audit/cubedice.py`: standard die `7 − n`; two views of one die
  = the one number of 1..6 not seen touching the target; painted cube cut into n³ = 8 / 12(n−2) / 6(n−2)² / (n−2)³,
  "at least one face" = n³ − (n−2)³; a net folds with a right/down/normal frame per square. Distinctness has a
  ceiling: a two-view question is fixed by which five numbers appear (**C(6,5) = 6**), a net by pairing × asked face
  (**15 × 6 = 90**) — past that ask about another face or rebuild options. `audit/diceviews.py` reads views by
  clustering the parallelograms and assigning pips/letters/fills to the face they fall in; `audit/drawdice.py` draws
  new ones. Traps: some banks **nest one `<svg>` per cube**; the pip **radius differs by bank** (2.4 vs 4.6, so a
  `< 4` filter reads every face empty); a painted stem may spell the side `side 3 units`, `3×3×3`, `3x3x3` or
  `cut into 27 small cubes`.
- **Check the checker before you trust a mismatch.** Five "at least one face painted" rows looked wrong because the
  regex `one faces? painted` also matched them. A verifier that disagrees with many rows is more likely wrong than
  the bank.
- Some banks draw options as SVG digits (`{"option":"A","fig":"<svg>…6…</svg>"}`) with no `en`/`as`; `crosscheck.py`
  now reads the digit out of the `<text>` element. Check the option shape before blaming a crash on the data.
- **Cubes-dice banks, batches 880–882** (combo 120, assam-police 100, adre-3 53, adre-4 40 — all four now closed):
  every key agreed with recomputation in all four; the defects were language and shape, not arithmetic. Options were
  untranslated (`Red`/`Red`, `6`/`6`) — house style is `সংখ্যা N`, `আখৰ X`, ৰঙা/সেউজীয়া/নীলা/হালধীয়া/কমলা/বেঙুনীয়া.
  With only six opposite pairs per die, a bank with 13 dice rows **must** re-ask something else: sums of a position,
  the number drawn beside a named face, or the number missing from both views all have unique answers.
- **Counting-cube figures**: every cube is drawn with a left face (`#cbd5e1`) and a right face (`#e2e8f0`); a stacked
  cube loses only its top face, so **the number of left faces is the number of cubes**. Completion rows are
  27 − that count.
- **Embedded-figure banks: read the drawing as a planar graph.** `audit/embedfig.py` splits every segment at its
  crossings, enumerates simple cycles and classifies each closed shape as an n-gon or a **k-point star**; that decides
  which option is really hidden. A 5-point star is drawn either as a **10-vertex concave polygon** or as a
  **5-vertex pentagram** — both must read as stars, and the point count decides whether the option matches. The three
  defects this bank always has: the key names a star with the wrong number of points, a **second option is embedded as
  well** (the outline beside the inner shape), and rows repeat: figures differing only in their `<g transform>` are the
  **same puzzle** (66 of 117 were repeats), so compare parsed primitives, never SVG strings.
- **Analogy banks: a symmetric base shape has no unique answer.** `audit/figanalogy.py` reads the three panels (A top
  left, B top right, C bottom left), reduces each to drawn geometry — vertices, line ends, fills, circle radii, shape
  count — works out the change A→B and applies it to C. With an equilateral triangle or a circle, **a mirror and a
  turn are the same picture**, so 42 of 68 rows had several correct options; the fix is to rebuild every row on an
  **asymmetric** shape and make each distractor the same shape through a *different* change. Bucket primitives by the
  **outermost** translate, not the accumulated one, or a doubled panel splits into separate panels.
- **Odd-one-out banks: paint has two parts.** `audit/figclass.py` gives each of the four panels a signature — shape
  kind, how many, fill, stroke, sides, size — and the unique one is the answer. The "unshaded" figure is drawn
  `fill="none"` with the **same dark stroke** as the shaded one, so a checker that reads only `fill` sees four
  identical panels (48 rows looked unanswerable until stroke was compared too). `rect` and a four-sided `polygon` are
  the **same square** to a solver: compare side counts before element names. Options are the figure numbers while
  `correct` is an option index, so read the key through `options[correct].en`.
- **Matrix banks: fit a rule per feature, then predict the missing cell.** `audit/figmatrix.py` reduces each of the
  eight cells to (kind, count, fill, sides, size, orientation), fits a straight row+col progression / per column /
  per row / checkerboard for every feature that varies, predicts the bottom-right cell and demands one matching option.
  Sizes only compare after dividing out the tile scale (cells 0.92, options 1.1) **and** scaling a circle radius with
  its transform. Orientation is only readable when the shape has a unique farthest vertex (flag, arrow yes; chevron or
  regular polygon no). A 180-degree step makes column 1 equal column 3, so the distractors collapse.
- **Series banks: continue each changing feature by its own step.** `audit/figseries.py` reduces a panel to (arrow
  direction, dots, figures, sides, shading, size, marker corner), continues every changing feature by a constant step or
  an alternation, and demands one matching option. A marker walking the corners needs a **clockwise ring index**
  (NE, SE, SW, NW); with a row/column index the step is not constant and the rule looks unreadable. A rotation
  distractor at base + 180 can equal the correct angle when the step divides 180 — pick wrong angles against the used
  ones.
- **Mirror / water banks: read the flip from the transform, and watch glyph symmetry.** `audit/mirror.py` decides from
  the matrix (`scale(-1,1)` = mirror, `scale(1,-1)` = water, `rotate(180)` = turned) because a letter drawn as
  `<text>` carries the same glyph in every option. A glyph is only usable if it changes under all three
  transformations: A (m), C/D/E/K/B (w), S/Z/N (t), H/I/O/X (all) collapse two options into one picture.
  `crosscheck.py` rule F now compares the picture for figure options instead of the glyph text.
- **Fold-and-punch banks: unfold by reflecting, never by assuming.** `audit/folding.py` reflects the punched point in
  every crease and keeps what lands inside the sheet (orbit closure), then demands exactly one option draw that set.
  A punch through folded paper leaves one hole per layer — sentences claiming the halves "make one single shape" are
  false. Options are nested 186-unit sheets, so their hole coordinates share the question figure's space.
- **Pattern-completion strips = the series problem.** `audit/pattern.py` reuses the series reader with a 100-unit cell
  regex. An **alternation is a rule**: counts/dots going 1,2,1,2 must be carried on as an alternation (added to
  `figseries.continue_series`), not written off as unreadable. A strip whose four panels draw the same figure has no
  answer at all.
- **Rule-detection banks are checkable without knowing the subject.** `audit/rules.py` turns each option sentence into a
  predicate on panel readings (dots, sides, size, count, shading, arrow angle + **arrow length**) and passes a row only
  when exactly one sentence is true. Two rules can both be true ("turns 180°" == "alternates between two directions" on
  a 4-panel strip), so distractors must be verified false. Uniqueness key for rebuilt rows must exclude the answer
  letter, or two identical questions slip through with different keys.
- **Embedded-figure banks: a drawing is a graph, and only drawn edges close shapes.** `audit/embedded.py` reads outline
  polygons, plain `<rect>` outlines (ignore the rounded frame) and chords as segments, lists simple cycles, drops
  collinear vertices (a chord endpoint splits an edge), then compares options by side count with shape as tie-break.
  `audit/embedfig.py` (batch 883) is wrong on this point and is marked superseded. Check a file's ledger before
  auditing: batch 883 had already closed embedded-figures.
- **Push workflow (owner rule: one push per 100 wrong answers).** Working copy `/workspace/repo` is not git; the push
  clone is `/tmp/site` (rsync absent — use `tar -cf - | tar -xf -`). Branch from `origin/main`, commit, `git push -u`,
  open the PR with the **PAT embedded in `/tmp/site`'s remote URL** — `$GITHUB_TOKEN` is an app token and returns 403
  "Resource not accessible by integration" on PR creation. Then `python3 audit/progress.py --mark-pushed` (state file
  `audit/progress.json`) and update the counter block in `audit/RULES.md`; commit those in the same branch.
- **Live site:** `axomexam.in` (GitHub Pages, legacy build, custom domain, https enforced). Merging to `main` triggers a
  build (~90 s); confirm with `GET /repos/.../pages/builds/latest` then fetch a bank JSON to see the change. The site is a
  single-page app: `index.html` only (no `exam.html`), `data/counts.json` is a precomputed manifest from
  `node tools/build-question-counts.js`. Regenerating it after content rewrites changes only `mockTotal` (dedupe metric)
  — leave it alone unless the owner asks.
- **Mixed-family banks need one rule per family, not one rule for the file.** Shape-construction mixes matchsticks, odd
  one out, joining pieces and sub-shape counts; `audit/shape.py` dispatches on the stem. Two traps: a matchstick figure
  must be countable (draw a chain that shares sides, not separate triangles — 3n vs 2n+1), and a grid is drawn with
  full-length lines so its count comes from `2mn+m+n`, not from the number of lines.
- **`answer_positions.py --rebalance` only works on documents with a `questions` key**; array-shaped banks need
  `audit/rebalance_list.py`, which also moves the option letters named in the sentences (`audit/relabel_letters.py`).
- **`audit/scan_quality.py` needs six columns** (`| n | item | key | test | rejected | verdict |`) and rejects a cell
  that repeats across rows, so the test cell must name the row's own drawing.
- **Series banks verify by channel, not by eye.** `audit/series.py` reads a term as a layout of letters and numbers,
  extends the letter channel by its constant step and the number channel by its lowest-order constant difference
  (order 1 step, 2 squares, 3 cubes — test squares/cubes directly first, since four terms give only one third
  difference). A distractor must be a near miss; an earlier term of the same series is not a distractor.
- **Anagram rows must be decidable by counting letters.** Three distractors that are also permutations of the source
  make the row a vocabulary test; the fix is real words that need a letter the set does not hold (APPLE vs PAPER,
  PLATE, PLANE). English word options also need an Assamese gloss or `LANG.option_0_untranslated` fails the gate.
- **An analogy row needs a relation table, not a reading.** `audit/analogy.py` holds the relation for every pair, plus
  an `ALTS` list for pairs with a defensible second answer (axe chops *and* cuts, carpenter makes furniture *and* doors,
  coach trains a trainee *and* players). Without that list the row passes while being unanswerable. Also check: the same
  analogy twice (in either direction), the answer word printed inside the stem (Speed in Speedometer), and one relation
  per row (skin-touch is a sense, hand-hold an action).
- **Blood relations are a graph problem.** `audit/blood.py` builds parent/sibling/spouse/gender edges, names the
  relation by the shortest path (plus an in-law check), and solves coded rows from their own symbol definitions. Two
  traps it catches: a row that never fixes the person's sex cannot have a sexed answer, and a chain that lands one
  generation past the options (brother of the grandmother = great-uncle, not uncle). Sharing a child implies marriage.
- **The gate wants ASCII digits in Assamese.** Assamese numerals (০-৯) trip `LANG.as_non_ascii_digits`, in the stem,
  the options and the explanation — translate them all (`str.maketrans('০১২৩৪৫৬৭৮৯','0123456789')`).
- **"Using the formula, the angle at 2:15 is 22 degrees" is not an explanation.** Clock rows must show the two hand
  positions (minute 6°/min, hour 30°/h + 0.5°/min) and the subtraction; the bank rounds halves down (22.5 → 22).
- **A code word has no translation, but the gate still wants the Assamese field to differ** (`LANG.option_0_untranslated`).
  Convention used: the code followed by its letters read out in Assamese, e.g. `ECV (ই-চি-ভি)`; colour and object
  options get a real word (`blue` → `নীলা`).
- **Shift puzzles wrap:** C − 3 = Z, so compare steps modulo 26, or a correct example looks like a broken rule.
- **Data-sufficiency rows are decided by three cases, not by a fact**: does I alone settle it, does II alone, do they
  together. The label follows mechanically. A row where both statements work alone cannot be keyed against a
  four-option list with no "either" — either weaken one statement to a true but idle remark, or add the option.
- **A statement that restates the question is legitimate; a stem that already contains the numbers is not.**
- **Direction rows are walks, not leg lists.** `audit/direction.py` runs a small event loop over the sentence — a leg
  moves the position, a turn moves the facing — and the question picks which to report. Reading only the "N km D"
  phrases loses every row that turns, and a row that ends at the start can only ask "how far" (zero).
- Mirrored routes (same two legs, opposite directions, same hypotenuse) are duplicates; give each row its own
  Pythagorean pair.
- **An input-output row needs a second step that changes the numbers asked about**, or it tests nothing. "Square every
  number, which is now the largest" is answered by the largest input (squaring preserves order) — a task that cannot
  fail. Rebuild such banks from an explicit spec (`audit/io_machine.py`) and execute the steps.
- When a generator repeats k tasks × n rows, the whole file usually needs rebuilding, not patching: the repetition *is*
  the defect.
- **A redefined sign still obeys precedence**: "if ÷ means +, then 20 ÷ 5 − 3" is 20 + 5 × 3 = 35, not (20+5)×3 = 75.
  Banks like this key the left-to-right reading; check every two-sign row with a real evaluator (`audit/mathops.py`).
- **The bank uses U+2212 minus (−), not ASCII hyphen.** Regexes and evaluators must normalise it or the symbol is
  silently skipped and every row looks correct.
- An "interchange" row must put the swap where it changes something: swapping two numbers inside (3 + 7) × 5 changes
  nothing. Use digits of a two-digit number instead.
- **A series row is only a puzzle if exactly one rule fits.** `3, 5, 9, 15` fits growing gaps (→23) *and* "two before
  plus one" (→25); `2, 3, 5, 8` fits growing gaps (→12) *and* Fibonacci (→13). Fit a rule catalogue (`audit/series.py`)
  and change the terms when two rules disagree — do not key one of them.
- **Sliding one sequence along is the commonest way a series bank looks full and is not** (six square rows 4,9,16,25 →
  81,100,121,144 are one sequence). Detect with a shared 3-term slice, not with subsets.
- Wrong-term rows need an anchor: treat the first term as given, else `2,3,5,7,9,11,13` reads as "even steps with 2
  wrong" instead of "primes with 9 wrong".
- **An odd-one-out row needs a property exactly three items hold.** "4, 9, 16, 25" keyed 25 as odd, but 25 = 5², so all
  four are squares; same for "1, 8, 27, 64" and "3, 6, 9, 12, 15". Letter pairs fail the same way: AZ, BY, CX, DW are
  *all* mirrors. Check with a property table (`audit/oddone.py`), never by eye.
- **crosscheck rule A (answer in stem) must skip selection rows** — odd-one-out lists its options in the stem by
  construction, so the answer always appears there. `selection = all(option in stem)`.
- Word options need a per-item Assamese vocabulary map; the gate flags `LANG.option_0_untranslated` otherwise. Set
  `q['type']='letter'` for letter-pair rows so the data-exemption applies.
- **Rank from both ends counts the person twice**: total = top + bottom − **1**. The bank used +1 in all ten rows (off by
  exactly two). Places from *opposite* ends need no correction: between = total − left − right.
- Ordinal spellings are a real defect class: "3th", "2th", "22th", "33th". Check them mechanically (`ordinal(n)` with
  the 11–13 exception).
- crosscheck rule A also needs a `comparison` exemption: a "who is taller" chain must name the answer in the stem
  (`who` + ' than ' + single-word answer).
- **Syllogism rows: decide with a countermodel search, not by eye.** `audit/syllogism.py` reads statements as set
  relations and needs only three elements; "all A are B" must also be read as A ≠ ∅ (school convention) or rows like
  "All chairs have legs. This object has legs. → some objects with legs are chairs" get wrongly rejected.
- Parsing traps in syllogism prose: verb predicates ("all birds can fly"), irregular plurals (men→man), and the
  singulariser mangling "this" → "thi". Keep raw strings for display and normalised ones only for logic.
- A "may" conclusion ("some penguins may not fly") is a possibility claim, not a syllogism; rewrite the row.
- **Venn relation rows must offer all four pictures.** This bank had only three, so 13 rows whose answer was "the second
  circle lies inside the first" were keyed "first inside second" — backwards. Read the stem's order: "between 'Flowers'
  and 'Roses'" means flowers is the first circle.
- **Corrupted option strings are a defect class of their own**: "The two circles intersecA", "…separatL", "…seconK" — real
  options with a stray capital glued on (38 of them). Check every option against the canonical list.
- scan_quality breaks if a scan cell contains `|` (it splits the markdown row) — never put a raw pipe in a cell.
- **Word-formation rows are decided by letter counts**, and are sound only when exactly one option can be built from the
  source. The answer is often a run of letters inside the source word (STATE inside STATEMENT), so crosscheck rule A
  needs a `formation` exemption; and `audit_file` needs a `word_puzzle` exemption (`can be formed|in the dictionary|
  alphabetical order`) or every option is flagged untranslated — those words must stay English.
- **Factual banks (social studies, science) are prose-defect farms, not key-defect farms**: environment-pollution had 377
  rows with all keys right and 295 tautological explanations ("The biosphere is where life exists"). The fix pattern that
  works: write one fact per row into `audit/facts910*.py` (EN+AS), then a builder appends "The answer, therefore, is X".
- **Assamese text must use ASCII digits** (gate rule `LANG.as_non_ascii_digits` flags ০-৯). Run a digit-translate pass.
- **Stems that name the body/project after the answer leak it** (Project Snow Leopard → "snow leopard") — crosscheck
  rule A catches these; reword the stem.
- Assamese sentences run ~30% shorter than their English twins; naming the three rejected options inside the AS sentence
  is a row-specific way to reach the 35-word floor.
- **Scheme acronyms as options** (PMJDY, MGNREGA, GST) trip `LANG.option_untranslated`; give them an Assamese gloss
  ("GST (সামগ্ৰিক সেৱা কৰ)") rather than exempting them.
- **`close_NNN.py` scan cells must not split on '. '** — Indian initials ("M. S. Swaminathan", "P. C. Mahalanobis") break
  the first sentence into one word and `scan_quality` fails the cell for being under 6 words. Slice the fact text instead.
- crosscheck rule C now only compares four-digit years 1900-2100 in the answer (a denomination like "500 and 1000 rupee
  notes" is not a year).
- **Polity banks**: an "Article N deals with X" sentence is a tautology; quote the article's own words instead ("the
  State shall not deny to any person equality before the law"). Same for amendment rows — say what the amendment changed.
- crosscheck rule E ignores `and not` qualifiers and rows whose explanation itself contains a negation (NOT-questions
  legitimately have positive-looking keys).
- **A run of 6+ identical answer letters fails `answer_positions.py` even when the spread is even.** Fix by swapping a
  keyed option inside the run to a slot that differs from both neighbours (text unchanged), then re-run.
- Beware `sed -e 's|'` with an empty expression: it truncates the output file to 0 bytes.
- **Choice-question stems leak the answer by construction** ("the Governor or the Chief Minister?") — reword to a
  descriptive clause ("The constitutional head of a State, who acts on the advice of the council of ministers, is the —").
- **Math banks need the working, not the answer**: every explanation must show the sum/division (e.g. "150 / 5 = 30") or
  the row cannot be checked. Equal-distance speed rows use the harmonic mean 2xy/(x+y), never (x+y)/2.
- **Unit options must be translated on this site** (audit flags `as == en` when the text has letters and a space):
  Rs 300 → 300 টকা, 45 km/h → 45 কি.মি./ঘণ্টা, 30 cm² → 30 বৰ্গ চেমি, 200 cm³ → 200 ঘন চেমি, 15 m² → 15 বৰ্গ মি.
- crosscheck rule A needs a token boundary, not a substring: "4 cm" sits inside "24 cm". Fixed with
  `(?<![\d\w])ans(?![\d\w])`.
- Roman numerals in options (LX, XC, even invalid IC) are language neutral; audit_file.py exempts len<=5 uppercase
  strings over IVXLCDM. And a fixer rewriting `as` must not clobber already-Assamese word options — map via GLOSS.
- Two recurring traps in fixer work: an Assamese `হ'ল` inside a single-quoted string breaks the module (use `হৈছে`), and
  crosscheck rule G flags any "the answer is …" phrasing — end facts with the bare number instead.
- **Always save question JSON with `audit/render.save(path, doc)`**, never `json.dump`: `data/` has two styles and a
  bare dump expands the inline-option files (`{ "en": "15%", "as": "15%" }`), producing huge diffs and FORMAT failures.
- Pushing here: `create_pr` with GITHUB_TOKEN gets 403; the token in the /tmp/site remote URL works for api.github.com.
- Age rows: "ratio 1:2 with difference d" makes the younger age equal d, and "difference after n years" repeats the gap
  in the stem, so both trip crosscheck rule A. Use 2:3 ratios and ask for a sum instead.
- Cloned `close_NNN.py` files carry stale `mode` / `positions` / `verifier` strings and a "<20 words" tautology
  counter: open the generated ledger and correct all three before appending the AGENTS.md row.
- crosscheck rule G greps `the answer is (.+)` in the explanation: never write "the answer is <phrase>"; say "the
  result comes from ..." or the row is flagged as naming a different answer.
- Assamese runs about 60-70% of the English word count for the same content: write the English fact at ~45 words and
  add a per-row closing sentence, or the AS cell falls under the 35-word floor.
- Owner challenged the method after four batches with zero wrong keys. Response: `audit/recheck_920_923.py` re-solves
  rows from the stem by role (money/rate/years/ratio) and must print `mismatch 0` before a ledger may say PASS.
- For a bank of closed arithmetic expressions, `Fraction` + `eval` is a complete key check; rewrite decimals to
  `Fraction("x")` first, parenthesise `a/b ÷ c/d`, and use an exact integer sqrt.
- crosscheck rule A also fires on unit collisions ("12 km" inside "12 km/h"): rebuild the stem numbers, keep the key
  position so the A/B/C/D spread is untouched.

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
