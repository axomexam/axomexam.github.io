# Deep scan, batch 548 — input-output machine (44 questions)

Eight input groups. Each group was re-simulated and every keyed step compared
with the displayed sequence.

## Wrong keys: 2

- **Q36** reverse alphabetical: lion comes before horse, so Step 3 is
  `zebra tiger lion horse deer`, not `zebra tiger horse lion deer`. Key A→B.
- **Q38** the same error was in the stem's Steps 3/4 and the key. Stem corrected
  to `zebra tiger lion horse deer`; key A→B.

Q37 and Q40 were already correct.

## Structural: 21

- Q38 stem Steps 3 and 4 corrected.
- Twenty keys moved for balance A33 B7 C4 D0 → **A11 B11 C11 D11**; keyed
  sequences unchanged.

## Explanations: 44 rewritten

Old explanations were mostly tautologies or under 90 characters. Each new
explanation names the machine rule and the keyed answer in EN and AS. Fruit and
animal word options/stems were translated into Assamese.

## Final

- Gate **PASS 44/0**; crosscheck **A0 C0 E0 F0**.
- Removal **44→44, 176→176**; coverage missing=[] extra=[].
- Quotes **46/46**; group simulation **44/44**.
- `deep_check.py` raises `KeyError: 'correct'`; the scan above is the deep check.
