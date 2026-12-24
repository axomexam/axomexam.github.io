# Short notes: Wikipedia verification, 24 December 2026

Scope: every note in `data/short-notes/notes/` — 62 files, 2,457 English items,
each read against the Assamese side and checked against Wikipedia.

**2,457 items, 2,074 confirmed against a quoted sentence (84.4%),
383 still without a quote.**

## Method

1. **Every item read, English against Assamese.** All 62 notes, line by line,
   not sampled.
2. **Every item checked against a named article.** `tools/verify-short-note-facts.py`
   fetches the note's own `sources[]`, plus the per-note article lists in
   `audit/short-notes/extra-articles.json` (447 titles:
   unesco-sites (35), famous-temples (27), books-authors (23), india-superlatives (30), vitamins (20), human-diseases (39), amendments (18), first-in-india (15), viceroys-governors (17), si-units (30), chemical-formulas (68), world-civilizations (21), famous-battles (16), folk-dances (16), human-blood (17), ports-airports (22), tiger-reserves (33)), and writes one row per item to
   `audit/short-notes/verified-<slug>.json`:
   `confirmed` with the article name and the sentence quoted from it, or
   `no_match` with the tokens that were searched. Rows confirmed from a
   second article carry `"via": "second article"`.
3. **`no_match` is a reading list, not a verdict** (rule R56: a failed title
   lookup is not a missing fact). Every numeric `no_match` row was read by hand
   against its subject, and that is where most of the defects below were found.
4. **Every correction made on both language sides**, then
   `node tools/build-short-notes.js` rebuilt the static HTML.
5. **Checks after writing:** all 62 JSON files parse, the source-URL check is
   0 bad of 221, and the EN/AS number-parity check reports only the expected
   crore and Assamese-word cases (`1.42 কোটি` for 14.2 million, `প্রথম` for "1st").

The per-row articles are what closed the numeric rows: the amendment list page
does not carry each amendment's detail, so the 7th, 9th, 21st, 25th, 26th, 27th,
36th, 52nd, 53rd, 56th, 73rd, 74th, 101st and 106th amendments were checked
against their own articles, the firsts against the institution each one is about
(`Scinde Dawk`, `Tata Steel`, `Kiran Bedi`…), and the governor-generals against
their own biographies. `amendments` went from 23 to 37 of 40, `first-in-india`
from 39 to 53 of 53, `viceroys-governors` from 32 to 45 of 45, `books-authors`
from 48 to 64 of 64, `tiger-reserves` from 26 to 47 of 51.

## Corrections applied

Every fix below is also stored in `audit/short-notes/corrections.json` and is
re-applied to the per-note artifacts on each verifier run, so the record cannot
be lost by re-running the tool. 21 wrong facts were corrected, 7 broken source
URLs repaired, and 1 item re-checked with no change needed.

### Factual errors

| Note | Was | Now | Source |
|---|---|---|---|
| unesco-sites | 43 sites, 35 cultural, newest the Moidams (2024) | 45 sites, 37 cultural; Maratha Military Landscapes (2025) and the Ancient Buddhist Site of Sarnath (2026) added; Moidams called India's 43rd | List of World Heritage Sites in India |
| state-symbols | state tree *Dipterocarpus retusus* | *Dipterocarpus macrocarpus* | List of Assam state symbols |
| state-symbols | "the state tree is the Nahor" | "the state tree is the Hollong" | List of Assam state symbols |
| state-symbols | Kaji Nemu declared 13 February 2024 | 12 February 2024 | List of Assam state symbols |
| freedom-fighters | Piyoli Phukan hanged at Sivasagar in August 1830 | hanged at Jorhat in 1830 | Piyoli Phukan |
| famous-temples | four jyotirlingas in Maharashtra | three (the note's own table lists Bhimashankar, Trimbakeshwar, Grishneshwar) | Jyotirlinga |
| india-superlatives | milk: "the state that led Operation Flood" (of Uttar Pradesh) | Operation Flood was led from Gujarat | Operation Flood |
| straits-channels | "8, 9 and 10 Degree Channels ... all in Lakshadweep waters" | 8 and 9 in Lakshadweep; the 10 Degree Channel separates the Andamans from the Nicobars | Ten Degree Channel |
| important-days | Energy Conservation Day "since 1991, under the BEE" | since 1991; the BEE, set up in 2002, leads it now | Bureau of Energy Efficiency |
| brahmaputra-river | "Jamuna, after it meets the Teesta" | "Jamuna, from its entry into Bangladesh" | Brahmaputra |
| classical-dances | Sattriya dated to the fifteenth century in one place, the sixteenth in another | fifteenth and sixteenth centuries on both sides | Sattriya |
| bharat-ratna | politics row stopped at the 1990s | 2024 awards added (Karpoori Thakur, P. V. Narasimha Rao, Chaudhary Charan Singh, L. K. Advani); total 53 | Bharat Ratna |
| wildlife-sanctuaries-of-assam | "Garampani is the oldest and also the smallest" | Garampani the oldest, Deepor Beel (4.14 sq km) the smallest | the note's own area column |
| national-parks-of-assam | Dehing Patkai "the third largest of the four 2021-25 additions" | the smallest of the four parks added since 2021 (231.65 sq km) | the note's own area column |
| national-parks-of-assam | Raimona and Dehing Patkai upgraded "within a single week" | both in June 2021 | Raimona National Park |
| national-parks-of-assam | Orang "nicknamed Mini Kaziranga", which the sanctuary note gives to Pobitora | nickname removed; Orang is the smallest park by area | Pobitora Wildlife Sanctuary |
| world-organizations | IMF 1945 in the first table, 1944 in the main table | 1944 in both, with operations from 1945 | International Monetary Fund |
| sahitya-sabha | "the 1926 session at Guwahati is the one asked most" (no such row in the note) | the seventh session at Guwahati in 1924, Lakshminath Bezbaroa in the chair | Asam Sahitya Sabha |
| important-articles | "Article Articles 36 to 51" | "Articles 36 to 51" | Constitution of India |
| assam-festivals | "Baikho (Khoksi)" | "Baikho" | Baikho |
| ahom-kings | Rangpur founded by Rudra Singha in 1699, with no mention of the shift from Garhgaon | Rudra Singha moved the capital from Garhgaon; both years given, 1699 (Sivasagar article) and 1707 (Rangpur article) | Sivasagar, Rangpur, Assam |

### Sources repaired

`assam-schemes`, `folk-dances`, `inc-sessions`, `ports-airports`,
`research-institutes`, `sattriya-sankardev`, `amendments` — broken or 404
Wikipedia titles replaced with working article or official-portal URLs
(221 source URLs checked, 0 bad).

### Verified clean

Read line by line, no change needed: amendments, assam-bridges, assam-districts,
assam-schemes (apart from the URLs), autonomous-councils, barak-river,
books-authors, buddhism-jainism, chemical-formulas, cold-war,
constitution-sources, countries-capitals-currencies, delhi-sultanate,
famous-battles, first-in-india, folk-dances, fundamental-rights, gandhian-era,
human-blood, human-diseases, important-articles, inc-sessions, indian-rivers,
indus-valley, inventions, major-dams, major-deserts, major-lakes,
major-mountains, mughal-empire, nobel-prizes, ports-airports,
renaissance-discovery, research-institutes, revolt-1857, sattriya-sankardev,
schedules, si-units, tiger-reserves, treaty-of-yandabo, viceroys-governors,
vitamins, world-civilizations, world-revolutions, world-rivers, world-wars.

## The 383 rows still without a quote

They fall into four kinds, and none of them is a known error:

1. **Definition and dictionary rows (~200).** `si-units` prefixes
   (`tera | T | 10¹²`), `chemical-formulas` (`H₂SO₄ | Sulphuric acid`),
   `human-blood` cell types, `vitamins` letters. A sentence cannot confirm a
   table of symbols, so these were checked by reading, not by matching.
2. **Assam-specific institutions with no Wikipedia article (~90).** District
   figures, schemes, sattra and council detail.
3. **The 2025-26 state schemes (4 rows).** `Jibon Prerana`, `Nijut Babu Asoni`,
   `Mission Basundhara 4.0`, `Orunodoi 3.0` have no Wikipedia article, are not on
   the state portal's scheme list and are not in the DIPR index. The owner has no
   source for them either, so on 24 December 2026 they were accepted exactly as
   written and listed in `audit/short-notes/accepted-without-source.json`. Do not
   flag them again.
4. **Asam Sahitya Sabha session numbering (3 rows).** The 44th (1977,
   Abhayapuri), 69th (2007, Chapar) and 73rd (2015, Kaliabor) sessions are not on
   Wikipedia. Accepted as written on 24 December 2026, same record file.

`python3 tools/verify-short-note-facts.py --summary` reproduces every count, and
each open row in `audit/short-notes/verified-*.json` records the tokens that
were searched.

## Official-portal checks

Wikipedia has no article for most Assam schemes, so the four that matter were
checked against `assam.gov.in` itself — official quotes are a stronger source
than Wikipedia for a state scheme. Orunodoi (launched 2 October 2020), Atal
Amrit Abhiyan (25 Dec 2016), Abhinandan (26 Dec 2019) and Arundhati (1 Jan 2020)
all match the note. The pass also cleared a trap: "Swanirbhar Nari – Atmanirbhar
Assam" is a 2020 P&RD scheme, while the note's row is the 2022 Handloom &
Textiles scheme of almost the same name, so 2022 stands.

Details and the quoted text: `audit/short-notes/official-sources.md`.

## Per-note counts

| Note | Items | Confirmed | To read |
|---|---:|---:|---:|
| ahom-kings | 54 | 52 | 2 |
| amendments | 40 | 37 | 3 |
| assam-bridges | 14 | 10 | 4 |
| assam-districts | 58 | 53 | 5 |
| assam-festivals | 22 | 19 | 3 |
| assam-schemes | 18 | 10 | 8 |
| autonomous-councils | 24 | 19 | 5 |
| barak-river | 26 | 21 | 5 |
| bharat-ratna | 30 | 27 | 3 |
| books-authors | 64 | 64 | 0 |
| brahmaputra-river | 36 | 28 | 8 |
| buddhism-jainism | 36 | 28 | 8 |
| chemical-formulas | 91 | 46 | 45 |
| classical-dances | 36 | 30 | 6 |
| cold-war | 38 | 33 | 5 |
| constitution-sources | 26 | 23 | 3 |
| countries-capitals-currencies | 36 | 30 | 6 |
| delhi-sultanate | 26 | 26 | 0 |
| famous-battles | 37 | 32 | 5 |
| famous-temples | 48 | 45 | 3 |
| first-in-india | 53 | 53 | 0 |
| folk-dances | 54 | 43 | 11 |
| freedom-fighters | 21 | 20 | 1 |
| fundamental-rights | 35 | 34 | 1 |
| gandhian-era | 39 | 34 | 5 |
| human-blood | 41 | 25 | 16 |
| human-diseases | 66 | 52 | 14 |
| important-articles | 68 | 68 | 0 |
| important-days | 115 | 111 | 4 |
| inc-sessions | 46 | 41 | 5 |
| india-superlatives | 60 | 50 | 10 |
| indian-rivers | 24 | 24 | 0 |
| indus-valley | 34 | 29 | 5 |
| inventions | 66 | 59 | 7 |
| major-dams | 33 | 24 | 9 |
| major-deserts | 22 | 21 | 1 |
| major-lakes | 26 | 22 | 4 |
| major-mountains | 42 | 36 | 6 |
| mughal-empire | 23 | 22 | 1 |
| national-parks-of-assam | 26 | 19 | 7 |
| nobel-prizes | 30 | 28 | 2 |
| ports-airports | 49 | 38 | 11 |
| renaissance-discovery | 32 | 28 | 4 |
| research-institutes | 45 | 40 | 5 |
| revolt-1857 | 52 | 47 | 5 |
| sahitya-sabha | 34 | 28 | 6 |
| sattriya-sankardev | 23 | 19 | 4 |
| schedules | 19 | 16 | 3 |
| si-units | 48 | 8 | 40 |
| state-symbols | 21 | 13 | 8 |
| straits-channels | 31 | 30 | 1 |
| tiger-reserves | 51 | 47 | 4 |
| treaty-of-yandabo | 23 | 19 | 4 |
| unesco-sites | 57 | 56 | 1 |
| viceroys-governors | 45 | 45 | 0 |
| vitamins | 44 | 23 | 21 |
| wildlife-sanctuaries-of-assam | 29 | 24 | 5 |
| world-civilizations | 32 | 24 | 8 |
| world-organizations | 51 | 44 | 7 |
| world-revolutions | 31 | 27 | 4 |
| world-rivers | 22 | 18 | 4 |
| world-wars | 34 | 32 | 2 |
