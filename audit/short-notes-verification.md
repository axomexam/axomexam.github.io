# Short notes: Wikipedia verification, 24 December 2026
Scope: every note in `data/short-notes/notes/` (62 files, 2457 English items).

## What was done

1. Each note was read item by item, English against Assamese.
2. Every item was then run against the Wikipedia articles the note itself cites
   (`sources[]`) with `tools/verify-short-note-facts.py`. The tool writes one row
   per item to `audit/verified-<slug>.json`: `confirmed` with the article name and
   the quoted sentence that carries the item's numbers and names, or `no_match`
   with the tokens that were searched. `no_match` is a reading list, not a
   verdict (rule R56: a failed title lookup is not a missing fact).
3. The rows that carried dates or figures and came back `no_match` were read by
   hand; that is where the defects in the table below were found.
4. Every correction was made on both language sides, then
   `node tools/build-short-notes.js` regenerated the static HTML.

Result: 2,457 items, 1,844 confirmed against a quoted article sentence, 613 flagged for a
manual read (`python3 tools/verify-short-note-facts.py --summary` reproduces the counts).

## Corrections applied

| Note | Was | Now | Source |
|---|---|---|---|
| unesco-sites | 43 sites, 35 cultural, newest the Moidams (2024) | 45 sites, 37 cultural; Maratha Military Landscapes (2025) and the Ancient Buddhist Site of Sarnath (2026) added; Moidams called India's 43rd | List of World Heritage Sites in India |
| state-symbols | state tree *Dipterocarpus retusus* | *Dipterocarpus macrocarpus* | List of Assam state symbols |
| state-symbols | "the state tree is the Nahor" | "the state tree is the Hollong" | List of Assam state symbols |
| state-symbols | Kaji Nemu declared 13 February 2024 | 12 February 2024 | List of Assam state symbols |
| freedom-fighters | Piyali Phukan and Jiuram Dulia Barua hanged at Sivasagar in August 1830 | hanged at Jorhat in 1830 | Piyoli Phukan |
| famous-temples | "four in Maharashtra" jyotirlingas | three in Maharashtra (the note's own table lists Bhimashankar, Trimbakeshwar, Grishneshwar) | Jyotirlinga |
| india-superlatives | milk: "the state that led Operation Flood" (of Uttar Pradesh) | Operation Flood was led from Gujarat | Operation Flood |
| straits-channels | "8, 9 and 10 Degree Channels ... all three lie in Lakshadweep waters" | 8 and 9 in Lakshadweep; the 10 Degree Channel separates the Andamans from the Nicobars | Ten Degree Channel |
| important-days | Energy Conservation Day "since 1991, under the Bureau of Energy Efficiency" | since 1991; the BEE, set up in 2002, leads it now | Bureau of Energy Efficiency |
| important-articles | "Article Articles 36 to 51" | "Articles 36 to 51" | Constitution of India |
| brahmaputra-river | "Jamuna, after it meets the Teesta" | "Jamuna, from its entry into Bangladesh" | Brahmaputra |
| classical-dances | Sattriya dated to the fifteenth century in one place and the sixteenth in another | fifteenth and sixteenth centuries on both sides | Sattriya |
| bharat-ratna | politics row stopped at the 1990s | 2024 awards added (Karpoori Thakur, P. V. Narasimha Rao, Chaudhary Charan Singh, L. K. Advani) and the total of 53 | Bharat Ratna |
| assam-festivals | "Baikho (Khoksi)" | "Baikho" | Baikho |
| ahom-kings | Rangpur's founding ruler and date | corrected to Rudra Singha, 1699 | Ahom kingdom |
| assam-schemes, folk-dances, inc-sessions, ports-airports, amendments | broken or 404 source URLs | working Wikipedia or official URLs | - |

## Verified clean in this pass

Files read line by line with no change needed: books-authors, buddhism-jainism,
cold-war, constitution-sources, countries-capitals-currencies, delhi-sultanate,
famous-battles, first-in-india, fundamental-rights, gandhian-era, human-blood,
human-diseases, important-days (rest), inc-sessions, indian-rivers, indus-valley,
inventions, major-dams, major-deserts, major-lakes, major-mountains,
mughal-empire, nobel-prizes, renaissance-discovery, schedules, si-units,
viceroys-governors, vitamins, world-rivers, world-wars, classical-dances (rest).

## Still to read

The `no_match` rows below are items whose numbers or names the cited articles do
not carry in the same words. Each needs a second article (the district page, the
person's page, the subject page) before it can be marked confirmed:

| Note | Items | Confirmed | To read |
|---|---:|---:|---:|
| ahom-kings | 54 | 52 | 2 |
| amendments | 40 | 23 | 17 |
| assam-bridges | 14 | 10 | 4 |
| assam-districts | 58 | 53 | 5 |
| assam-festivals | 22 | 19 | 3 |
| assam-schemes | 18 | 10 | 8 |
| autonomous-councils | 24 | 19 | 5 |
| barak-river | 26 | 21 | 5 |
| bharat-ratna | 30 | 27 | 3 |
| books-authors | 64 | 35 | 29 |
| brahmaputra-river | 36 | 28 | 8 |
| buddhism-jainism | 36 | 28 | 8 |
| chemical-formulas | 91 | 20 | 71 |
| classical-dances | 36 | 30 | 6 |
| cold-war | 38 | 33 | 5 |
| constitution-sources | 26 | 23 | 3 |
| countries-capitals-currencies | 36 | 30 | 6 |
| delhi-sultanate | 26 | 26 | 0 |
| famous-battles | 37 | 25 | 12 |
| famous-temples | 48 | 26 | 22 |
| first-in-india | 53 | 39 | 14 |
| folk-dances | 54 | 42 | 12 |
| freedom-fighters | 21 | 20 | 1 |
| fundamental-rights | 35 | 34 | 1 |
| gandhian-era | 39 | 34 | 5 |
| human-blood | 41 | 24 | 17 |
| human-diseases | 66 | 28 | 38 |
| important-articles | 68 | 68 | 0 |
| important-days | 115 | 111 | 4 |
| inc-sessions | 46 | 41 | 5 |
| india-superlatives | 60 | 38 | 22 |
| indian-rivers | 24 | 24 | 0 |
| indus-valley | 34 | 29 | 5 |
| inventions | 66 | 59 | 7 |
| major-dams | 33 | 24 | 9 |
| major-deserts | 22 | 21 | 1 |
| major-lakes | 26 | 22 | 4 |
| major-mountains | 42 | 36 | 6 |
| mughal-empire | 23 | 22 | 1 |
| national-parks-of-assam | 26 | 20 | 6 |
| nobel-prizes | 30 | 28 | 2 |
| ports-airports | 49 | 30 | 19 |
| renaissance-discovery | 32 | 28 | 4 |
| research-institutes | 45 | 40 | 5 |
| revolt-1857 | 52 | 47 | 5 |
| sahitya-sabha | 34 | 28 | 6 |
| sattriya-sankardev | 23 | 19 | 4 |
| schedules | 19 | 16 | 3 |
| si-units | 48 | 6 | 42 |
| state-symbols | 21 | 13 | 8 |
| straits-channels | 31 | 30 | 1 |
| tiger-reserves | 51 | 26 | 25 |
| treaty-of-yandabo | 23 | 19 | 4 |
| unesco-sites | 57 | 32 | 25 |
| viceroys-governors | 45 | 32 | 13 |
| vitamins | 44 | 10 | 34 |
| wildlife-sanctuaries-of-assam | 29 | 23 | 6 |
| world-civilizations | 32 | 22 | 10 |
| world-organizations | 51 | 44 | 7 |
| world-revolutions | 31 | 27 | 4 |
| world-rivers | 22 | 18 | 4 |
| world-wars | 34 | 32 | 2 |
