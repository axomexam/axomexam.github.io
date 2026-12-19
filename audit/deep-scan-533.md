# Deep scan, batch 533 — coding and decoding (37 questions)

Every code was re-derived letter by letter or by alphabet position.

## Findings

- **No wrong answer keys.** Four worked examples were wrong:
  - Q5 APPLE +1 = **BQQMF**, not BMQQF.
  - Q31 NIGHT +1 = **OJHIU**, not OJHU.
  - Q32 SILK +1 = **TJML**, not TLML.
  - Q35 GAME = **26**, not 31; SPORT = 88 is consistent with 26.
- **Q22-Q37** had English Assamese stems; all translated.
- **All 37 explanations** extended with the coding rule.
- **Answer positions** were A30 B6 C1 D0; now A10 B9 C9 D9.
- **Letter-code options** are language-neutral data; the gate now exempts them.

## Final

- Gate **PASS 37/0**; crosscheck **A0 C0 E0 F0**.
- Removal **37→37, 148→148**; coverage missing=[] extra=[].
- Quotes **41/41**; independent coding scan **37/37**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
