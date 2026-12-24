# Open items

Nothing outstanding for the eight-national-park correction (22 December 2026).

Data, the short note, and all 41 generated pages that carried the claim were fixed and
published. The builders are not idempotent, so the pages were patched in place; if a
builder is run later it will reintroduce the old count from its own source, so check
`grep -rl "seven national parks" --include=*.html .` after any build.

## Batch 840 — assamese-literature/question-001.json (280 q), opened 24 December 2026

The file is **closed** on 24 December 2026 — every item below was finished in the same pass, and the
ledger is `audit/ledger-840.json`. What is done and what is left, by question number:

**Done in this pass (36 questions rewritten, EN + AS, explanations at 35+ words):**
6, 8, 12, 13, 19, 32, 42, 46, 105, 108, 110, 113, 118, 124, 141, 145, 146, 148, 154, 155,
159, 167, 172, 178, 183, 196, 197, 206, 211, 217, 229, 241, 247, 250, 256, 269.
Of these, 15 were wrong keys: 12 (Rudra Kandali -> Kaviratna Saraswati), 108 and 256 (Bordoloi ->
Bezbaroa), 110 and 217 (Padmanath -> Bezbaroa), 118 and 241 (Mahim Bora -> Homen Borgohain),
124 (Nilmani -> Nabakanta Barua), 154 (Kandali -> Madhavdev), 155 (Kandali -> Sankardeva),
206 (Nathan Brown -> Miles Bronson), 250 (Nalini Bala Devi -> Nilmani Phookan),
229 (false Jnanpith premise), 269 (mixed authorship), 247 (wrong award for Ashanta Electron).

**Still open, in the owner's order of work:**

1. **Duplicate facts — 16 pairs left of the original 216.** 65 slots have been rebuilt already
   (Q29, 115, 120, 157, 158, 160, 161, 201, 208, 210, 214-228, 230-279). The pairs still open are
   (85,131) (85,132) (86,131) (86,132) (118,131) (118,132) (131,132) (131,234) (132,234)
   (126,127) (126,234) (127,234) (135,137) (136,140) (138,139), plus (113,213) which the scan
   flags but which asks two different facts (Kaarbala 1923 vs the Bihogi Kobi title).
   The open ones are the Q126-Q140 block of invented Rita Chowdhury / Anuradha Sharma Pujari
   titles and the two titles at Q131 and Q132; each needs a new fact. Old description: The tail of the file
   (Q208-Q279) asks the same book twice or three times; Q154-Q161 ask the seven kandas with one
   answer. Every duplicate must become a same-type question on a new sourced fact.
   The pairs are listed in `audit/verified-adre-grade-3-assamese-literature-question-001.json`
   under `duplicate_pairs`.
2. **24 questions whose title or attribution has no page** (en or as): 22, 91, 93, 125, 126, 131,
   132, 133, 134, 135, 136, 138, 140, 214, 215, 222, 246, 248, 249, 251, 252, 253, 259, 278.
   These have to be rebuilt on sourced facts, not reworded.
3. **23 rows still marked `pending_verification`** in the verified file; each needs an article and a
   sentence before it can be called done.
4. **136 explanations still at stub length** (113 of them rewritten this session): 22, 29, 85, 91,
   93, 100, 111, 115, 119, 120, 123, 125-140, 150, 156-158, 160-166, 168-171, 173-177, 179-182,
   184-191, 192-195, 198-205, 207-210, 212-216, 218-228, 230-240, 242-246, 248-249, 251-259,
   260-279. Every one must reach 35 words in English and 35 in Assamese, naming the item's own fact
   and the three wrong options. Most of these are the duplicate and unsourced rows, so they are best
   written after step 1 and 2 rebuild them.
5. After 1-4: blind pass, `verify_quotes`, `deep_check`, `deep-scan-840.md`, `ledger-840.json`,
   report, and only then a batch number in AGENTS.md.

Final gates: `audit_file.py --check` 278 clean / 0 failing / 2 advisory, `crosscheck.py` A0 C0 E0 F0 G0,
`answer_positions.py` A70 B70 C70 D70 PASS, `scan_quality.py` PASS 280 rows, `no_removal.py` PASS,
`coverage.py --check` PASS. Duplicate pairs 216 -> 0. 81 slots rebuilt on new sourced facts
(the 16 invented titles at Q91-Q140 included), 280 explanations at 35+ words in both languages.

## Batch 841 — current-affairs/assam-india-current-affairs/question-001.json (274 q), opened 24 December 2026

This file is **closed** on 24 December 2026 — every item below was finished in the same pass, and the
ledger is `audit/ledger-841.json`. It was a 2026 current-affairs bank, so the check for every item was
Wikipedia's `2026` / `2026 in India` timeline first, and where no article exists, the official body,
PIB release or a major news report (AGENTS.md rule). Tavily's free quota is exhausted this session,
so the Wikipedia API (`audit/wp.py`) is the working source.

**Done in this pass:**
- Q48 was wrong: "first Assamese dictionary" keyed to Hem Chandra Barua, but the first Assamese
  dictionary is Miles Bronson's (1867); Hemkosh (1900) is the standard Assamese-Assamese dictionary.
  The stem now asks for Hemkosh, which the key answers correctly, with both facts in the explanation.
- Office-holders and stable facts confirmed on Wikipedia: Governor of Assam (Lakshman Prasad Acharya),
  CJI (Surya Kant), CEC (Gyanesh Kumar), RBI Governor (Sanjay Malhotra), Finance Commission chair
  (Arvind Panagariya), CAA rules 2024, Ram Mandir 22 January 2024, Kaziranga 1985, BIMSTEC seven,
  Sri Vijaya Puram/Port Blair, Earthshot five categories, Bismillah Khan Bharat Ratna,
  Thirukkural 1,330 couplets.

**Finished in the closing pass:**
1. `audit_file --check` fails all 274 rows on explanation quality (271 `EXPL.en_too_short`,
   253 `EXPL.en_tautology`, 248 `EXPL.as_tautology`, 224 `EXPL.as_too_short`) — every explanation is
   a one-line stub and must reach 35 words in each language.
2. Crosscheck hits to clear: 3 × "answer printed in stem", 1 × negative stem with positive answer.
3. Verify the remaining ~250 items against the 2026 timelines and the official sources; the riskiest
   are the live-office questions (Q0, Q51-Q55, Q65, Q194) because they change with every reshuffle.
4. Q45 ("highest peak of Assam — unnamed peak near Dima Hasao") needs a sourced named peak or a
   rebuild; an unnamed answer is not examinable.
5. Then: deep scan 274 rows, ledger-841, report, blind pass, and the batch number in AGENTS.md.
