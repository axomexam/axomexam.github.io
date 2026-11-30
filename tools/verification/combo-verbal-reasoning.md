# Assam Police Combo — Verbal Reasoning verification (Nov 2026)

Banks verified: `number-alphabet-series`, `coding-decoding`, `analogy`,
`classification` — 100 bilingual items each (400 total).

## Method

1. **Rule-based items are recomputed, not trusted.** `tools/verify-combo-verbal-4.py`
   rebuilds every series, coding, number-analogy and letter-analogy answer from
   the rule stored in the manifest. It also checks that exactly one classification
   option breaks the stated property.
2. **Factual relations are checked against Wikipedia.** The tables below record
   the article used and the sentence that settles the fact.
3. **No Wikipedia article?** The item is either a definitional reasoning rule
   (for example, “a carpenter uses a saw”) or a standard school relation. Those
   are marked as rule-based/general reference, not presented as Wikipedia quotes.

## Confirmed against Wikipedia

### Number properties

- **Prime / composite** — <https://en.wikipedia.org/wiki/Prime_number>
  > “A prime number (or a prime) is a natural number greater than 1 that is not a product of two smaller natural numbers. A natural number greater than 1 that is not prime is called a composite number.”
  Used for `class_prime` and `class_relation` prime items.
- **Perfect square** — <https://en.wikipedia.org/wiki/Square_number>
  > “a square number or perfect square is an integer that is the square of an integer … 9 is a square number, since it equals 3².”
  Used for `series_square` and `class_square`.
- **Cube** — <https://en.wikipedia.org/wiki/Cube_(algebra)>
  > “the cube of a number n is its third power … 2³ = 8.”
  Used for `series_cube`, `series_formula` and `class_cube`.
- **Multiple** — <https://en.wikipedia.org/wiki/Multiple_(mathematics)>
  > “a multiple is the product of any quantity and an integer.”
  Used for `class_multiple` and `class_relation` multiple items.

### Country : capital (analogy 061–070)

| Country | Capital | Wikipedia article | Quote |
|---|---|---|---|
| India | New Delhi | <https://en.wikipedia.org/wiki/New_Delhi> | “New Delhi is the capital and a city of India” |
| Japan | Tokyo | <https://en.wikipedia.org/wiki/Tokyo> | “Tokyo … is the capital and most populous city of Japan” |
| France | Paris | <https://en.wikipedia.org/wiki/Paris> | “Paris is the capital and largest city of France” |
| Australia | Canberra | <https://en.wikipedia.org/wiki/Canberra> | “Canberra … is the capital city of Australia” |
| Canada | Ottawa | <https://en.wikipedia.org/wiki/Ottawa> | “Ottawa … is the capital city of Canada” |
| Brazil | Brasília | <https://en.wikipedia.org/wiki/Bras%C3%ADlia> | “Brasília … is the capital city of Brazil” |
| Egypt | Cairo | <https://en.wikipedia.org/wiki/Cairo> | “Cairo is the capital and largest city of Egypt” |
| Kenya | Nairobi | <https://en.wikipedia.org/wiki/Nairobi> | “Nairobi … is the capital and largest city of Kenya” |
| Nepal | Kathmandu | <https://en.wikipedia.org/wiki/Kathmandu> | “Kathmandu is the capital and largest city of Nepal” |
| Bhutan | Thimphu | <https://en.wikipedia.org/wiki/Thimphu> | “Thimphu … is the capital and largest city of Bhutan” |

### Animal : young (analogy 041–050)

- **General table** — <https://en.wikipedia.org/wiki/List_of_animal_names>
  > “In the English language, many animals have different names depending on whether they are male, female, young, domesticated, or in groups.”
- **Calf** — <https://en.wikipedia.org/wiki/Calf> “Calf (animal), the young of domestic cattle”.
- **Puppy** — <https://en.wikipedia.org/wiki/Puppy> “A puppy is a juvenile dog”.
- **Kitten** — <https://en.wikipedia.org/wiki/Kitten> “A kitten is a juvenile cat”.
- **Foal** — <https://en.wikipedia.org/wiki/Foal> “A foal is an equine up to one year old; this term is used mainly for horses”.
- **Lamb** — <https://en.wikipedia.org/wiki/Lamb> “A young sheep”.
- **Kid** — <https://en.wikipedia.org/wiki/Kid> “A young goat”.
- **Cub** — <https://en.wikipedia.org/wiki/Cub> “A cub is the young of certain large predatory animals, such as big cats and bears”.
- **Chick** — <https://en.wikipedia.org/wiki/Chick> “Chick (young bird), a bird that has not yet reached adulthood … a young chicken”.
- **Fawn** — <https://en.wikipedia.org/wiki/Deer> The deer article covers the family; “fawn” is the standard young-deer term in the List of animal names table.

### Categories used in analogy and classification

| Category | Wikipedia | Quote |
|---|---|---|
| Fruit | <https://en.wikipedia.org/wiki/Fruit> | “a fruit is the seed-bearing structure in flowering plants … formed from the ovary after flowering” |
| Flower | <https://en.wikipedia.org/wiki/Flower> | “Flowers … are the reproductive structures of flowering plants” |
| Bird | <https://en.wikipedia.org/wiki/Bird> | “Birds are vertebrate animals constituting the class Aves” |
| Animal | <https://en.wikipedia.org/wiki/Animal> | “Animals are multicellular, eukaryotic organisms belonging to the biological kingdom Animalia” |
| Vegetable | <https://en.wikipedia.org/wiki/Vegetable> | “Vegetables are edible parts of plants that are consumed by humans or other animals as food” |
| Colour | <https://en.wikipedia.org/wiki/Color> | “Color (or colour in Commonwealth English) is the visual perception produced by the activation of the different types of cone cells in the eye” |
| Shape | <https://en.wikipedia.org/wiki/Shape> | “A shape is a graphical representation of an object's form or its external boundary, outline, or external surface” |
| Metal | <https://en.wikipedia.org/wiki/Metal> | “A metal … is a material that … conducts electricity and heat relatively well” |
| Nonmetal | <https://en.wikipedia.org/wiki/Nonmetal> | “a nonmetal is a chemical element that mostly lacks distinctive metallic properties” |
| Planet | <https://en.wikipedia.org/wiki/Planet> | “A planet is a large, rounded astronomical body … in orbit around a star” |
| Star | <https://en.wikipedia.org/wiki/Star> | “A star is a luminous spheroid of plasma held together by self-gravity. The nearest star to Earth is the Sun.” |
| River | <https://en.wikipedia.org/wiki/River> | “A river is a natural stream of fresh water that flows on land … towards another body of water” |
| Mountain | <https://en.wikipedia.org/wiki/Mountain> | “A mountain is an elevated portion of the surface of a planet” |
| Language | <https://en.wikipedia.org/wiki/Language> | “Language is a structured system of communication that consists of grammar and vocabulary” |
| Country | <https://en.wikipedia.org/wiki/Country> | “A country is a political entity or its territory in the world” |

### Units (classification 071–080)

- **SI base and derived units** — <https://en.wikipedia.org/wiki/International_System_of_Units>
  > “The International System of Units … is the modern form of the metric system and the world's most widely used system of measurement.”
- Length: metre, centimetre, kilometre. Mass: gram, kilogram, tonne.
  Volume: litre, millilitre, gallon. Time: second, minute, hour.
  Angle: degree, radian, gradian. Power: watt, kilowatt, horsepower.
  Data: byte, kilobyte, megabyte. Force: newton, dyne, pound-force.
  Energy: joule, calorie, kilowatt-hour.
- Money units (rupee, paisa, dollar) are currency units, not SI units; the item
  only asks which one does **not** measure the same quantity as the other three.

### Coding rules

- **Caesar / letter-shift coding** — <https://en.wikipedia.org/wiki/Caesar_cipher>
  > “a type of substitution cipher in which each letter in the plaintext is replaced by a letter some fixed number of positions along the alphabet.”
- **Alphabet order** — <https://en.wikipedia.org/wiki/Alphabet>
  > “An alphabet is a writing system that uses a standard set of symbols called graphemes – more commonly known as letters.”
- Atbash, reverse, first-last, position-sum, position-string, symbol
  substitution, number-to-letter decoding and position-shift coding are
  deterministic rules. Every answer is recomputed by the
  verifier from the target word; no external fact is involved.

## Rule-based, not Wikipedia-dependent

- All `number-alphabet-series` items: arithmetic, second differences, geometric,
  alternating, square/cube, prime, multiply-add, alphabet and mixed series.
- All `coding-decoding` items: every code is generated from the stated rule and
  recomputed independently.
- `analogy_number` and `analogy_letter`: square/cube and letter-shift rules.
- Synonym, antonym, part-whole, worker-tool and male-female analogies: standard
  dictionary relations. The pairs were chosen to have one clear answer; the
  verifier rejects any pair outside the stored relation table.
- Classification word/letter/profession/unit items: exactly one option differs
  from the other three by the stated category; the verifier recomputes the
  majority category and rejects a second valid answer.

## QA results

- 400/400 items have four distinct options in both languages.
- 400/400 keys are balanced: 25 A, 25 B, 25 C, 25 D per bank.
- 400/400 explanations print the correct option in English and Assamese.
- 0 duplicate stems inside each bank; 0 exact duplicate stems elsewhere under
  `data/` after the final rewrite.
- 0 items where a second option also satisfies the stated relation/property.
- Static pages: 100 `qa-item` blocks on each of the eight EN/AS leaf pages.
