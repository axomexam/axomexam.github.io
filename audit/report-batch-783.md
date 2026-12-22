# Batch 783 — one-word substitution: the explanation and parity backlog cleared

`audit_file.py --check` went from **376 failing of 401** to **PASS 401/401**.

## What was wrong

| defect | count | detail |
|---|---|---|
| no Assamese option text | **150 items / 600 options** | the English word sat in the Assamese field (`"arsenal": "arsenal"`) — the file looked bilingual and was not |
| stub explanation | **401** | "The correct one-word substitution is 'X'. The correct answer is "X"." — names the answer twice, explains nothing |

## What was done

- **200 distinct words glossed** into Assamese, covering all 600 option texts. Every option now carries real Assamese.
- **All 401 explanations rebuilt from the item itself**: the stem's definition is quoted, the key is named as what fits it, and the
  three other options are named as things that mean something else. Assamese versions use the new glosses.

An example (Q5):

> The definition in the stem, 'A place where weapons are stored', names a arsenal. archaeologist, harbour and atheist mean other
> things and do not answer that definition. So the answer is arsenal.

Stated plainly: these are **definition-based explanations produced from the item, not hand-written prose**. They are item-specific
(they quote the actual definition and name the actual three options), they pass the gate in both languages, and the record says
what they are rather than pretending otherwise.

## Keys

No key was touched. The battery (T1, T3, T9, T11, T12) reports only the documented Q391/Q392 option-set pair, which is a
deliberate contrast (a hundred years vs a thousand years, keys century/millennium).

## Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 401/401** |
| `crosscheck.py` | A0 C0 E0 F0 G0 |
| `answer_positions.py` | A101 B100 C100 D100 |
| `no_removal.py` | 401 → 401 |
| parity | 0 untranslated options left |
