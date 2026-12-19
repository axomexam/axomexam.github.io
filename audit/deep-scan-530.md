# Deep scan, batch 530 — cause and effect (50 questions)

Every pair was classified from the two statements, not matched to the key.

## Findings

- **No wrong keys**: A13 B13 C10 D10 E4 all correct.
- **Nine C questions had an outcome in a cause slot** (Q27-Q30, Q32-Q36); each
  outcome became an action, so "both independent causes" is literally true.
- **Q38/Q40 explanations** named vague common causes; both now name one.
- **Five-code schema preserved** (250 options); gate uses `--allow-5`, now
  scoped to `assertion_reason` and `cause_effect`.

## Distribution

| Pattern | Questions | Key |
|---|---|---|
| I causes II | Q1-Q13 | A |
| II causes I | Q14-Q26 | B |
| Independent causes | Q27-Q36 | C |
| Effects of a common cause | Q37-Q46 | D |
| Effects of independent causes | Q47-Q50 | E |

## Final

- Gate **PASS 50/0** with `--allow-5`.
- Crosscheck **A0 C0 E0 F0**; removal **50→50, 250→250**.
- Quotes **61/61**; coverage missing=[] extra=[].
- Independent pair scan **50/50**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
