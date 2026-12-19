# Batch 527 — `data/content/reasoning/analogy.json`

## Summary

| | |
|---|---|
| Questions audited | **73** |
| Questions corrected | **21** |
| — answer / options / question text fixed | 10 |
| — explanation rewritten | 18 |
| Questions already correct (no change) | 52 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 39 | `options_as` | D / E / F / G | ডি / ই / এফ / জি |
| 40 | `options_as` | JKL / IJK / KLM / HJI | জে কে এল / আই জে কে / কে এল এম / এইচ জে আই |
| 41 | `options_as` | B / C / D / E | বি / চি / ডি / ই |
| 42 | `options_as` | জাক / শলা / অহংকাৰ / দল | জাক / স্কুল / অহংকাৰ / দল |
| 43 | `options_as` | জাক / দল / পাল / দল | জাক / দল / পাল / ঝাঁক |
| 44 | `options_as` | গংগা / ব্ৰহ্মপুত্র / যমুনা / গোদাবৰী | গংগা / ব্ৰহ্মপুত্ৰ / যমুনা / গোদাবৰী |
| 48 | `options_as` | মধ্যপ্রদেশ / বিহাৰ / ওড়িশা / গুজৰাট | মধ্যপ্ৰদেশ / বিহাৰ / ওড়িশা / গুজৰাট |
| 51 | `options_as` | মণিপুৰ / অৰুণাচল প্রদেশ / মিজোরাম / ত্রিপুৰা | মণিপুৰ / অৰুণাচল প্ৰদেশ / মিজোরাম / ত্রিপুৰা |
| 54 | `question_en` | Northeast : Seven Sisters :: Assam : ? | Northeast : Seven Sisters :: Guwahati : ? |
| 54 | `question_as` | উত্তৰ-পূব : সাত ভনী :: অসম : ? | উত্তৰ-পূব : সাত ভনী :: গুৱাহাটী : ? |
| 70 | `question_en` | Assam : Tezpur :: Rajasthan : ? | Assam : Dispur :: Rajasthan : ? |
| 70 | `question_as` | অসম : তেজপুৰ :: ৰাজস্থান : ? | অসম : দিসপুৰ :: ৰাজস্থান : ? |

## Explanations rewritten

18 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 14 | Cow : Moo :: Cat : ? | A cow moos, so a cat meows. Bark, roar and chirp are the sounds of dog, lion and bird. | A cow makes the sound 'moo', so the cat must be paired with the sound it makes. A cat meows; bark, roar and chirp are the sounds … |
| 38 | Chess : Board :: Tennis : ? |  |  |
| 39 | A : C :: B : ? |  |  |
| 40 | ABC : DEF :: GHI : ? |  |  |
| 41 | 1 : A :: 2 : ? |  |  |
| 42 | Sheep : Flock :: Fish : ? |  |  |
| 43 | Lion : Pride :: Wolf : ? |  |  |
| 47 | Brahmaputra : Assam :: Ganga : ? | The Brahmaputra is the major river flowing through Assam, so the Ganga flows mainly through Ut… | The Brahmaputra is the major river flowing through Assam, so the Ganga flows through Uttar Pradesh. Punjab, Rajasthan and Kerala … |
| 50 | Srimanta Sankardeva : Vaishnavism :: Madhavdeva : ? | Sankardeva is associated with the Vaishnavite movement, so Madhavdeva is associated with the N… | Sankardeva is associated with the Vaishnavite movement, so Madhavdeva is associated with the Namghar (Prayer House), the prayer h… |
| 54 | Northeast : Seven Sisters :: Guwahati : ? | The seven Northeastern states are called the Seven Sisters, and Assam is known as the Gateway … | The seven Northeastern states are called the Seven Sisters, and Guwahati is described as the Gateway of Northeast. The other opti… |
| 55 | Silk : Muga :: Tea : ? | Muga silk is a speciality of Assam, so tea is also a well-known product of Assam. Kerala, Punj… | Muga is a type of silk, and Assam is a type of tea, so the relation is category to type. Kerala, Punjab and Haryana are not tea t… |
| 59 | Eye : See :: Ear : ? |  |  |
| 61 | Sleep : Tired :: Eat : ? |  |  |
| 65 | Hand : Glove :: Foot : ? | A glove is the outer covering worn on the hand, so a shoe is the outer covering worn on the fo… | A glove is a covering worn directly on the hand, so a sock is a covering worn directly on the foot. A shoe is worn over the sock,… |
| 66 | Chair : Sit :: Bed : ? |  |  |
| 68 | Clock : Time :: Scale : ? | A clock measures time, so a measuring scale measures length. Weight, temperature and speed are… | A clock measures time, and a weighing scale measures weight. Length is measured by a ruler, temperature by a thermometer and spee… |
| 69 | Weight : Kilogram :: Length : ? | The kilogram is the standard unit of weight, so the metre is the standard unit of length. Litr… | The kilogram is the standard unit of weight, so the meter is the standard unit of length. Litre, second and gram measure volume, … |
| 70 | Assam : Dispur :: Rajasthan : ? | The pair links a state with a well-known city of that state, and among the options Jaipur is t… | Dispur is the capital of Assam, so Jaipur is the capital of Rajasthan. Bikaner, Udaipur and Jodhpur are other cities but not the … |

## Verification

```
python3 audit/audit_file.py data/content/reasoning/analogy.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.

## Analysis — batch 527 (question numbers below are 1-based)

Content defects: **1 wrong key** (Q69), **1 wrong stem** (Q71), **1
key/explanation mismatch** (Q66), **1 unsourced epithet** (Q55), **1 relation
mismatch** (Q56) and **1 over-claim** (Q48), plus 6 gate failures and AS parity
fixes. All 73 pairs were solved independently.

### The real defects

| Q | Was | Now |
|---|---|---|
| Q69 | `Clock : Time :: Scale : ?` keyed **Length**, explanation about a measuring scale | keyed **Weight**; a weighing scale measures weight |
| Q71 | `Assam : Tezpur :: Rajasthan : ?` — Tezpur is not the capital | `Assam : Dispur :: Rajasthan : ?` |
| Q66 | keyed **Sock**, but the explanation argued for **Shoe** | explanation now supports Sock, worn directly on the foot |
| Q55 | `Assam` was called the Gateway of Northeast; Wikipedia attributes that to **Guwahati** | stem now asks for **Guwahati** |
| Q56 | `Silk : Muga :: Tea : ?` was explained as a place relation | explained as category to type: Muga is a type of silk, Assam a type of tea |
| Q48 | said the Ganga flows **mainly** through Uttar Pradesh | says it flows through Uttar Pradesh |

Q66 is the clearest lesson: the key was defensible but the explanation argued
for a different option. A key-match check passes; only reading the reasoning
catches it.

### Deep verification of all 73

Every pair was solved from the relation, not from the key:

- synonyms and antonyms Q1-Q4;
- number rules Q5-Q9;
- animal homes, young and sounds Q10-Q15;
- worker, tool and place Q16-Q19;
- instruments Q20-Q21;
- capitals, currencies and books Q22-Q29;
- part-whole, cause-effect, degree and family Q30-Q37;
- games, letters, groups Q38-Q44;
- Assam and India facts Q45-Q56, Q71-Q73;
- professions and general pairs Q57-Q70.

Risky facts were checked against Wikipedia: Guwahati on the Brahmaputra, Manas
as a Project Tiger reserve, Pongal in Tamil Nadu, the Ganga in Uttar Pradesh,
Sanchi in Madhya Pradesh, Bhogali Bihu in January, the Namghar, Itanagar,
Majuli, Muga silk, the weighing scale, the metre, Jaipur, Chakrashila and
Orang.

### Language and explanations

Six questions failed the gate: Q15, Q39, Q40, Q41, Q42 and Q67. Q40-Q42 had
Latin AS options (D, E, F, G and letter groups); they now read ডি, ই, এফ, জি
and জে কে এল, আই জে কে, কে এল এম, এইচ জে আই. Q44 had the same AS gloss দল for
Pack and Swarm; Swarm is now ঝাঁক. Several AS options used a different spelling
from their explanation (ব্ৰহ্মপুত্র, মধ্যপ্ৰদেশ, অৰুণাচল প্ৰদেশ); they now match.

### Answer positions

Not applicable: the key is the option letter in `a`, with no `correct` index.

### Source quotes

General analogies use the Wikipedia article **Analogy**:

> analogy is a comparison or correspondence between two things

Specific facts use their own article, for example **Weighing scale**:

> a scale or balance is a device used to measure weight or mass

and **Bihu**:

> 'bhogali' or 'magh bihu' observed in january

All 85 source rows were fetched with `python3 audit/wp.py` and passed
`verify_quotes.py`.

### Gates

| Check | Result |
|---|---|
| `audit_file.py --check` | **PASS 73/0** |
| `crosscheck.py` | **A0 C0 E0 F0** |
| `answer_positions.py` | not applicable — no `correct` index |
| `no_removal.py` | **73→73, 292→292** — PASS |
| `verified_coverage.py` | missing=[] extra=[] — PASS |
| `verify_quotes.py` | **85/85 OK** |
| independent answer verification | **73/73** |
| `deep_check.py` | not applicable: raises `KeyError: 'correct'`; the independent scan is the deep check |

### Pre-existing backlogs (not this file)

- `unverified_check.py` reports no parked claim in this file.
- `dup_answers.py` reports no group in this file.
- `superlatives.py` reports no question in this file.
- `coverage.py --check` reports a duplicate ledger for `economics/set-10.json`;
  both files are present at `HEAD`, so this predates the batch.
