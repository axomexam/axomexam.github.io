# Batch 578 deep scan — `data/content/science/microbiology.json`

300 questions, 8 categories, 1,200 options. Pass A solved every question with
the key hidden and matched it to a Wikipedia sentence; Pass B attacked numbers,
stem-key match, second-correct options, negative stems, qualifiers and parity.

## Categories

| Category | Questions |
|---|---|
| Bacteria | 45 |
| Viruses | 45 |
| Microbial Diseases | 45 |
| Immunity and Vaccines | 40 |
| Fungi | 35 |
| Protozoa and Algae | 35 |
| Applied Microbiology and Miscellaneous | 30 |
| Antibiotics and Antimicrobials | 25 |

## Pass B content defects

| Q | Problem | Fix |
|---|---|---|
| 78 | Stem said most animal viruses have DNA; the source says most viruses have RNA and bacteriophages tend to have dsDNA | Stem now asks about bacteriophages |
| 254 | Bacitracin was attributed to Bacillus subtilis; the source says Bacillus licheniformis | Stem now names B. licheniformis |
| 122 | Aspergillus flavus was called a curry pigment source; it has yellow spores and makes aflatoxin | Stem now asks about yellow spores and aflatoxin |
| 138 | Leishmania was called leaf-shaped; the source describes it as oval | Stem now says oval-shaped with a flagellum |
| 72 | Rinderpest was called chicken dengue fever in cattle | Stem now says rinderpest, also called cattle plague |
| 186 | Housefly answer did not follow the cited list | Answer now follows the source: dysentery, tuberculosis, anthrax |
| 5 | Cell wall was called the outer protective layer, but the capsule lies outside it | Stem now asks which rigid layer gives shape |
| 255 | Chloramphenicol was called the drug of choice for typhoid without a date | Stem now says historically |
| 256 | Master-key label was unsupported | Stem now asks about 1949 synthesis |
| 261 | Red-antibiotic label was unsupported | Stem now asks about macrolide use |

## Pass A source alignment

Fourteen rows were reworded: Q7, Q13, Q50, Q53, Q144, Q172, Q194, Q198, Q226,
Q229, Q248, Q279, Q289 and Q284. Examples: capsule became a polysaccharide
layer; Twort became the 1915 discoverer; 72 C and 121 C replaced degree-Celsius
paraphrases; passive immunity now says placenta or breastfeeding.

## Answer-in-stem

Q90, Q120, Q160 and Q195 printed the answer in the stem. They now ask about
moulds/yeasts/mushrooms, reproductive units, the tubercle bacillus and HCV.

## Structural and language work

- All 300 explanations were expanded with a category mechanism sentence.
- 300 answer fields were aligned to the keyed option.
- 22 option sets were reworded; bare symbols got Assamese glosses.
- Positions stayed A75 B75 C75 D75 (25/25/25/25%), longest run 4.

## Gates

```
audit_file          PASS 300/0
crosscheck          A0 C0 E0 F0
answer_positions    PASS A75 B75 C75 D75, longest run 4
no_removal          PASS 300->300, 1200->1200
verified_coverage   PASS 300/300
verify_quotes       300 OK, 0 PART, 0 MISS, 0 ERR
deep_check          300 OK, 0 QUOTE, 0 ANSWER, 0 NOENTRY
unverified_check    no microbiology entry
```

Pass A found 14 source or stem defects. Pass B found 10 content defects. The
second independent scan found no further wrong key.
