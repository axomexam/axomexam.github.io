# Batch 292 — `data/mock-test/gk/economics/set-10.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **5** |
| — answer / options / question text fixed | 4 |
| — explanation rewritten | 3 |
| Questions already correct (no change) | 20 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 13 | `question_en` | About 2.28 lakh hectares of Assam are under the plantations of which industry? | Which industry dominates the plantations on either side of the Brahmaputra in Assam? |
| 13 | `question_as` | অসমত প্ৰায় 2.28 লাখ হেক্টৰ মাটি কোনটো উদ্যোগৰ বাগিচাৰ অধীনত আছে? | ব্ৰহ্মপুত্ৰৰ দুয়োপাৰে থকা বাগিছাসমূহত কোন উদ্যোগৰ প্ৰাধান্য আছে? |
| 14 | `question_as` | অসমৰ হস্তশিল্প খণ্ড প্ৰধানকৈ কিৰ বাবে জনাজাত? | অসমৰ হস্তশিল্প খণ্ড প্ৰধানকৈ কিহৰ বাবে জনাজাত? |
| 16 | `question_as` | ৰেশমপালন হৈছে কিৰ পালন? | ৰেশমপালন হৈছে কিহৰ পালন? |
| 21 | `question_as` | অসমৰ গ্ৰাম্য অৰ্থনীতি প্ৰধানকৈ কিৰ ওপৰত নিৰ্ভৰশীল? | অসমৰ গ্ৰাম্য অৰ্থনীতি প্ৰধানকৈ কিহৰ ওপৰত নিৰ্ভৰশীল? |

## Explanations rewritten

3 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 9 | Which national park of Assam contributes significan… | Kaziranga is a World Heritage Site on the edge of the Brahmaputra, and the rise in tourist inf… | Wildlife tourism is a major contributor to Assam's economy, and the state's protected areas, Kaziranga and Manas among them, draw… |
| 13 | Which industry dominates the plantations on either … | Assam has about 850 tea gardens spread over roughly 2.28 lakh hectares, and the industry built… | The tea industry dominates: Assam is the world's largest tea-growing region, its gardens lying on either side of the Brahmaputra,… |
| 14 | Assam's handicraft sector is chiefly known for? | Bamboo and cane craft supply the commonest articles of daily use in Assam, from household good… | Handlooms and handicrafts are traditional industries that survive in Assam, and cane and bamboo-based industry is among the state… |

## Verification

```
python3 audit/audit_file.py data/mock-test/gk/economics/set-10.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## A second pass earns its keep

This file was audited in batch 283. The gate is already clean, the spread passes, and the
answers are right, so a second pass looks like busywork. It was not. Batch 283 replaced the
original Q14 stem with:

> About 2.28 lakh hectares of Assam are under the plantations of which industry?

That number, and the 850 tea gardens that went with it, appear on **no article**. Not
`Economy of Assam`, not `Assam`, not `Assam tea`. A grep of all three returns nothing for
`2.28`, `lakh hectare` or `850`. So the fix traded one unsourced claim for another, and every
gate passed it, because a plausible number is exactly what a gate cannot judge.

The stem now rests on a sentence that exists:

> The state of Assam is the world's largest tea-growing region by production, lying on either
> side of the Brahmaputra River. — `Assam tea`

Which industry dominates the plantations on either side of the Brahmaputra? Tea. Key still C.

The lesson generalises to every reword in this audit: **land the new stem on a quotable
sentence, not on a remembered figure.** A number that feels right is the most dangerous thing
to write into a question.

## Two explanations credited a page with something it does not say

- Q10 said the rise in tourist inflow around Kaziranga had raised local incomes. `Economy of
  Assam` says nothing of the kind; `Assam` says "Wildlife tourism is a major contributor to
  the economy of the state, aided by the presence of various protected areas including the
  Kaziranga and Manas".
- Q15 said bamboo and cane "supply the commonest articles of daily use". No page says that.
  `Assam` says handlooms and handicrafts are traditional industries that survive in the
  state, and lists cane and bamboo-based industry among them.

Mis-citation is the commonest defect in these hand-written explanations: the fact is true,
the attribution is invented.

## Assamese

Three stems read `কিৰ` where `কিহৰ` is correct (Q15, Q17, Q22). Same slip as batches 289 and
290; it keeps coming back, so the pattern is worth grepping for in every file.

## Verified this pass

Tea at 60 per cent of India's output (`Economy of Assam` crop table) · Assam and southern
China as the only two regions with native tea (`Assam tea`) · Tocklai 1911 near Jorhat ·
Guwahati Tea Auction Centre 1970, CTC volume world's largest · Digboi 1901, India's oldest
operating refinery · Sualkuchi, "Manchester of Assam", 35 km from Guwahati in Kamrup ·
Muga silk as a registered GI with a golden tint · 70 per cent of Indian rhinos at Kaziranga ·
Brahmaputra below the Lohit, 20 km wide in parts, Jamuna in Bangladesh · Brahmaputra Board
flood measures with Majuli eroding · sericulture as silkworm rearing · coal among Assam's
minerals · sal, needlewood and teak as the dominant timber species · Look East from 1991,
now Act East · services at 45 per cent of GSDP in 2021-22.
