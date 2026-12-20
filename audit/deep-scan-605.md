# Batch 605 deep scan — environment-ecology/question-001.json

150 questions, all list-schema. Every question was read; the current-affairs and
superlative rows were checked against a dated source.

## Wrong keys (4)

| Q | Old key | New key | Evidence |
|---|---|---|---|
| 25 | 85 Ramsar Sites (fourth in world, second in Asia) | **103** (highest in Asia, third in world) | Wikipedia, *List of Ramsar sites in India*: "There are 103 Ramsar sites" as of 16 October 2026, after Sukhna Wetland and Sauj Jheel; India is behind the UK and Mexico. |
| 26 | Tamil Nadu — 16 Ramsar Sites | **Tamil Nadu — 20 Ramsar Sites** | Same page: "Tamil Nadu has the highest number of Ramsar sites in India. It has 20 protected wetlands." |
| 66 | India seventh in CCPI | **28th in CCPI 2027** | Down To Earth / The New Indian Express, 12-13 Nov 2026: "India slips five places to 28th in global climate action ranking, finds CCPI 2027 report." |
| 103 | Named after Mother India | **Named after Jalakanyaka, a mermaid in Hindu mythology** | BBC, 17 Aug 2021: "Indian scientists discover 'mermaid' plant species"; the epithet *jalakanyakae* is the mermaid, not Mother India. |

## Overclaim / structural fix (1)

- **Q32:** the stem called Renuka Wetland "India's smallest Ramsar Site". The source says
  India has **two** smallest sites tied at 20 hectares each — Renuka (Himachal Pradesh) and
  Vembannur (Tamil Nadu). The stem now asks for "one of India's two smallest", and the
  answer names the tie. This is a real overclaim, not a wording preference.

## Explanation pass

- 29 hard gate failures (too short, tautology, or year conflict) were repaired.
- 58 further explanations were flagged `en_off_topic`; each now names the keyed answer.
- 89 explanations were touched in total. The other 61 questions were already clean.

## Checks

- Gate: **PASS 150/0** (150 clean, 0 failing, 0 advisory).
- Crosscheck: **A0 C0 E0 F0**.
- No removal: **150 -> 150 PASS**.
- Verified coverage: **PASS, missing=[] extra=[]**.
- Deep check: **101 OK, 0 ANSWER, 49 NOENTRY** (news or page-less current facts).
- Quote check: **3 OK, 0 MISS, 0 ERR**.
- Blind sample: 20 questions drawn with `random.seed(605)`, all 20 matched.

## Kept after review

- Q16's 3,682 is the 2022 All India Tiger Estimation figure and is still the latest
  published estimate used in 2026 coverage.
- Q48 Justice Prakash Shrivastava is still NGT chairperson in September-December 2026.
- Q80's 33% national and 66% hill target is the National Forest Policy 1988 wording.
