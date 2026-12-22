# Batch 778 — one-word substitution, and the tool that stops the forgetting

## The question the owner asked

"Why do you keep forgetting the deep check?" Because the checks lived in a list I had to remember, and a new file resets the
habit. The fix is not to try harder, it is to make the checks a program: **`audit/vocab_check.py`** runs ten tests over every
item and exits non-zero when a hard one fires.

| test | what it asks |
|---|---|
| T1 | is a distractor in the same WordNet synset as the **key**? |
| T2 | same headword, same direction, two different keys in one file? |
| T3 | do two items reuse a whole option set? |
| T5 | does a distractor contain the headword? |
| T6 | do two options share a synset (either could be right)? |
| T7 | does a distractor share a lemma bridge with the headword (`break`/`destroy` via *ruin*)? |
| T8 | antonym key with no WordNet antonym link — must be read |
| T9 | is the answer printed inside the stem? |
| T10 | antonym item with a second antonym among the options |

## What it found in the first minute, on 401 items

| # | defect | was | now |
|---|---|---|---|
| 201 | **two more options answered the stem** | recluse / **hermit** / **loner** / ascetic | recluse / nomad / miser / ascetic |
| 230 | **a second option answered the stem** | gallery / granary / nursery / **greenhouse** | gallery / granary / nursery / aviary |
| 218 | **answer printed in the stem** | "One who rules a **kingdom** is called" | "One who rules a country as its **monarch** is called" |
| 251 | **answer printed in the stem** | "A place where **prisoners** are kept" | "A place where **convicts** are kept" |

Q201 is the clearest: the stem is "One who lives alone away from people", and *recluse*, *hermit* and *loner* all answer it —
WordNet keeps recluse and hermit in one synset (`recluse.n.01`). A student who picks hermit was marked wrong for being right.

## Checked and left alone

Q391 (`a period of a hundred years`) and Q392 (`a period of a thousand years`) share one option set. T3 flags it, but the stems
ask for **different** periods and the keys differ (century / millennium), so it is a deliberate contrast pair, not one fact
asked twice.

## Outstanding

**365 Assamese explanations are still stubs** (`EXPL.as_tautology`). That is the next pass on this file.

## Gates

| Check | Result |
|---|---|
| `vocab_check.py` | hard flags 1 → 0 except the documented T3 pair |
| `audit_file.py --check` | keys PASS; 365 Assamese explanation failures carried |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A101 B100 C100 D100, run 7 |
| `no_removal.py` | 401 → 401 |
| `verified_coverage.py` | PASS (401 rows) |
