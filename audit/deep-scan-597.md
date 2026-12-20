# Batch 597 deep scan — books-authors/question-002.json

1 list-schema question. Source: Wikipedia, *International Booker Prize* (2026 winners table
and prose), cross-checked against *Taiwan Travelogue*, *Yang Shuang-zi* and *Lin King*.

| Q | Question | Answer | Status | Source |
|---|---|---|---|---|
| 0 | Who won the International Booker Prize 2026? | Yang Shuang-zi and translator Lin King, for Taiwan Travelogue | corrected explanation | https://en.wikipedia.org/wiki/International_Booker_Prize |

## Findings

- The 2026 winners table lists **Yang Shuang-zi** (Taiwan) and translator **Lin King** for
  *Taiwan Travelogue* (Mandarin Chinese).
- The prose says the winner was announced on **19 May 2026 at Tate Modern** and that
  *Taiwan Travelogue* is “the first book written in Mandarin and the first book by a
  Taiwanese author to win.”
- The old explanation named only Yang Shuang-zi and said “translated from Mandarin”. It now
  names both winners and says “originally written in Mandarin”.
- No key, option or question text changed. `audit_file.py` PASS 1/0; `verify_quotes.py`
  1 OK; `deep_check.py` 1 OK.
