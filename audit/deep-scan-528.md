# Deep scan, batch 528 — assertion and reason (50 questions)

Every A/R pair was truth-tested from the two statements, not from the key. The
five-code order is fixed, so option shuffling is not applicable.

## Findings

- **Q8 unsourced epithet**: "Colosseum of the East" is not on the Rang Ghar
  article; the assertion now uses the supported historic amphitheatre fact.
- **Q30 precision**: New Delhi is the capital; Delhi is the union territory.
- **Q37 unsourced detail**: the Dilli-Jeypore coalfield has no article; the
  assertion now uses the first coal mine near Ledo.
- **No wrong keys**: 50/50 truth values matched.
- **Q45-Q48 both false**, keyed E, checked individually.
- **Schema**: five options preserved under R54; gate run with `--allow-5`,
  scoped to `type: assertion_reason`.

## Distribution

| Pattern | Questions | Key |
|---|---|---|
| Both true, R explains A | Q1-Q22, Q49, Q50 | A |
| Both true, R does not explain | Q23-Q33 | B |
| A true, R false | Q34-Q40 | C |
| A false, R true | Q41-Q44 | D |
| Both false | Q45-Q48 | E |

## Final

- Gate: **PASS 50/0** with `--allow-5`.
- Crosscheck **A0 C0 E0 F0**; removal **50→50, 250→250**.
- Quotes **53/53**; coverage missing=[] extra=[].
- Independent truth-value verification **50/50**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
