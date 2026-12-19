# Batch 547 — `data/content/reasoning/inequality.json`

## Summary

| | |
|---|---|
| Questions audited | **46** |
| Questions corrected | **5** |
| — answer / options / question text fixed | 5 |
| — explanation rewritten | 5 |
| Questions already correct (no change) | 41 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 0 | `options_en` | Q = R / Q < S / P > R / P = S | P > R / Q < S / Q = R / P = S |
| 0 | `options_as` | Q = R / Q < S / P > R / P = S | P > R / Q < S / Q = R / P = S |
| 2 | `options_en` | X = Y / Y > W / X < W / X = W | X = Y / X < W / Y > W / X = W |
| 2 | `options_as` | X = Y / Y > W / X < W / X = W | X = Y / X < W / Y > W / X = W |
| 10 | `options_en` | R = T / T > S / R > T / R < U | R = T / R > T / T > S / R < U |
| 10 | `options_as` | R = T / T > S / R > T / R < U | R = T / R > T / T > S / R < U |
| 24 | `options_en` | Q = S / P = S / P > R / S > P | P > R / P = S / Q = S / S > P |
| 24 | `options_as` | Q = S / P = S / P > R / S > P | P > R / P = S / Q = S / S > P |
| 30 | `options_en` | Q = S / P = S / P < S / Q > S | Q = S / P = S / Q > S / P < S |
| 30 | `options_as` | Q = S / P = S / P < S / Q > S | Q = S / P = S / Q > S / P < S |

## Explanations rewritten

5 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | In the following, '@' means '>', '#' means '<', '$'… | Decode the symbols: '@' is '>', '#' is '<'. So P > Q > R < S. From P > Q and Q > R we get P > … | Decode the symbols: '@' is '>', '#' is '<'. So P > Q > R < S. From P > Q and Q > R we get P > R, so option A holds. Q = R is fals… |
| 2 | In the following, '@' means '>', '#' means '<', '$'… | Decode: '%' is '≤', '#' is '<', '&' is '='. So X ≤ Y < Z = W. Chaining gives X < W, hence C. Y… | Decode: '%' is '≤', '#' is '<', '&' is '='. So X ≤ Y < Z = W. Chaining gives X < W, hence B. Y > W is wrong since Y < Z = W; X = … |
| 10 | Statements: R > S; S = T; T < U. Which of the follo… | Statements: R > S = T < U. Because R > S and S = T, we get R > T, so C holds. T > S is false (… | Statements: R > S = T < U. Because R > S and S = T, we get R > T, so B holds. T > S is false (T = S), R = T is false, and R < U c… |
| 24 | Statements: P ≥ Q; Q > R; R = S. Which of the follo… | Statements: P ≥ Q > R = S. From P ≥ Q and Q > R we get P > R, so C. Q = S is false because Q >… | Statements: P ≥ Q > R = S. From P ≥ Q and Q > R we get P > R, so A. Q = S is false because Q > R = S; P = S and S > P are not sup… |
| 30 | Statements: P < Q; Q ≤ R; R = S; S < T. Which of th… | Statements: P < Q ≤ R = S < T. Chaining gives P < S, so C. Q = S is not certain since Q ≤ S; P… | Statements: P < Q ≤ R = S < T. Chaining gives P < S, so D. Q = S is not certain since Q ≤ S; P = S is false, and Q > S is impossi… |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/inequality.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 547 (1-based question numbers)

Each question gives a chain of coded or direct inequalities. The chain was
parsed into strict (`>`, `<`) and non-strict (`>=`, `<=`) relations, and every
option was classified by enumerating all models over values `0..n` for `n`
variables. An option that is true in every model is definitely true.

### Result: 0 wrong keys

Every question has exactly one definitely-true option, and it matches the key.
Examples:

- Q1: `P > Q > R < S` gives `P > R`, key C (now A after rebalancing).
- Q13: `P < Q < R < S` gives `P < S`, key D.
- Q17: `A >= B = C <= D >= E < F` gives `B <= D`, key C.
- Q41: `M = N = O = P > Q` gives `M = P`, key B.

Five keys moved only for position balance: Q1 C→A, Q3 C→B, Q11 C→B,
Q25 C→A, Q31 C→D. The keyed expressions did not change. Spread
A10 B10 C16 D10 became **A12 B12 C11 D11**.

### Gate tooling fix

All 184 options are symbolic expressions such as `P > R` and `Q = S`. They are
the same in both languages and need no translation, but the LANG check treated
them as untranslated prose. `audit_file.py` now has a scoped `inequality`
exception for `inequality_coded` and `inequality_direct` files whose options all
match `[A-Z] op [A-Z]`.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 46/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index; spread A12 B12 C11 D11 |
| `no_removal.py` | **46→46, 184→184** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **51/51 OK** (46 confirmed + 5 corrected) |
| independent model scan | **46/46**, 0 keys changed |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'` |

### Pre-existing backlogs

`dup_answers.py`, `superlatives.py` and `unverified_check.py` report nothing for
this file.
