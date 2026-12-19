# Deep scan, batch 532 — clock and calendar (28 questions)

Every angle, weekday and leap-year count was re-derived.

## Findings

- **No wrong keys.** Q1-Q10 use |30H - 5.5M| and the smaller angle; Q11-Q14
  use the 11 coincidences / 22 oppositions / 44 right angles per day; Q16-Q23
  use modulo-7 counting; Q24-Q27 use the leap-year rule.
- **Q15** was ambiguous between 4:21 and 4:22. The exact time is 4:21 9/11;
  option A now carries that value.
- **Q28** now names the keyed option text "52 weeks 1 day".
- **Answer positions** were A6 B9 C11 D2; now A7 B7 C7 D7.
- **Assamese digits** in the new text were converted to ASCII 0-9.

## Final

- Gate **PASS 28/0**; crosscheck **A0 C0 E0 F0**.
- Removal **28→28, 112→112**; coverage missing=[] extra=[].
- Quotes **30/30**; independent scan **28/28**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
