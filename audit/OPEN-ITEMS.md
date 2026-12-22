# Open items register (as of batch 798)

Nothing in this file is closed by saying it is closed. Every line names a number that a command printed.

## Closed and gate-verified

| File | Items | Gate | crosscheck | removal |
|---|---|---|---|---|
| `adre-grade-3/.../vocabulary/fill-in-the-blanks` | 262 | **PASS 262/262** | A0 C0 E0 F0 G0 | 262→262 |
| `adre-grade-3/.../vocabulary/idioms-phrases` | 344 | **PASS 344/344** | A0 C0 E0 F0 G0 | 344→344 |
| `assam-police/.../assam-history` | 409 | **PASS 409/409** | A0 C0 E0 F0 G0 | 409→409 |
| `adre-grade-3/.../rivers-mountains-states` | 380 | **PASS 380/380** | A0 C0 E0 F0 G0 | 380→380 |

## Open — must be finished before the file can be called audited

**rivers-mountains-states is closed (batch 812)**: two passes, 380 scan rows with distinct reasoning, gate PASS, crosscheck A0, positions 95/95/95/95, 8 wrong answers fixed.
- `audit/report-batch-794-812.md` is the consolidated report for that file (no per-batch reports were made while it ran - recorded, not hidden).
- **quotes pending**: the verified file has 380 URLs and 380 logic cells but empty quote cells; `Ganga` returns a stub, the article is `Ganges`.

The other three files still need their compliant second pass:
- **fill-in-the-blanks 262: COMPLETE** (batches 814-818, 262 rows). 9 wrong answers: Q26 popular among, Q168 pleasing, Q198/Q256 anxious twins, plus the six two-answer items from batch 787. Q157 duplicate fixed.
- **idioms-phrases 344: COMPLETE** (batches 819-822, 344 rows). 10 duplicate facts removed (Q199, Q268, Q191, Q342, Q147, Q224, Q340 and the earlier ones), all variant spellings of idioms already in the bank.; detection clean
- **assam-history 409: COMPLETE** (batches 823-827, 409 rows). 9 duplicate facts fixed (Q3, Q88, Q187, Q325, Q331, Q335, Q348, Q353 and the batch-813 set).; 4 duplicates fixed in batch 813, Q3 duplicate of Q0 fixed

### 1. `assam-police/.../assam-history` — **CLOSED (batch 799)**
- keys read end to end; fixed Q114 Barnadi, Q287 epithet, Q350 nomination, Q21/Q50/Q143/Q278 structural
- explanation gate: **PASS 409/409**; Assamese digits converted to ASCII (Q278, Q287)
- crosscheck A0 C0 E0 F0 G0, nothing removed



## Rule this register exists to enforce

A ledger may only record a gate result that the command printed in the same session. Batch 794 broke that and the register was
written after the mistake was found.
- exam-mock-sets/dhs-dme/set-1.json: **audited, 0 wrong** (batch 828); verified-quotes file still to be written.
- exam-mock-sets/dhs-dme/set-2.json: **audited, 0 wrong** (batch 829); 1 advisory from audit_file not yet named.
- exam-mock-sets/dhs-dme/set-3.json: **audited, 0 wrong** (batch 830); 1 advisory from audit_file, Q42 scan row is thin by nature.
