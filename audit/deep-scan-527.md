# Deep scan, batch 527 — analogy (73 questions)

Every pair was solved from its relation. The key was checked only after the
answer was derived.

## Findings

- **Q69 wrong key**: Scale was keyed to Length; a weighing scale measures Weight.
- **Q71 wrong stem**: Tezpur is not the capital of Assam; changed to Dispur.
- **Q66 key/explanation mismatch**: key Sock, explanation argued Shoe; now
  supports Sock.
- **Q55 unsourced epithet**: Wikipedia attributes Gateway of Northeast to
  Guwahati, not Assam; stem now asks for Guwahati.
- **Q56 relation mismatch**: Silk : Muga :: Tea : Assam is category to type.
- **Q48 over-claim**: Ganga flows through Uttar Pradesh, not mainly.
- **6 gate failures**: Q15, Q39, Q40, Q41, Q42, Q67.
- **AS parity**: Q40-Q42 Latin options transliterated; Q44 duplicate দল fixed
  to ঝাঁক; spelling mismatches in Q45, Q49, Q52 repaired.

## Verification

- 73/73 answers independently matched.
- 292/292 options present; no EN or AS duplicates.
- 85/85 source quotes verified.
- Gate PASS 73/0; crosscheck A0 C0 E0 F0; removal 73→73.

## Final

- Deep check: the custom schema has `a`, not `correct`, so `deep_check.py`
  raises `KeyError: 'correct'`; this scan is the deep check.
