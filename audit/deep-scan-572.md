# Batch 572 deep scan — `data/content/science/environmental-chemistry.json`

250 questions, 8 categories, 1,000 options. Every question was solved from the
stem and options before the key was compared with a Wikipedia source. The file
uses the standard `options` / `correct` shape, so `deep_check.py` applies.

## Categories

| Category | Questions |
|---|---|
| Atmosphere and Air Pollution | 40 |
| Water Pollution | 35 |
| Greenhouse Effect and Global Warming | 35 |
| Industrial and Agricultural Pollution | 30 |
| Waste Management and Green Chemistry | 30 |
| Acid Rain and Miscellaneous | 30 |
| Soil Pollution | 25 |
| Ozone Depletion | 25 |

## Key result

No keyed answer was moved to a different option. Two answers were factually
wrong and were corrected in place; four questions had a second correct option
and were narrowed; one was over-general; one stem printed its answer and one
repeated its own answer.

## Factual corrections

| Q | Problem | Fix | Source |
|---|---|---|---|
| 66 | Option said "Surfactants (phosphates)"; phosphates are nutrients, not foam-making surfactants | Option is now "Surfactants"; explanation separates foaming from eutrophication | Water pollution |
| 225 | Stem asked for the direct SO2 + water product; that is sulfurous acid, not sulfuric acid | Stem now includes oxidation to SO3 before dissolution, so sulfuric acid is correct | Acid rain |

## Second-correct or over-general questions

| Q | Problem | Fix |
|---|---|---|
| 12 | CO and NO2 are both vehicle-exhaust pollutants | Stem now asks for the gas from incomplete combustion (CO) |
| 54 | Stem printed "lead poisoning" and the answer was Lead | Stem now asks which heavy metal damages the nervous system, especially in children |
| 129 | Stem repeated the answer phrase "natural greenhouse effect" | Stem now asks what warming from water vapour and natural gases is called |
| 139 | Ozone absorbs both UV-B and UV-C | Stem now asks for the band partly absorbed and mainly responsible for sunburn (UV-B) |
| 157 | CFC-11 and CFC-12 were both refrigerants | Stem now asks for the common refrigerant in older domestic fridges and air conditioners (CFC-12) |
| 173 | Nitrogen and phosphorus both cause eutrophication | Stem now asks for the limiting nutrient in freshwater rivers (phosphorus) |
| 202 | Steel is the most-recycled metal by tonnage; aluminium is the up-to-90% case | Stem now asks for the metal recycled almost indefinitely and at up to 90% in automotive and building uses (aluminium) |

## Source-supported rewordings

Eleven compound options were rewritten to the form a single Wikipedia page
carries, without moving the key to another option: Q40, Q58, Q65, Q71, Q74, Q76,
Q86, Q94, Q130, Q158, Q203, Q229. Each row in
`audit/verified-science-environmental-chemistry.json` carries the source URL and
an exact quote.

## Structural work

- 250/250 answer fields now equal the keyed option text (R47); 145 had a trailing
  full stop or a paraphrase.
- 248 explanations were below the length/tautology gate and were expanded with a
  category-specific mechanism sentence.
- 196 questions were rebalanced to break a run of six; spread stayed
  A63 B63 C62 D62, longest run 1.
- Q28, Q69, Q167 and Q172 got Assamese glosses for PM/TSP/DDT/2,4-D; Assamese
  digits were replaced with ASCII digits.

## Gates

```
audit_file          PASS 250/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A63 B63 C62 D62, longest run 1
no_removal          PASS 250->250, 1000->1000
verified_coverage   PASS 250/250
verify_quotes       250 OK, 0 PART, 0 MISS, 0 ERR
deep_check          250 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no environmental-chemistry entry
```

The 250 verified rows use 47 Wikipedia articles. No question is parked as
unverified.
