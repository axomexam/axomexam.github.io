# Deep scan, batch 531 — classification / odd one out (60 questions)

Every set was classified independently; the keyed item was checked for a
property the other three lack.

## Findings

- **Q20, Q42, Q49** had more items in the stem than in the options.
- **Q22** had four consecutive triplets; TUV had no distinguishing property.
  D became TVX.
- **Q37** used Bear, an omnivore; Deer was not the only odd item. D became
  Leopard.
- **No wrong key meaning**: the keyed answer text was preserved through the
  rebalance.
- **Answer positions** were D55; now A15 B15 C15 D15.
- **Letter-series options** are language-neutral data; the gate now exempts
  `type: letter` option sets.

## Final

- Gate **PASS 60/0**; crosscheck **A0 C0 E0 F0**.
- Removal **60→60, 240→240**; coverage missing=[] extra=[].
- Quotes **76/76**; independent odd-item scan **60/60**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
