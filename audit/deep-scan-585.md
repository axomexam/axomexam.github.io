# Batch 585 deep scan — `data/content/science/zoology.json`

300 questions, 8 categories, 1,200 options. Pass A solved every question with
the key hidden; the second pass attacked overlapping names, second-correct
options, qualifiers and positions.

## Categories

| Category | Questions |
|---|---|
| Animal Classification | 45 |
| Vertebrates | 45 |
| Animal Morphology and Body Systems | 40 |
| Invertebrates | 40 |
| Animal Reproduction and Development | 35 |
| Economic Zoology and Miscellaneous | 35 |
| Animal Behaviour and Adaptations | 30 |
| Animal Diseases and Pests | 30 |

## Defects

| Q | Problem | Fix |
|---|---|---|
| 162 | FMD and rinderpest are both viral cattle diseases | Option A became bacterial brucellosis |
| 164 | Nosemosis overlaps pebrine in silkworms | Option B became varroa infestation |
| 165 | Varroa is a mite, not a protozoan | Stem asks for a protozoan disease |
| 167 | Whitefly also damages cotton | Stem asks for the boll-boring caterpillar |
| 174 | Moths also damage stored grain | Stem asks for a beetle pest |
| 204 | Squid and cuttlefish both have internal shells | Stem asks for the cuttlebone; answer Cuttlefish |
| 211 | Aquatic snails use gills | Stem says land snail |
| 262 | Assam migration claim unsupported | Stem asks which Siberian migrant visits India |
| 288 | Muga, eri and pat are all Assam silks | Stem asks which is unique to Assam |

No hard wrong key was found. These were second-correct options and missing
qualifiers, not key-letter errors.

## Structural work

- 206 `answer_as` fields did not equal the keyed option; all 300 were aligned.
- 300 explanations were tautologies or short and were expanded with a category
  mechanism sentence.
- 219 keys were moved into an ABCD cycle, from A56 B98 C88 D58 (run 4) to
  A75 B75 C75 D75 (run 1).
- One untranslated option (HIV) was transliterated as এইচ আই ভি.

## Gates

```
audit_file          PASS 300/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A75 B75 C75 D75, longest run 1
no_removal          PASS 300->300, 1200->1200
verified_coverage   PASS 300/300
verify_quotes       309 OK, 0 PART, 0 MISS, 0 ERR
deep_check          300 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
```

The second pass found no hard wrong key. The remaining defects were overlapping
names and missing qualifiers.
