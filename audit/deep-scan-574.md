# Batch 574 deep scan — `data/content/science/human-physiology.json`

300 questions, 8 categories, 1,200 options. Every question was solved from the
stem and options before the key was compared with a Wikipedia source. The file
uses the standard `options` / `correct` shape, so `deep_check.py` applies.

## Categories

| Category | Questions |
|---|---|
| Digestive System | 40 |
| Circulatory System | 40 |
| Respiratory System | 40 |
| Excretory System | 35 |
| Nervous System | 40 |
| Endocrine System | 40 |
| Reproductive System | 45 |
| Muscular and Miscellaneous Physiology | 20 |

## Key result

No key index had to move. Ten questions were defective: one wrong option, three
second-correct options, two over-general/popular-label stems, one stem leak and
three wording/unit problems.

## Content corrections

| Q | Problem | Fix |
|---|---|---|
| 68 | Pericardium (epicardium) conflated the sac with the outer heart-wall layer | Option and answer now Epicardium |
| 7 | Claim that HCl kills bacteria and activates pepsin was not supported | Option now “It activates pepsinogen” |
| 75 | Platelets are cell fragments; WBC lifespan varies | Stem asks for the fragment that clots blood and survives 8–10 days |
| 76 | “Lakh per cubic millimetre” is not the source unit | Option now 150,000 to 400,000 per microlitre |
| 188 | Source gives nerve speed in m/s | Option now About 120 m/s |
| 198 | Insulin and glucagon both control blood sugar | Stem asks which hormone lowers blood sugar |
| 199 | Glucagon and cortisol both raise blood sugar | Stem specifies a pancreatic hormone |
| 207 | PTH and calcitonin both regulate blood calcium | Stem asks which hormone raises blood calcium |
| 234 | “Love hormone” is a popular label | Stem asks about childbirth and social bonding |
| 21 | Stem contained trypsinogen, printing the answer Trypsin | Stem now asks for the enzyme activated in the duodenum |

## Structural and language work

- 300/300 explanations were below the gate and were expanded with a
  category-specific mechanism sentence.
- 200 answer fields were aligned to their keyed option; 165 were failing the
  STRUCT gate.
- Assamese transliterations: mmHg blood-pressure units and GABA.
- Positions stayed A68 B75 C78 D79 (23/25/26/26%), longest run 5.

## Gates

```
audit_file          PASS 300/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A68 B75 C78 D79, longest run 5
no_removal          PASS 300->300, 1200->1200
verified_coverage   PASS 300/300
verify_quotes       300 OK, 0 PART, 0 MISS, 0 ERR
deep_check          300 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no human-physiology entry
```

The 300 verified rows use 53 Wikipedia articles. No question is parked as
unverified.
