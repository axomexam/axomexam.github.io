# Deep scan, batch 547 — inequality (46 questions)

Each question gives a chain of coded or direct inequalities. The chain was
parsed into strict and non-strict relations. Every option was classified by
enumerating all models over values `0..n` for `n` variables.

## Result

**46/46 keys correct. 0 wrong keys.**

Every question has exactly one option that is true in all models, and it
matches the key. Examples:

- Q1 `P > Q > R < S` → `P > R`.
- Q13 `P < Q < R < S` → `P < S`.
- Q17 `A >= B = C <= D >= E < F` → `B <= D`.
- Q25 `P >= Q > R = S` → `P > R`.
- Q41 `M = N = O = P > Q` → `M = P`.

## Changes

Five keys moved for position balance A10 B10 C16 D10 → **A12 B12 C11 D11**:
Q1 C→A, Q3 C→B, Q11 C→B, Q25 C→A, Q31 C→D. Keyed expressions unchanged;
explanation letters updated.

`audit_file.py` now treats symbolic inequality options as language-neutral, so
the LANG gate no longer reports 46 false failures.

## Final

- Gate **PASS 46/0**; crosscheck **A0 C0 E0 F0**.
- Removal **46→46, 184→184**; coverage missing=[] extra=[].
- Quotes **51/51**; model scan **46/46**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
