# Short Notes — data contract

Short Notes are the quick-revision pages at `/short-notes/` (English) and
`/as/short-notes/` (Assamese). They are **pre-rendered static HTML**: the data
in this folder is compiled into committed pages by
`node tools/build-short-notes.js`, which is what GitHub Pages serves. Editing
a JSON file here does nothing on the live site until that script is run.

## Adding a note

1. Create `data/short-notes/notes/<slug>.json`. The file name is the slug used
   in the URL (`/short-notes/<category>/` groups notes by category; the slug
   is the anchor `#note-<slug>`).
2. `category` must be a `slug` from `categories.json`.
3. Write both languages. Missing Assamese text is a review blocker, not a
   fallback — the two pages must say the same thing.
4. Regenerate and check:

```bash
node tools/build-short-notes.js          # writes pages + sitemap entries
node tools/build-short-notes.js --check  # exits 1 if a page is out of date
node tools/seo-audit.js                  # titles, descriptions, duplicates
```

Commit the JSON **and** the regenerated HTML. The build is idempotent.

## Note file shape

```json
{
  "slug": "vitamins",
  "category": "vitamins",
  "order": 10,
  "updated": "2026-12-11",
  "sources": [
    { "title": "Vitamin", "url": "https://en.wikipedia.org/wiki/Vitamin" }
  ],
  "en": {
    "title": "Vitamins and Deficiency Diseases",
    "intro": "One short paragraph: what this note covers and why it is asked.",
    "facts": [["Fat-soluble vitamins", "A, D, E, K"]],
    "sections": [{ "h": "Good sources", "points": ["Vitamin A — milk, butter…"] }],
    "table": {
      "head": ["Vitamin", "Chemical name", "Deficiency disease"],
      "rows": [["A", "Retinol", "Night blindness"]]
    },
    "tip": "One line on how the examiner turns this into a question."
  },
  "as": { "…same keys, Assamese text…": "" }
}
```

- `facts` is the highlighted box at the top: label → value pairs only, no
  sentences. Keep it to about 5–7 pairs.
- `sections` and `table` are optional; a note needs `facts` or `sections`. A
  section may carry its own `table` (heading, table, then any bullets), which is
  how one note holds several lists — see the countries note.
- A two-column table of feature/value pairs can set `"kv": true`; on a phone the
  first cell then becomes a bold title line and the second the body text.
- A table with `"serial": true` marks its first column as a serial number: on a
  phone that column becomes a `#1` badge and the second column becomes the card
  title. Without `kv` or `serial`, the first column becomes the card title and
  the rest read as label/value pairs — right for a table like the state symbols,
  where the first cell names the row.
- A table can set `"nowrap": [3]` to stop the listed columns (zero-based) from
  wrapping. Use it for short values such as lengths or years that look wrong
  split over two lines.
- `chart` is optional and draws a horizontal bar chart above the sections. Use
  it when the numbers themselves are the lesson (areas, lengths, populations):

```json
"chart": {
  "title": "Area of each national park (sq km)",
  "max": 1090,
  "bars": [{ "label": "Kaziranga", "value": 1090, "text": "~1,090" }]
}
```

  `max` is the value that fills the full bar; `text` is what the reader sees, so
  keep the `~` and the units there. Order the bars the way you want them read —
  usually descending.
- `sources` is rendered at the end of the note, so cite the reference the
  facts came from.
- `order` sorts notes inside a category (default 100).

## Sections (the filter row)

`categories.json` also carries `groups` — the filter chips shown above the card
grid. A group is never a subject: do not add a category whose slug equals a
group slug, or it will show up as a card as well. (Assam History, Indian History, World History, Assam Geography, Indian
Geography, World Geography, Polity & Constitution, Science, Awards & Culture,
Others). Each category picks one with its `group`
field; anything unset falls back to `others`. Filters are client-side only:
with JavaScript off every card stays visible.

## Category file

`categories.json` holds the subject chips, in display order:

```json
{ "slug": "assam-history", "icon": "landmark", "color": "#7c3aed",
  "en": { "name": "Assam History", "blurb": "One sentence shown on the card." },
  "as": { "name": "অসমৰ ইতিহাস", "blurb": "…" } }
```

A category with no note files still appears in the card grid as a dashed
"Soon" card, but gets no page. Adding the first note for it creates the
page on the next build. `icon` is a key from the `ICONS` map in
`tools/build-short-notes.js` (`landmark`, `book`, `globe`, `river`, `mountain`,
`coins`, `leaf`, `crown`, `scale`, `music`, `calendar`, `flag`, `map`, `users`,
`bridge`, `droplet`, `sun`, `award`, `flask`, `plane`, `paw`, `lotus`).

## Owner rules that apply here

- **ASCII digits only, in both languages.** `7`, not `7`. Every number in a
  note, table cell or fact value.
- No Assamese text in the English object and no English body text in the
  Assamese object (proper nouns and SI symbols are fine).
- Every fact needs a source the note can link to.
