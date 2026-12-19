# Batch 528 — `data/content/reasoning/assertion-reason.json`

## Summary

| | |
|---|---|
| Questions audited | **50** |
| Questions corrected | **3** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 47 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 7 | `question_en` | Assertion (A): The Rang Ghar is known as the Colosseum of the East. Reason (R): It is an ancient amphitheatre… | Assertion (A): The Rang Ghar is a historic amphitheatre in Assam. Reason (R): It is an ancient amphitheatre b… |
| 7 | `question_as` | দাবী (A): ৰংঘৰক পূৱৰ কল'জিয়াম বুলি জনা যায়। কাৰণ (R): ই হৈছে আহোম ৰজাসকলে ৰাজকীয় খেল-ধেমালি চাবলৈ সজোৱা এট… | দাবী (A): ৰংঘৰ অসমৰ এটা ঐতিহাসিক ৰঙ্গশালা। কাৰণ (R): ই হৈছে আহোম ৰজাসকলে ৰাজকীয় খেল-ধেমালি চাবলৈ সজোৱা এটা প… |
| 29 | `question_en` | Assertion (A): Delhi is the capital of India. Reason (R): Delhi is a union territory. Codes: (a) Both A and R… | Assertion (A): New Delhi is the capital of India. Reason (R): Delhi is a union territory. Codes: (a) Both A a… |
| 29 | `question_as` | দাবী (A): দিল্লী ভাৰতৰ ৰাজধানী। কাৰণ (R): দিল্লী এটা কেন্দ্ৰীয় শাসিত অঞ্চল। ক'ডসমূহ: (a) A আৰু R দুয়োটা সত্… | দাবী (A): নতুন দিল্লী ভাৰতৰ ৰাজধানী। কাৰণ (R): দিল্লী এটা কেন্দ্ৰীয় শাসিত অঞ্চল। ক'ডসমূহ: (a) A আৰু R দুয়োট… |
| 36 | `question_en` | Assertion (A): Coal is found in the Dilli-Jeypore coalfield area of Assam. Reason (R): Coal is a renewable so… | Assertion (A): The first coal mine in Assam was started near Ledo. Reason (R): Coal is a renewable source of … |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 7 | Assertion (A): The Rang Ghar is a historic amphithe… | Option (a) is correct. The Rang Ghar is called the Colosseum of the East because it is an anci… | Option (a) is correct. The Rang Ghar is a historic amphitheatre in Assam, built by the Ahom kings as a royal sports-pavilion for … |
| 29 | Assertion (A): New Delhi is the capital of India. R… | Option (b) is correct. Delhi is the capital of India and is a union territory, so both are tru… | Option (b) is correct. New Delhi is the capital of India and Delhi is a union territory, so both A and R are true. But being a un… |
| 36 | Assertion (A): The first coal mine in Assam was sta… | Option (c) is correct. Coal is found in the Dilli-Jeypore coalfield of Assam, so A is true. Bu… | Option (c) is correct. The first coal mine in Assam was started near Ledo in 1882, so A is true. Coal is a non-renewable source o… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/assertion-reason.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 528 (question numbers below are 1-based)

This is a standard **five-code assertion-reason** file: (a) both true and R explains
A, (b) both true but R does not explain A, (c) A true R false, (d) A false R true,
(e) both false. Removing (e) would violate R54 (no option removed), so all five
options were preserved and the gate was run with the new narrow
`audit_file.py --allow-5` flag, scoped to `type: assertion_reason`.

### The real defects

| Q | Was | Now |
|---|---|---|
| Q8 | A said Rang Ghar is known as the **Colosseum of the East** | A says Rang Ghar is a historic amphitheatre in Assam; R keeps the Ahom royal sports-pavilion |
| Q30 | A said **Delhi** is the capital of India | A says **New Delhi** is the capital; R keeps Delhi as a union territory |
| Q37 | A named the **Dilli-Jeypore coalfield**, which has no Wikipedia article | A says the first coal mine in Assam was started near **Ledo**, which the Ledo article supports |

The Colosseum epithet is popular but not on Wikipedia; rule 12 says to ask what
the page says. The Rang Ghar page supports "royal sports-pavilion" and the Ahom
kings, so the assertion was rewritten around that fact. Q30 and Q37 are
precision/unsourced-detail fixes; no key changed.

### Deep verification of all 50

Every A/R pair was truth-tested independently:

- both true and R explains A: Q1-Q22, Q49, Q50;
- both true but R does not explain: Q23-Q33;
- A true R false: Q34-Q40;
- A false R true: Q41-Q44;
- both false: Q45-Q48 (key E).

Q45-Q48 were checked one by one: Everest is in the Himalayas, not Assam or
Sikkim; Dehing Patkai is in Assam, and Meghalaya's state bird is the hill myna;
the one-horned rhino is in Kaziranga and Manas is not Assam's only national park;
Assam's state bird is the white-winged wood duck, not the great hornbill or the
peacock. All four remain both-false, keyed E.

### Language and explanations

The gate passed all 50 on language and explanations after the three rewrites;
no AS option was untranslated and no explanation was a tautology or under 100
characters. The AS explanations name the option letter and give the truth test.

### Answer positions

Not applicable: the five codes have a fixed semantic order, and the file has no
`correct` index. The key is the letter in `a`.

### Source quotes

General form uses the Wikipedia article **Logical reasoning**:

> logical reasoning is a form of thinking or information processing that aims to arrive at a conclusion in a rigorous way

Specific facts use their own articles, for example **Kaziranga National Park**:

> kaziranga national park is a national park and world heritage site

and **Rang Ghar**:

> royal sports-pavilion

All 53 row quotes passed `verify_quotes.py`; 36 further fact checks are recorded
in the verified file (Brahmaputra names, Assam climate, Majuli, Manas, Lachit
Borphukan, Sualkuchi, Guwahati, Dispur, the Ganga course, Ledo, Muga silk,
Plassey/Buxar, Tezpur, Everest, Dehing Patkai, the state birds, New Delhi/Delhi,
the Moon, sea water and the science pairs).

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check --allow-5` | **PASS 50/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — fixed five-code order, no `correct` index |
| `no_removal.py` | **50→50, 250→250** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **53/53 OK** |
| independent truth-value verification | **50/50** |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'`; the truth-value scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` reports no parked claim in this file.
- `dup_answers.py` reports no group in this file.
- `superlatives.py` reports no question in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
