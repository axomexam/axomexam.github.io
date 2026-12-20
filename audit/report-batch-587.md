# Batch 587 — appointments-resignations/question-002.json

One question, list schema, no options.

**Fact:** Justice Rajesh Bindal was appointed Chairperson of the National
Company Law Appellate Tribunal on 5 November 2026 and took charge on
19 November 2026, succeeding Justice Ashok Bhushan. Wikipedia: *Rajesh Bindal*
and *National Company Law Appellate Tribunal*.

**Defect:** only `FORMAT.serialization_differs`. The list is now serialised at
indent 4, which is what `audit_file.py` derives for a list file.

## Gates

```
audit_file          PASS 1/0
verified_coverage   PASS 1/1
verify_quotes       1 OK, 0 PART, 0 MISS, 0 ERR
crosscheck          not applicable: no options
answer_positions    not applicable: no options
no_removal          not applicable: list schema
deep_check          not applicable: no options/answer key
```

No factual change was needed.
