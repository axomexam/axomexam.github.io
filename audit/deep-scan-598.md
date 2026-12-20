# Batch 598 deep scan — books-authors/question-003.json

2 list-schema questions. Sources: Indian Masterminds (25 November 2026) for *Beyond AI*;
Asianet Newsable (30 November 2026) and Wikipedia for the Bhupen Hazarika book.

| Q | Question | Answer | Status | Source |
|---|---|---|---|---|
| 0 | Which former IAS officer wrote the 2026 book 'Beyond AI'? | Anurag Goel | confirmed | Indian Masterminds, 25 Nov 2026 |
| 1 | A November 2026 book studies women in the musical works of which Assamese artist? | Bhupen Hazarika | corrected explanation | Asianet Newsable, 30 Nov 2026; Wikipedia |

## Findings

- **Q0:** Indian Masterminds headline: “Beyond AI: Former IAS Officer Anurag Goel's Book
  Explores How India Can Shape the Future”. Author and former-IAS qualifier both match.
- **Q1:** Asianet Newsable headline: “New Book Explores Women and Their Struggles in Bhupen
  Hazarika Songs”. The book is *She in His Melodies: A Tribute to Women in Bhupen Hazarika's
  Iconic Compositions*, released in November 2026. Wikipedia confirms Bhupen Hazarika's
  Bharat Ratna and the 2026 birth centenary.
- No key, option or question text changed. Q1's explanation now names the book and the
  November 2026 release.
- `audit_file.py` PASS 2/0; `verify_quotes.py` 1 OK; `deep_check.py` 1 OK / 1 NOENTRY
  (Q0 has no Wikipedia page and is news-sourced).
