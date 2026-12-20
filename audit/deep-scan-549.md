# Deep scan — batch 549, `data/content/reasoning/logical-venn-diagrams.json`

21 questions: 11 set-calculation, 9 relationship, 1 figure-Venn. Every question was
re-derived from the set formulas, not from the stored key. Region formulas used:

- `only A = A - A∩B`
- `A∪B = A + B - A∩B`
- `neither = total - A∪B`
- `at least one = A∪B`
- `only one = only A + only B`

## Question-by-question

| Q | Type | Given | Derived | Key | Verdict |
|---|---|---|---|---|---|
| 0 | set | 50; C30 F25 both10 | 30+25-10 = **45** at least one | B→D | correct |
| 1 | set | 60; T35 C28 both12 | union 51; neither 60-51 = **9** | B→D | correct |
| 2 | set | 100; A70 E60 both40 | 70+60-40 = **90** | C | correct |
| 3 | set | 30; H15 F20 both7 | only H 15-7 = **8** | B→D | correct |
| 4 | set | 200; M120 S110 both80 | 120+110-80 = **150** | C | correct |
| 5 | set | 500; R300 T250 both100 | union 450; neither = **50** | B→D | correct |
| 6 | set | 80; B45 C50 neither15 | union 65; both 45+50-65 = **30** | B→D | correct |
| 7 | set | 40; M25 A20, all at least one | both 25+20-40 = **5** | C | correct |
| 8 | relation | Fruits, Apples, Bananas | two disjoint subsets inside Fruits | A | correct |
| 9 | relation | Students, Boys, Girls | two disjoint subsets inside Students | B | correct |
| 10 | relation | Animals, Dogs, Cats | two disjoint subsets inside Animals | C | correct |
| 11 | relation | Country, State, City | City ⊂ State ⊂ Country | B | correct |
| 12 | relation | Birds, Crows, Animals | Crows ⊂ Birds ⊂ Animals | B | **fixed option text** |
| 13 | relation | Doctors, Teachers, Men | pairwise overlap | C | correct |
| 14 | set | 90; AS50 H40 both20 | only AS 50-20 = **30** | A | correct |
| 15 | set | 70; S30 Sp25 both20 | (30-20)+(25-20) = **15** | A | correct |
| 16 | relation | Vehicles, Cars, Buses | two disjoint subsets inside Vehicles | A | correct |
| 17 | relation | Teachers, Mothers, Women | Mothers ⊂ Women; Teachers ∩ Women ≠ ∅ | B | correct |
| 18 | set | 120; H75 E65 failed15 | union 105; both 75+65-105 = **35** | B | correct |
| 19 | relation | Rivers, Brahmaputra, Ganga | two disjoint subsets inside Rivers | A | correct |
| 20 | figure | Teachers, Doctors, Males | T∩D=∅, T∩M≠∅, D∩M≠∅ | C→A | **fixed figure** |

## Corrections

**Q12.** Option B read *"Crows inside Birds; Birds and Animals separate"*. The Bird
article says "Birds are vertebrate animals constituting the class Aves", so Birds is a
subset of Animals. The true relation is Crows ⊂ Birds ⊂ Animals. Option B was changed
to *"Crows inside Birds; Birds inside Animals"* and the explanation now states the
nesting. The key index stayed B. Source:
https://en.wikipedia.org/wiki/Bird — quote: "Birds are vertebrate animals constituting
the class Aves".

**Q20.** The keyed option C figure placed the T circle at (46,38,r20) and the D circle
at (80,38,r20). Centre distance 34 < 40 = rT+rD, so T and D overlapped, contradicting
the explanation that the two professions are separate. The C figure was redrawn with
T at (40,36,r18) and D at (86,36,r18): distance 46 > 36, so T and D are disjoint,
while each still intersects M at (63,56,r26). The keyed diagram then moved from C to A
for position balance. Option relations after the fix: A (T-D no, T-M yes, D-M yes),
B (yes,no,no), C (no,no,no), D (yes,yes,yes) — A is the unique correct diagram.

## Blind re-audit

`random.seed(549)`; each question's options were shuffled and the key hidden. All
**20/20** set and relationship answers matched the independently derived option, and
Q20 matched by circle geometry (**21/21** overall).

## Gate

`audit_file.py --check` **PASS 21/0**; `crosscheck.py` A0 C0 E0 F0; `no_removal.py`
21→21, 84→84; `verified_coverage.py` PASS; `verify_quotes.py` 21/21 OK.
`deep_check.py` raises `KeyError: 'correct'` because this bank keys answers as `a`, not
`correct`; the schema-specific scan above is its replacement.
