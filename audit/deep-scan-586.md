# Batch 586 deep scan — appointments-resignations/question-001.json

150 questions, list schema, no options. This is a February-2025 snapshot, not a
2026 live list. Q24 (Gyanesh Kumar, CEC) and Q25 (Vivek Joshi, EC) place it
after 19 February 2025; Q103 still has Atishi as Delhi CM and Q57 still has
Madhabi Puri Buch at SEBI.

## Corrected officeholders

| Q | Was | Now | Source |
|---|---|---|---|
| 56 | Shaktikanta Das | Sanjay Malhotra | RBI governor from 11 Dec 2024 |
| 62 | Sanjay Malhotra | Tuhin Kanta Pandey | Revenue Secretary, Jan 2025 |
| 66 | S. Somanath | V. Narayanan | ISRO chair from 14 Jan 2025 |
| 67 | Dr Jagannath Nayak | Dr. Samir V. Kamat | DRDO chair 2022-2026 |
| 130 | Michel Barnier | François Bayrou | French PM from 13 Dec 2024 |
| 144 | Two mixed IAF claims | Shivangi Singh | First woman Rafale pilot |

## Structural work

- 88 current-style stems now say “as of February 2025”.
- All 150 explanations were expanded with the snapshot date.
- Assamese digits were replaced with ASCII digits.
- The list was serialised at indent 4 because `audit_file.py` derives the
  expected indent from the first object key in a list file.

## Gates

```
audit_file          PASS 150/0
verified_coverage   PASS 150/150
verify_quotes       150 OK, 0 PART, 0 MISS, 0 ERR
crosscheck          not applicable: no options
answer_positions    not applicable: no options
no_removal          not applicable: list schema
deep_check          not applicable: no options/answer key
```

No attempt was made to rewrite the archive as a 2026 live list. The date stamp
is the fix: every current claim is now explicitly February 2025.
