# Deep scan — batch 563, `data/content/reasoning/syllogism.json`

20 syllogisms. Each was solved by set inclusion and disjointness: `All A are B` means A is a subset
of B, `Some A are B` means the intersection is non-empty, and `No A is B` means the intersection is
empty. A conclusion follows only if it is true in every model of the premises.

**0 wrong keys; 15 of the 20 option orders changed, taking the file from A13/B7/C0/D0 to A5/B5/C5/D5.**

| Q | Type | Key | Finding |
|---|---|---|---|
| 0 | all_all | A | cats subset animals subset living, so I; II reverses the subset. |
| 1 | all_some | B | apples subset fruits; sweet fruits may be non-apples, so I not; all apples are fruits gives some fruits are apples (II). |
| 2 | all_no | C | students subset hardworking and hardworking disjoint from lazy, so no student is lazy (I); II reverses. |
| 3 | some_all | D | some boys are intelligent and intelligent subset clever, so some boys are clever (I); II overgeneralises. |
| 4 | all_some | A | some birds are parrots and birds subset wings, so those parrots have wings (I); II does not follow. |
| 5 | all_no | B | flowers subset beautiful and beautiful disjoint from ugly, so no flower is ugly (I); II contradicts. |
| 6 | all_no | C | pens subset stationery and stationery disjoint from costly, so no pen is costly (I); II contradicts. |
| 7 | some_all | D | some teachers are men and men subset human, so some teachers are human (I); II overgeneralises. |
| 8 | all_some | A | doctors subset graduates; some graduates are teachers may be non-doctors, so I not; II is the conversion. |
| 9 | all_all | B | trees subset plants subset living, so I; II reverses the subset. |
| 10 | some_no | C | some pens are pencils and pencils disjoint from erasers, so those pens are not erasers (I); II is too broad. |
| 11 | all_some | D | rings subset circles; some squares are circles may be non-rings, so I not; II is the conversion. |
| 12 | no_all | A | mango disjoint from apple and apples subset fruits, so some fruits are apples (II); a mango may still be a fruit, so I not. |
| 13 | all_some | B | chairs subset furniture; some furniture is wooden may be non-chairs, so I not; II is the conversion. |
| 14 | some_all | C | some birds are crows and crows subset black, so some birds are black (I); II overgeneralises. |
| 15 | all_no | D | students subset punctual and punctual disjoint from careless, so no student is careless (I); II contradicts. |
| 16 | all_some | A | dogs subset animals, so some animals are dogs (II); some animals are pets may be non-dogs, so I not. |
| 17 | no_all | B | cat disjoint from dog and dogs subset animals, so some animals are dogs (II); a cat may be an animal, so I not. |
| 18 | some_no | C | some fruits are mangoes and mango disjoint from vegetable, so those fruits are not vegetables (I); II overgeneralises. |
| 19 | all_all | D | rivers subset water bodies subset natural, so I; II reverses the subset. |

## Rebalance

The correct response was already right in every question; only its letter changed. Fifteen option orders
were permuted into an ABCD cycle (five were already at their target letter), the keyed response moved
with its text, and the explanation letter was updated in EN and AS. A field-by-field check against HEAD confirms the correct response is the same
`Only I follows` / `Only II follows` text in every question and the option set is unchanged.

| Q | Was | Now | Correct response |
|---|---|---|---|
| 2 | A | C | Only I follows |
| 3 | A | D | Only I follows |
| 5 | A | B | Only I follows |
| 6 | A | C | Only I follows |
| 7 | A | D | Only I follows |
| 8 | B | A | Only II follows |
| 9 | A | B | Only I follows |
| 10 | A | C | Only I follows |
| 11 | B | D | Only II follows |
| 12 | B | A | Only II follows |
| 14 | A | C | Only I follows |
| 15 | A | D | Only I follows |
| 16 | B | A | Only II follows |
| 18 | A | C | Only I follows |
| 19 | A | D | Only I follows |

## Gate

`audit_file.py --check` **PASS 20/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py` 20->20, 80->80;
`verified_coverage.py` PASS; `verify_quotes.py` 20/20 OK.
