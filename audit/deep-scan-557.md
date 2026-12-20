# Deep scan — batch 557, `data/content/reasoning/seating-arrangement.json`

49 seating questions. Each arrangement was brute-forced over all permutations under the bank convention
(right = clockwise, from Q19; opposite = n/2 seats away, or 2 in a five-seat circle). **13 wrong keys;
14 stems/options corrected; 27 explanations rewritten.**

| Q | Type | Key | Verdict |
|---|---|---|---|
| 0 | linear | B | stem: condition -> C at extreme left |
| 1 | linear | C | key B->C; added R right of Q |
| 2 | linear | B | facing South -> North |
| 3 | linear | C | Gita middle -> immediate right of Sita |
| 4 | linear | B | key C->B (3 between) |
| 5 | linear | C | key A->C (1 left of Amit) |
| 6 | linear | A | ok |
| 7 | linear | C | D second from right -> extreme right |
| 8 | linear | C | key A->C; added Y third from left |
| 9 | linear | A | E midpoint -> second right of C |
| 10 | linear | C | ok |
| 11 | linear | A | key B->A (2 between) |
| 12 | linear | C | ok |
| 13 | linear | C | order -> D,B,A,E,C |
| 14 | linear | A | ok |
| 15 | linear | A | ok |
| 16 | circular | A | key D->A (C left of B) |
| 17 | circular | D | ok |
| 18 | circular | B | second left -> immediate left |
| 19 | circular | A | ok |
| 20 | circular | D | key B->D (opposite Z unnamed) |
| 21 | circular | D | key C->D (gender not fixed) |
| 22 | circular | C | ok |
| 23 | circular | B | ok |
| 24 | circular | A | ok |
| 25 | circular | B | key C->B (right of C is B) |
| 26 | circular | C | Seven -> Some (3+3+2=8) |
| 27 | circular | A | question -> immediate right of P |
| 28 | circular | A | D left of B; option A -> A and B |
| 29 | square | B | ok |
| 30 | square | D | key A->D (same/adjacent both) |
| 31 | square | A | ok |
| 32 | square | B | ok |
| 33 | square | C | ok |
| 34 | square | A | key C->A (opposite B is C) |
| 35 | square | B | ok |
| 36 | square | C | D right -> left of C |
| 37 | square | A | ok |
| 38 | square | D | key A->D (all three true) |
| 39 | square | B | ok |
| 40 | square | A | D right -> left of B |
| 41 | square | D | ok |
| 42 | square | B | key A->B (left of SE is B) |
| 43 | circular | D | ok |
| 44 | circular | C | third -> fourth left (4 between) |
| 45 | linear | A | ok |
| 46 | linear | D | ok |
| 47 | circular | D | key B->D (C or F) |
| 48 | square | A | ok |

## Wrong keys (13)

- **Q4** C->B: A seat 1, F third right = seat 4; seats 5,6,7 between F and seat 8, so 3 not 4.
- **Q5** A->C: Bhaskar seat 5, Amit seat 2, only seat 1 on his left.
- **Q11** B->A: C seat 4, B seat 7, seats 5 and 6 between = 2.
- **Q16** D->A: C is right of A and A opposite B, so C is B's left neighbour; no mirror ambiguity.
- **Q20** B->D: Z and W are adjacent, not opposite; Z's opposite is the unnamed sixth person.
- **Q21** C->D: opposite spouses do not force alternating genders; two men can flank Mr. A.
- **Q25** C->B: A opposite C, B left of A, so C's right neighbour is B.
- **Q30** A->D: with two per side a corner's right can cross to the next side; same side is not forced.
- **Q34** C->A: B is adjacent to A, so the corner opposite B is C, not D.
- **Q38** A->D: D is opposite C, right of A and left of B, so all three statements hold.
- **Q42** A->B: A is opposite the SE corner, so B is its left neighbour.
- **Q47** B->D: C and F can swap the two seats opposite B and E.

## Premise and wording fixes (14)

- **Q0** "three left of C" made the C-A-B block impossible; C is now at the extreme left.
- **Q2** facing South reversed D's left; the row now faces North.
- **Q3** Sita and Gita both took seat 3; Gita is now immediately right of Sita.
- **Q7** D second from the right left no adjacent pair B,A; D is now at the extreme right.
- **Q8** Y had no fixed seat; Y is now third from the left, making the middle pair Y,X.
- **Q9** C at 3 and right end 6 have midpoint 4.5; E is now second right of C.
- **Q13** the order omitted B; it is now D,B,A,E,C, consistent with A's right when facing South.
- **Q18** "second to the left" leaves one person between; the stem now says immediate left.
- **Q26** "seven people" contradicted 3+3+2=8; the premise no longer fixes the count.
- **Q27** R and T are always adjacent, so no one sits between them; the question now asks P's right.
- **Q28** A's left and B's right were the same seat; D is now left of B, and option A is "A and B".
- **Q36** A's left and C's right were the same seat; D is now left of C.
- **Q40** A's left and B's right were the same seat; D is now left of B.
- **Q44** third left gives five between; fourth left gives the keyed four.

## Blind re-audit

The permutation solver hides the key: it enumerates every arrangement satisfying the clues and reports
the answer distribution. All **49/49** keyed options are the unique answer (or the correct
"cannot be determined" when the solver finds more than one).

## Gate

`audit_file.py --check` **PASS 49/0**, no advisories; `crosscheck.py` A0 C0 E0 F0; `no_removal.py`
49->49, 196->196; `verified_coverage.py` PASS; `verify_quotes.py` 76/76 OK (49 confirmed + 27 corrected).
`deep_check.py` raises `KeyError: 'correct'`; the solver above replaces it.
