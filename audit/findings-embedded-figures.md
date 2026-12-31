# Embedded figures — figure-level audit (batch 1388, 2026-12-30)

File: `data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/embedded-figures/question-001.json`
Rows: 103 (101 with an SVG drawing, 2 text-only). Options: 412.

## Why this file needed a different method

Every other file in the run answers a question that can be checked against a fact. Here the
answer is a property of the drawing, so the drawing itself is the evidence. The bank also reuses
only 21 distinct drawings across 101 rows, which is why the old explanations were 22 sentences.

Method (`audit/fig_shapes.py`): parse the `<line>` and `<polygon>` elements, merge vertices at 1.2
units, split every segment at its crossings, enumerate every simple cycle of three to six edges,
and classify each cycle by side lengths and interior angles into triangle, square, rectangle,
rhombus, trapezium, parallelogram, pentagon or hexagon. A square is also a rectangle, a rhombus
and a parallelogram, so an option set that offers two of those on one drawing has two answers.

## What the first pass found

| result | rows |
|---|---|
| key shape closed and it was the only option shape that closed | 55 |
| key shape closed but a second option shape closed too | 23 |
| key shape closed nowhere in the drawing | 23 |

Twelve of the last group were `rectangle` keys on drawings that hold only a square. Five were
simply wrong: 25 (trapezium keyed on a hexagon drawing), 26 (pentagon keyed on square and
triangle), 43 and 44 (square keyed on pentagon and rectangle), 48 (rhombus keyed on pentagon and
triangle).

## What was repaired

1. **404 of 412 options had an empty Assamese label.** Filled with the standard names: ত্ৰিভুজ,
   বৰ্গ, আয়ত, ৰম্বাছ, ট্ৰেপিজিয়াম, পঞ্চভুজ, ষড়ভুজ, সামান্তৰিক.
2. **26 option drawings contradicted their label** — a "square" drawn as a 78 by 62 rectangle
   (rows 43, 44, 48), a "trapezium" drawn as a rectangle (rows 25, 26), and 21 "rhombus" options
   drawn as a square, which is not a rhombus that fails the right-angle test. Every one was redrawn
   from the file's own standard polygon for that shape, so option drawing and label now agree on
   all 410 shape options.
3. **71 options relabelled** (`audit/fix-embedded.py`): where a second offered shape closed in the
   drawing, that option was changed to a shape the drawing does not hold and redrawn.
4. **4 keys re-pointed** (rows 25, 26, 44, 48) to a shape the drawing does hold, taking the most
   specific shape on offer.
5. **19 drawings pruned or rebuilt** (`audit/weave-embedded.py`). Pruning removes the strokes that
   carry the unwanted shapes. Where pruning could not work — a drawing dense enough that every
   stroke mattered — the drawing was rebuilt as the key shape woven into a seven- or eight-sided
   frame, with two of the shape's sides carried out to the frame, and accepted only if exactly one
   offered shape still closes.
6. **All 103 explanations rebuilt** (`audit/gen-embedded.py`) from the row's own drawing: the
   shape that closes, the option letter, the stroke count, the number of crossings, the measured
   side lengths, where the shape sits, and what each of the three wrong labels would need.

## Result

101 of 101 drawings now close exactly one offered shape. Rows 101 and 102 carry no drawing; they
are a stroke count and a square count, checked by hand against the stem. Gates: `audit_file` 103
clean, 0 failing; `crosscheck` A0 C0 E0 F0 G0; positions A25 B27 C24 D27; `no_removal` 103 to 103
and 412 to 412; `verified_coverage` 103/103; `digits945` PASS; `scan_quality` 0 reused cells.
