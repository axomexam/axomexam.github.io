# Deep scan, batch 539 — decision making (50 questions)

Each candidate was checked condition by condition; each administrative-action
question was checked against its stated rule.

## The wrong key (1)

- **Q47** old **E (Data insufficient)** → new **D (condition 3 not met)**.
  The medical fitness certificate was expressly not submitted. That is a known
  failure of a mandatory condition, not an unknown attribute. Rinku meets age
  and class 8, so condition 3 is the only failure.

## Correct keys (49)

- Selected: Q4, Q5, Q8, Q10, Q26, Q32, Q46.
- Rejected for a stated condition: Q1, Q2, Q9, Q13-Q15, Q17, Q24, Q25, Q28,
  Q31, Q34, Q36, Q39, Q41, Q50.
- Data insufficient: Q3, Q16, Q43, Q48.
- Administrative action: Q6, Q7, Q11, Q12, Q18-Q23, Q27, Q29, Q30, Q33, Q35,
  Q37, Q38, Q40, Q42, Q44, Q45, Q49.

## Gate

Four- and five-option questions; `--allow-5` scoped to `case_decision` with
five options. Fixed response codes; no positional rebalancing.

## Final

- Gate **PASS 50/0**; crosscheck **A0 C0 E0 F0**.
- Removal **50→50, 231→231**; coverage missing=[] extra=[].
- Quotes **51/51**; independent scan **50/50**, 1 key changed.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
