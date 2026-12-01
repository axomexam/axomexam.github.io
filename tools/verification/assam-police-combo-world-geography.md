# Assam Police Combo — World Geography verification

Date: 29 November 2026

Banks:

- `world-physical-geography` — 150 items
- `world-political-economic-geography` — 150 items

## Structural checks

- Four distinct options per item, English and Assamese.
- 300 distinct English question stems and 300 distinct Assamese stems.
- 300 distinct English explanations and 300 distinct Assamese explanations.
- Every explanation names the correct option and is at least 32 words in both
  languages.
- Answer key spread in each bank: `38 / 38 / 37 / 37`.
- `audit-combo-banks.py`: `checked 300 items in 2 bank(s)` / `OK`.
- Render drift: `0`.
- Sitemap: 3,028 URLs, `missing twins 0`, `missing alts 0`, in sync.
- Every item has a Wikipedia `source` URL.

## Wikipedia verification

All 255 unique source URLs returned HTTP 200. For every item, the correct
answer's significant words were also found in the fetched article text. No
answer depended on a guessed source.

The explanations are built from the source bank's factual sentence, not from a
generic "the question tests..." template. This was a deliberate correction:
the first draft used rotating meta-templates that did not explain the fact and
were unsuitable for a hard-level bank.

One wording trap was corrected during verification. Several source
explanations were written as "The capital city of X is Y", which reverses the
fact. The generator now converts these to "X is the capital city of Y" and the
same fix is covered by the audit.

## Assamese check

The source Assamese text contained machine-translation artefacts, especially
`কিয়` (why) used in place of `কোনটো` / `কাৰ` (which / whose). All affected
questions were rewritten, including canal, strait, waterfall, Ring of Fire,
Dead Sea, lowest-point and longest-river questions.

No item is shipped with a guessed answer. The source URL is stored on every
item.
