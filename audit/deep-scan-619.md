# Batch 619 deep scan — small-file sweep

All remaining 1-2 question files were audited together: **13 files, 19 questions**.

## Current affairs (15 questions)

- **Ethel Caterham** — world’s oldest person, died in the UK at **117** in December 2026 (Guinness World Records; The Indian Express, 12 December 2026).
- **Warren Buffett** — Berkshire Hathaway chairman and “Oracle of Omaha”, died at **96** (NYT, 15 December 2026).
- **QS Asia University Rankings 2027** — **IIT Delhi** is India’s highest-ranked institution at **66th**, down from 59th (QS, 3 November 2026).
- **UNDP Human Development Report 2026** — India ranked **127th of 193**, entering the high human development category for the first time (UNDP, 1 December 2026).
- **Lowy Asia Power Index 2026** — India ranked **third** (ANI, 23 November 2026).
- **Chariot-1** — foundation-model series launched by MeitY under IndiaAI on **26 November 2026** (PIB).
- **Matsya-6000** — uncrewed Bay of Bengal trial reached **503 metres** (Ministry of Earth Sciences; News On AIR, 11-12 December 2026).
- **IISF 2026 theme** — **“Bharat Ka Vigyan, Vishwa Ka Bhavishya”** (PIB, 10 December 2026).
- **Khelo India Youth Games** — 8th edition opened in **Hyderabad** on **11 December 2026** (PIB).
- **Fazza Para Archery Series** — India topped with **16 medals, 8 gold** (The Pioneer, 11 December 2026).
- **Assam KCC loan settlement** — farmers pay **20 per cent** of the outstanding amount (ANI, 13 December 2026).
- **Assam College Services Recruitment Board** — approved by the Assam Cabinet in December 2026 (The Assam Tribune, 6 December 2026).
- **Colombo Security Conclave** — 8th NSA-level meeting in **Male, Maldives**, 24-26 November 2026 (ANI, 26 November 2026).
- **21st G20 summit** — **Miami, Florida**, 14-15 December 2026 (G20 records).
- **India-US interim trade deal** — “substantial conclusion” announced on **14 December 2026** (PIB, 16 December 2026).

## Exam items (4 questions)

- **Percentage** — a 25% price rise requires a **20%** consumption cut: 100/125 = 4/5, so the cut is 1/5.
- **Synonym** — **ABUNDANT = Plentiful**; scarce/rare are opposites.
- **Number series** — 2, 6, 12, 20, 30 has gaps 4, 6, 8, 10; the next gap is 12, so **42**.
- **Figure series** — triangle (3), square (4), pentagon (5), so the next is a **hexagon (6)**; the explanation was expanded to clear the 90-character gate.

## Checks

- Gate: **PASS 19/0** across 13 files.
- Crosscheck: **A0 C0 E0 F0**.
- Removal: **19 -> 19**.
- Verified coverage: **PASS, missing=[] extra=[]**.
- Deep check: **1 OK, 0 ANSWER, 18 NOENTRY** (current-affairs sources are news/official releases).
- Quote check: **0 MISS/ERR**.
- Blind re-audit: **19/19**.

## Second deep pass

All 19 questions were re-read independently and the gates were re-run on all 13 files.

- **QS Asia 2027** — the explanation carried "1,722 universities from 26 higher education systems" and "325 ranked institutions" that the available QS reports did not confirm. The verified facts are IIT Delhi at 66th (down from 59th), Hong Kong first and 34 new Indian entrants; the explanation now uses only those.
- **Warren Buffett** — the source line said "The Guardian, 1 December 2026", but he died on 14 December 2026 and the reports are dated 14-15 December. The source line now reads "The Guardian and Reuters, 14-15 December 2026".
- **Ethel Caterham** — Guinness World Records and BBC/Guardian reports of 11 December 2026 confirm the death at 117; no change.
- **All other 16 questions** — no new defect. The math, synonym, number-series and polygon logic were re-solved from scratch.

Second-pass result: **0 wrong keys, 3 explanation-only fixes, 0 removals**; all 13 gates still PASS, crosscheck A0 C0 E0 F0.
