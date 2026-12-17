# Deep check of the whole bank — 17 December 2026

Batches 319-322 each ended with "no wrong key", which is not normal for a bank of 12,716
questions. So instead of auditing another file, this pass audited the audit itself. Two new tools
were written and run over every ledger in the repo.

## Method

| tool | question it answers |
|---|---|
| `audit/verify_quotes.py` | is the quote recorded in a ledger really on the page it cites? |
| `audit/deep_check.py` | is the keyed answer itself on that page, and are any other options also supported? |
| `audit/fix_quotes.py` | for a paraphrased quote, print the nearest real passage so it can be replaced |

`verify_quotes.py` normalises wiki markup (links, templates, refs, HTML entities, dashes), splits
the quote on `...` and `|` because ledger quotes join distant parts of a page, and then tests each
fragment. `deep_check.py` adds a fuzzy word test so that Afonso/Alfonso, Ashta Pradhan/Ashtapradhan
or Qutb ud-Din/Qutbuddin are not reported as missing answers.

## Numbers

Ledger entries carrying a source: **5,067**

| | |
|---|---|
| entries with a quote | 582 (11.5%) |
| entries with no quote at all | 4,485 (88.5%) |
| ledger files with zero quotes | 222 |

Quote verification over the 582 quotes:

| status | count | share |
|---|---|---|
| OK — verbatim on the page | 464 | 79.7% |
| PART — some fragments missing | 28 | 4.8% |
| MISS — none of the quote is on the page | 90 | 15.5% |
| ERR — page could not be fetched | 0 | 0% |

Answer-level check over every question that has a Wikipedia source:

| status | count |
|---|---|
| OK — quote and answer both on the page | 1,823 |
| QUOTE — answer on the page, quote paraphrased | 100 |
| ANSWER — answer not found on the cited page | 271 |
| no ledger entry with a wiki URL | 756 |

The 271 `ANSWER` rows were triaged by hand. Almost all are artifacts: a number formatted
differently (`78,438 square km` against `78,438 km2`), a transliteration (`Vaishali` against
`Vaiśālī`), or a paraphrase in the option text (`Large-scale forging by the people` against
"people made counterfeit token coins at home"). The genuine defects are below.

## What was actually wrong

### 1. Meta-stems — questions about the Wikipedia page, not about the subject (19 questions)

The worst find, and invisible to the quality gate. These stems read like audit notes:

- "Which magazine does the **Gunabhiram Barua article** call the first Assamese newspaper?"
- "The **Buranji page says** their details on which conflict agree with Mughal chronicles?"
- "Which of these writers does the **Bezbarua article** place in the Trinity of the Jonaki Era?"
- "Which work, published in 1894, does the **Assamese literature article** call the first novel?"
- "In which month does the **Sankardev article** place his death, on the 7th or 21st?"

They came from rewriting stems to match whatever the source happened to say during batches 200-310.
A candidate never sees a Wikipedia article, so such a stem is not a question. All 19 were rewritten
as plain knowledge questions with the key untouched:

| file | questions |
|---|---|
| assam-literature/set-2 | Q22 |
| assam-literature/set-11 | Q12 |
| assam-literature/set-12 | Q1, Q5, Q19 |
| assam-literature/set-13 | Q5, Q10, Q21 |
| assam-literature/set-14 | Q3, Q8, Q10, Q19 |
| assam-literature/set-15 | Q0, Q8, Q9 |
| assam-literature/set-18 | Q0, Q7, Q10 |
| geography/set-20 | Q24 |

### 2. A question with two correct options

`assam-literature/set-14` Q3 asked which journal carried Saurabh Kumar Chaliha's stories first.
The source names **Banhi, Ramdhenu and Awahan**, so both Banhi and Ramdhenu in the options were
right. The Ramdhenu option became Assam Bandhu, leaving Banhi as the only supported choice. This
is the 308-Q13 class of defect (two options true at once), this time in English.

### 3. Two options the source does not support

- `indian-history/set-18` Q2 spelled the conqueror of Goa **Alfonso**; the article, and the
  explanation beside it, say **Afonso de Albuquerque**. Option text fixed.
- `indian-history/set-18` Q17 asked for the two administrators behind ryotwari and keyed
  "Munro and Read". The Ryotwari article says only that the system "was implemented in British
  India by Sir Thomas Munro"; there is no Wikipedia page for the Read who ran the Baramahal
  survey. A pair cannot be sourced, so the question now asks which administrator the system is
  chiefly associated with, with four single names and Munro keyed. That is the 307-Q8 rule:
  when no option can be supported, change the options.

### 4. Two ledger sources that did not carry the fact

- `indian-history/set-10` Q18 keyed **Lokapriya** for Gopinath Bordoloi and cited the English
  article, which never uses the word. The Assamese article does:
  > তেতিয়াৰ অসমৰ ৰাজ্যপাল জয়ৰাম দাস দৌলতৰামে তেখেতক **লোকপ্ৰিয়** উপাধিৰে বিভূষিত কৰিছিল।

  The source moved to `as.wikipedia.org`. The key was right, the citation was not.
- `indian-history/set-10` Q2 cited *Bakhtiyar Khalji's Tibet campaign*, which no longer resolves
  (404 on the raw endpoint). The fact is on the biography: "Bakhtiyar launched an ill-fated Tibet
  campaign in 1206". Source moved.

### 5. Paraphrased quotes in recent ledgers (118 of 582)

15.5% of quotes are not on the page at all and another 4.8% are partly missing. Examples from
batches 319-322, where the facts were right but the quote was typed from memory:

- Q8 of set-15 (Khalji): the page says the last Mamluk ruler "was killed in the Kailu-Gheri palace
  during the coup known as the Khalji Revolution by Jalal ud din Firuz Khalji", not the sentence
  the ledger carried.
- set-16 Q20 (Shah Jahan): the page says "Aurangzeb had him imprisoned inside the Agra Fort from
  July 1658 until his death in January 1666".
- set-16 Q3 (Babur): the page says the memoirs "are known as the Baburnama and were written in
  Chagatai Turkic, his first language".

The claims survive, the evidence chain did not. That is why 4,485 entries without quotes matter:
for those the ledger asserts verification that cannot be re-checked at all.

## Fixes applied

| file | change |
|---|---|
| assam-literature set-2, 11, 12, 13, 14, 15, 18 | 18 meta-stems rewritten, 18 explanations rewritten in EN and AS, one option replaced (set-14 Q3) |
| geography/set-20 | Q24 meta-stem rewritten with its explanation |
| indian-history/set-18 | Q2 option spelling, Q17 rebuilt on Munro |
| indian-history/set-10 | two ledger sources corrected, two quotes made verbatim |

Every touched file was re-gated: quality gate PASS, crosscheck A0 C0 E0 F0, no-removal PASS,
positions unchanged (no option reorder was needed). Three ledgers were taken to 25/25 verbatim:
`verified-indian-history-set-10.json`, `verified-indian-history-set-18.json` and
`verified-geography-set-20.json`. The assam-literature ledgers carry no quotes at all, so there is
nothing to verify in them until the backlog below is worked.

## Backlog this creates

1. 4,485 ledger entries have no quote. They cannot be re-verified as they stand; each needs its
   source re-read and a verbatim quote added. Do this file by file, newest first.
2. 118 quotes are paraphrased. `python3 audit/fix_quotes.py <ledger>` prints the real passage for
   each; replace by hand so the case and the sentence boundaries stay natural.
3. Both tools belong in the per-batch checklist, so the next batch cannot repeat this.

## Why four clean batches in a row were possible

The gate checks the answer, the explanation length, parity, positions and duplicates. It does not
check that a stem is a question rather than a description of a source, and it does not check that a
ledger quote exists. Those two blind spots are exactly where the last four "no wrong key" batches
were clean: the keys were genuinely right, while the stems and the evidence were not. A run of
clean keys is not the same as a clean file.
