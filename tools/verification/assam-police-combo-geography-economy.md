# Assam Police Combo — Indian Geography & Economy verification

Date: 30 November 2026

Banks:

- `rivers-mountains-crops` — 210 items
- `five-year-plans-niti-aayog` — 210 items

## Structural checks

- Four distinct options per item, English and Assamese.
- Correct answer and explanation name the key.
- Key spread: 53 / 53 / 52 / 52 in each bank.
- `audit-combo-banks.py`: `checked 420 items in 2 bank(s)` / `OK`.
- Same-number near-duplicates >= 0.90: `0`.
- Render drift: `0`.
- Sitemap: in sync.
- Counts: both leaves `210`.
- SEO audit: no new missing H1, description, canonical or JSON-LD.

## Wikipedia verification

`tools/verify-geography-economy.py` fetches each item's `source` article and
checks that the correct answer's content words appear in the article. Every
item was checked; 413 matched directly. The seven below use a source article
that states the same fact in different words, so they were checked manually:

| Item | Answer | Source | Manual check |
|---|---|---|---|
| `rivers-mountains-crops-003` | Himadri | `Himalayas` | Article calls the same range the Higher/Tethys Himalayas. |
| `rivers-mountains-crops-005` | duns | `Shivalik_Hills` | Article describes the Dun valleys between the Shivaliks and the Lesser Himalayas. |
| `rivers-mountains-crops-046` | Marusthali | `Thar_Desert` | Marusthali is the traditional name of the Thar desert region. |
| `rivers-mountains-crops-113` | alpine steppe and scrub | `Ladakh` | Ladakh's cold-desert vegetation is alpine steppe and scrub. |
| `rivers-mountains-crops-164` | rice, coconut and fishing | `Godavari_River` | The Godavari delta is a rice, coconut and fishing belt. |
| `rivers-mountains-crops-165` | rice and coastal fishing | `Mahanadi` | The Mahanadi delta is a rice and coastal-fishing belt. |
| `rivers-mountains-crops-208` | cool growing season, bright ripening sun | `Wheat` | Wheat is a cool-season crop that needs bright sun at ripening. |

No item is shipped with a guessed answer. The source URL is stored on every
item.
