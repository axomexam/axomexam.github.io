# Open items register (as of batch 798)

Nothing in this file is closed by saying it is closed. Every line names a number that a command printed.

## Closed and gate-verified

| File | Items | Gate | crosscheck | removal |
|---|---|---|---|---|
| `adre-grade-3/.../vocabulary/fill-in-the-blanks` | 262 | **PASS 262/262** | A0 C0 E0 F0 G0 | 262→262 |
| `adre-grade-3/.../vocabulary/idioms-phrases` | 344 | **PASS 344/344** | A0 C0 E0 F0 G0 | 344→344 |
| `assam-police/.../assam-history` | 409 | **PASS 409/409** | A0 C0 E0 F0 G0 | 409→409 |

## Open — must be finished before the file can be called audited

### 1. `assam-police/.../assam-history` — **CLOSED (batch 799)**
- keys read end to end; fixed Q114 Barnadi, Q287 epithet, Q350 nomination, Q21/Q50/Q143/Q278 structural
- explanation gate: **PASS 409/409**; Assamese digits converted to ASCII (Q278, Q287)
- crosscheck A0 C0 E0 F0 G0, nothing removed

### 2. `adre-grade-3/.../rivers-mountains-states` — 380 items
- keys read: 45 of 380 (no wrong key found in that stretch)
- **explanation gate: 372 failing** — `EXPL.as_tautology 366`, `EXPL.en_tautology 348`, `en_too_short 346`, `as_too_short 345`, `as_stub_of_en 16`
- **25 reverse-duplicate pairs remain** (56 found, 31 replaced with distinct facts)
- **crosscheck A1** — one flag whose location is not yet pinned
- **items 45–380 unread**
- batch 797's twelve dam items have thin explanations — recorded as owed, not done

## Rule this register exists to enforce

A ledger may only record a gate result that the command printed in the same session. Batch 794 broke that and the register was
written after the mistake was found.
