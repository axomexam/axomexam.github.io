# Deep scan — batch 559, `data/content/reasoning/statement-arguments.json`

48 questions, all of type `arguments`, with the four standard response codes. Each statement was
checked against the standard strong/weak test: an argument is strong only when it is directly relevant,
substantial, and tied to the public merits of the proposal. Trivial sentiment, aesthetic appeal,
private commercial interest, personal convenience and appeals to tradition are weak.

**0 wrong keys, 0 structural fixes, 0 explanation rewrites.**

| Q | Key | Finding |
|---|---|---|
| 0 | A | I strong (student health), II weak (shopkeepers' commercial loss). |
| 1 | A | I strong (road accidents), II weak (personal convenience). |
| 2 | A | I strong (helmet saves life), II weak (minor discomfort). |
| 3 | A | I strong (sleep harm), II weak (enjoyment vs others' rights). |
| 4 | B | II strong (food insecurity), I weak (official paperwork). |
| 5 | B | II strong (cruelty and wildlife law), I weak (cheap entertainment). |
| 6 | B | II strong (childhood, rest, education), I weak (keeping busy). |
| 7 | B | II strong (exchequer burden, target the poor), I weak (political satisfaction). |
| 8 | C | I strong (congestion harm), II strong (cost and displacement). |
| 9 | C | I strong (price and health), II strong (lower yield and labour). |
| 10 | C | I strong (youth employment), II strong (experience and pension). |
| 11 | C | I strong (local income), II strong (wildlife disturbance). |
| 12 | D | I weak (rich people's bills), II weak (meter readers' laziness). |
| 13 | D | I weak (cosmetic), II weak (shade is not a drawback). |
| 14 | D | I weak (parents' cost), II weak (appeal to tradition). |
| 15 | D | I weak (fans' sentiment), II weak (closure is the purpose of a holiday). |
| 16 | A | I strong (flood flow), II weak (builders' profit). |
| 17 | A | I strong (obesity and health), II weak (children's enjoyment). |
| 18 | A | I strong (youth drinking), II weak (liquor companies' sales). |
| 19 | A | I strong (equal right), II weak (physical strength is irrelevant). |
| 20 | B | II strong (yield and growers' income), I weak (aesthetic). |
| 21 | B | II strong (skills and service disruption), I weak (modern look). |
| 22 | B | II strong (workers' livelihood), I weak (used at festivals is not a reason). |
| 23 | B | II strong (flood risk and displacement), I weak (beauty). |
| 24 | C | I strong (access to doctors), II strong (cost and teachers). |
| 25 | C | I strong (transparency), II strong (rural exclusion). |
| 26 | C | I strong (congestion and pollution), II strong (goods cost). |
| 27 | C | I strong (health and concentration), II strong (playgrounds and teachers). |
| 28 | D | I weak (aesthetic), II weak (recognition is trivial). |
| 29 | D | I weak (sentiment), II weak (signing bills). |
| 30 | D | I weak (beauty), II weak (birds bathing). |
| 31 | D | I weak (popularity), II weak (some astrologers err). |
| 32 | D | I weak (tasting food), II weak (carrying files). |
| 33 | D | I weak (no link to passing), II weak (few auspicious days). |
| 34 | D | I weak (enjoyment), II weak (false claim). |
| 35 | D | I weak (cheerful atmosphere), II weak (cannot sing well). |
| 36 | A | I strong (overcharging poor customers), II weak (shopkeepers' earnings). |
| 37 | A | I strong (democratic participation), II weak (queue fatigue). |
| 38 | A | I strong (nutrition and attendance), II weak (cooks waking early). |
| 39 | A | I strong (anger and conservation), II weak (speculative neglect). |
| 40 | B | II strong (public cost, classrooms), I weak (sharing phones). |
| 41 | B | II strong (cost and hardship), I weak (ministers' bungalows). |
| 42 | B | II strong (poor owners' loss), I weak (bad smell). |
| 43 | B | II strong (rural disadvantage), I weak (sweet sound). |
| 44 | C | I strong (storage and better prices), II strong (power and maintenance). |
| 45 | C | I strong (self-reliance), II strong (repayment risk). |
| 46 | C | I strong (industry and foreign exchange), II strong (machine competition). |
| 47 | C | I strong (poaching and guards), II strong (competing welfare). |

## Borderline checks

- **Q0** II (shopkeepers' livelihood) is a private commercial interest against a public-health ban, so weak.
- **Q22** I ("crackers are used only during festivals") is not a reason for or against a ban, so weak.
- **Q31/Q33/Q34** rest on astrology, auspicious dates and a false claim about birthdays; both arguments are weak.
- **Q8-Q11, Q24-Q27, Q44-Q47** have two genuine considerations (benefit and cost/risk), so both are strong.
- **Q45** II (repayment risk) is a real financial consideration, not a trivial objection, so both are strong.

## Gate

`audit_file.py --check` **PASS 48/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 48->48, 192->192;
`verified_coverage.py` PASS; `verify_quotes.py` 48/48 OK; `deep_check.py` is not applicable here (it expects `correct`; this file uses `a`), so the 48 pairs were judged manually. Q28-Q35 are all D by content; the fixed response codes cannot be reordered.
