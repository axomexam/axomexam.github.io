# Embedded figures — why this file cannot be certified (2026-12-30)

File: `data/exams/dhs-dme-technical/logical-reasoning/non-verbal-reasoning/embedded-figures/question-001.json`

Rows: 103 (101 with an SVG figure, 2 text-only). Options: 412.

## What was measured

Every figure was parsed from its SVG (`<line>` and `<polygon>`), vertices merged at 1.2 units,
segments split at their crossings, and every simple cycle of 3 to 6 edges classified as
triangle / square / rectangle / rhombus / trapezium / parallelogram / pentagon / hexagon.
That gives the set of shapes a candidate can actually trace in each figure, which is the only
evidence an embedded-figure row has.

## Counts

| result | rows |
|---|---|
| key shape present and the only option shape present | 55 |
| key shape present but a second option shape also present | 23 |
| key shape absent from the figure | 23 |

## Structural defects found

1. **404 of 412 options had an empty Assamese label** (`"as": ""`). Fixed in this session by
   filling the standard names: triangle ত্ৰিভুজ, square বৰ্গ, rectangle আয়ত, rhombus ৰম্বাছ,
   pentagon পঞ্চভুজ, hexagon ষড়ভুজ, trapezium ট্ৰেপিজিয়াম, parallelogram সামান্তৰিক.
2. **5 option drawings contradicted their own label**: a "square" drawn as a 78 x 62 rectangle
   (rows 43, 44, 48) and a "trapezium" drawn as a rectangle (rows 25, 26). Fixed by replacing
   those polygons with the file's own standard square and trapezium polygons.
3. **103 explanations are only 22 distinct sentences** (22-28 words each), a template repeated
   across rows: "Option B is the triangle: it is already drawn inside the figure...". No row
   names its own figure, and no row has a Check line.

## Rows where the key shape is not in the figure (23)

| row | key | shapes actually traceable | options offered |
|---|---|---|---|
| 8 | rectangle | square, triangle | rhombus, pentagon, hexagon, rectangle |
| 9 | rectangle | square, triangle | rectangle, rhombus, pentagon, trapezium |
| 12 | rhombus | square, triangle | square, rectangle, rhombus, triangle |
| 13 | rhombus | hexagon, pentagon, square, triangle | pentagon, hexagon, trapezium, rhombus |
| 19 | rectangle | square | triangle, pentagon, rectangle, hexagon |
| 20 | rectangle | square | triangle, pentagon, trapezium, rectangle |
| 25 | trapezium | hexagon, parallelogram, square, triangle | pentagon, hexagon, rhombus, trapezium |
| 26 | pentagon | hexagon, parallelogram, square, triangle | triangle, pentagon, square, trapezium |
| 29 | rectangle | square | triangle, rectangle, pentagon, hexagon |
| 30 | rectangle | square | triangle, pentagon, rectangle, trapezium |
| 34 | rectangle | square | triangle, rectangle, rhombus, hexagon |
| 35 | rectangle | square | triangle, rhombus, rectangle, pentagon |
| 36 | rectangle | square | triangle, rhombus, trapezium, rectangle |
| 43 | square | pentagon, rectangle, triangle | rhombus, hexagon, trapezium, square |
| 44 | square | pentagon, rectangle, triangle | square, rhombus, hexagon, pentagon |
| 48 | rhombus | pentagon, rectangle, triangle | square, pentagon, rhombus, triangle |
| 51 | rhombus | square, triangle | square, rectangle, pentagon, rhombus |
| 52 | rhombus | square, triangle | square, rhombus, rectangle, hexagon |
| 53 | rhombus | square, triangle | square, rectangle, rhombus, trapezium |
| 83 | rhombus | pentagon, square, triangle | pentagon, hexagon, trapezium, rhombus |
| 94 | rectangle | square | rectangle, triangle, rhombus, pentagon |
| 95 | rectangle | square | triangle, rhombus, hexagon, rectangle |
| 96 | rectangle | square | triangle, rectangle, rhombus, trapezium |

Twelve of these are `rectangle` keys on figures that contain only a square (rows 8, 9, 19, 20,
29, 30, 34, 35, 36, 94, 95, 96). That reading is defensible, because every square is a
rectangle, but the `rectangle` option in this file is drawn as a 78 x 39 rectangle, so the
drawing does not match what the student would trace.

Five rows are simply wrong and cannot be rescued by a convention:

| row | key | what the figure holds | what could be offered |
|---|---|---|---|
| 25 | trapezium | hexagon, parallelogram, square, triangle | hexagon |
| 26 | pentagon | hexagon, parallelogram, square, triangle | square or triangle |
| 43 | square | pentagon, rectangle, triangle | nothing clean — only a non-convex hexagon |
| 44 | square | pentagon, rectangle, triangle | pentagon |
| 48 | rhombus | pentagon, rectangle, triangle | pentagon or triangle |

## Rows where two options are both traceable (23)

These offer, for example, `triangle` and `square` on a figure that contains both, or `square`
and `rhombus` on a figure whose only quadrilateral is a square. A student who traces either one
is right, so the row has two correct answers:

| row | key | also traceable | row | key | also traceable |
|---|---|---|---|---|---|
| 14 | triangle | hexagon, pentagon | 54 | triangle | square |
| 15 | square | hexagon, pentagon | 55 | triangle | square |
| 16 | pentagon | square, triangle | 56 | triangle | square |
| 21 | triangle | hexagon | 57 | triangle | square |
| 22 | triangle | hexagon | 58 | triangle | square |
| 23 | square | hexagon | 59 | triangle | square |
| 24 | square | hexagon | 81 | triangle | pentagon |
| 39 | triangle | parallelogram | 82 | square | pentagon |
| 42 | rhombus | parallelogram | 84 | pentagon | square, triangle |
| 47 | triangle | pentagon | 85 | triangle | hexagon |
| 51 | rhombus | square | 86 | triangle | hexagon |
| 52 | rhombus | square | 87 | square | hexagon |
| 53 | rhombus | square | 88 | square | hexagon |

## Why the batch was not closed

An explanation for an embedded-figure row has to say which lines of the figure form the answer
and why each other option is absent. For 46 of 101 rows that statement would be false, because
another option is equally traceable or the key shape is not in the figure at all. Writing 103
row-specific explanations on top of that would dress up a broken key, which R59 forbids.

## What the owner has to decide

1. Regenerate the 5 broken rows (25, 26, 43, 44, 48) so the figure contains the key shape, or
   re-point their keys to a shape the figure does hold.
2. For the 23 two-answer rows, drop the second traceable shape from the option set (the figure
   stays as it is), or accept the strict convention that a square is never called a rhombus or
   a rectangle.
3. Confirm the 12 square/rectangle rows may be explained as "the figure contains a square, and
   every square is a rectangle".
