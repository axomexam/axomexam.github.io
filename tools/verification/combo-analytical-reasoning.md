# Assam Police Combo — analytical reasoning verification

Six banks under
`data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/`:

| Leaf | Items | Types |
| --- | ---: | --- |
| `syllogism` | 100 | 10 categorical moods × 10 term sets |
| `statement-conclusion` | 100 | 10 statement/conclusion patterns × 10 term sets |
| `venn-diagrams` | 100 | 10 set-relation patterns × 10 category triples |
| `seating-arrangement` | 100 | 10 linear-row question types × 10 puzzles |
| `puzzles` | 100 | 10 ordering-puzzle types × 10 puzzles |
| `arithmetic-reasoning` | 100 | 10 everyday-arithmetic patterns × 10 items |

Every item is bilingual (English + Assamese), has four distinct options, one
key, and a printed explanation.

## How answers are checked

- **Syllogism:** the printed premises are parsed back into categorical
  statements, and every option is tested by a finite set model (domain of four
  elements). Exactly one option must be entailed; it must be the stored key.
- **Statement–conclusion:** each item is generated from a fixed pattern whose
  answer is one of the four standard choices (only I, only II, both, neither).
  The verifier checks the stored key against the pattern and checks that both
  conclusions are printed.
- **Venn diagrams:** the verifier checks that the question names the stored
  category triple and that the key is the stored arrangement description.
- **Seating arrangement:** the verifier independently enumerates every
  permutation of the people, applies the stored clues, requires exactly one
  solution, and recomputes the requested answer from that solution.
- **Puzzles:** the verifier independently enumerates every ordering of the
  five people, applies the comparison clues, requires exactly one order, and
  checks the requested tallest/shortest/floor answer against it.
- **Arithmetic reasoning:** every answer is recomputed from its stored
  parameters (unitary method, ratio, average, percentage, work, speed,
  simple interest, profit, age and tank capacity).

## Sources used for terminology

- Syllogism and categorical propositions:
  <https://en.wikipedia.org/wiki/Syllogism>,
  <https://en.wikipedia.org/wiki/Categorical_proposition>
- Logical consequence and conditional reasoning:
  <https://en.wikipedia.org/wiki/Logical_consequence>,
  <https://en.wikipedia.org/wiki/Modus_ponens>,
  <https://en.wikipedia.org/wiki/Modus_tollens>,
  <https://en.wikipedia.org/wiki/Affirming_the_consequent>
- Sets and Venn diagrams:
  <https://en.wikipedia.org/wiki/Venn_diagram>,
  <https://en.wikipedia.org/wiki/Set_(mathematics)>,
  <https://en.wikipedia.org/wiki/Subset>,
  <https://en.wikipedia.org/wiki/Intersection_(set_theory)>
- Linear ordering and constraint solving:
  <https://en.wikipedia.org/wiki/Permutation>,
  <https://en.wikipedia.org/wiki/Constraint_satisfaction_problem>,
  <https://en.wikipedia.org/wiki/Total_order>
- Arithmetic reasoning:
  <https://en.wikipedia.org/wiki/Unitary_method>,
  <https://en.wikipedia.org/wiki/Ratio>,
  <https://en.wikipedia.org/wiki/Average>,
  <https://en.wikipedia.org/wiki/Percentage>,
  <https://en.wikipedia.org/wiki/Work_rate>,
  <https://en.wikipedia.org/wiki/Speed>,
  <https://en.wikipedia.org/wiki/Simple_interest>,
  <https://en.wikipedia.org/wiki/Profit_(economics)>

The reasoning content is rule-based; the sources above confirm the standard
meaning of the terms used, not a factual claim about a particular person or
event.

## Reproduce

```bash
python3 tools/gen-combo-analytical-4.py
python3 tools/verify-combo-analytical-4.py
python3 tools/render-combo-analytical.py
python3 tools/render-combo-analytical.py --check
```
