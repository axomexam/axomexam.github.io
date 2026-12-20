# Batch 608 deep scan — important-days-themes/question-001.json

180 questions, list schema. All 180 dates were read and checked against a Wikipedia
observance page or a dated news source.

## Defects found (2)

### Q17 — World Leprosy Day conflated with India's Anti-Leprosy Day

- Old answer: “The last Sunday of January (in India on 30 January)”.
- World Leprosy Day is the **last Sunday of January**; India observes **Anti-Leprosy Day
  on 30 January**, Mahatma Gandhi's death anniversary, as a separate observance.
- Wikipedia, *World Leprosy Day*: “World Leprosy Day is observed internationally every
  year on the last Sunday of January.”
- Answer now names both without treating them as the same day.

### Q3 — false “in India” framing

- Old stem: “When is National Human Trafficking Awareness Day observed **in India**?”
- The 11 January observance is not India-specific. The stem and Assamese stem no longer
  claim it is; the date 11 January is unchanged.

## Explanation pass

The gate began with 3 hard failures (`EXPL.as_tautology` on Q108/Q130 and
`EXPL.en_tautology` on Q130) and 75 `en_off_topic` advisories. The common cause was that
the explanation described the observance but never stated its date. Each now ends with
the keyed date. 77 explanations were touched; 103 rows were already complete.

## Verification profile

- 126 rows: Wikipedia page contains the keyed date (deep check OK).
- 54 rows: news or page-less dates, recorded as NOENTRY (not falsely marked OK).
- 0 ANSWER and 0 ERR after the page-less rows were moved to news sources.
- Quote check: 1 exact quote (World Leprosy Day), 0 misses.
- Blind sample: 20/20.

## Spot checks beyond the two defects

- NDRF Raising Day 19 January: PIB, 19 January 2026.
- National Productivity Day 12 February: NASSCOM, 15 February 2026.
- World Civil Defence Day 1 March: Livemint and India Today, 1 March.
- International Day for Disarmament and Non-Proliferation Awareness 5 March: UN, 5 March 2026.
- National Vaccination Day 16 March: WHO and PIB, March 2026.
- World Athletics Day 7 May: World Athletics and Olympics, 7 May 2026.
- Silpi Divas 17 January: The Assam Tribune, 17 January 2026.
- National Deworming Day 10 February / 10 August: Vajiram and ETV Bharat, 2026.
