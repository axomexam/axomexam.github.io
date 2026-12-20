# Deep scan — batch 565, `data/content/science/anatomy.json`

300 anatomy questions in seven categories: Skeletal System (45), Muscular System (40), Organ Systems
Overview (40), Sense Organs (40), Joints and Bones (40), Human Body Organs and Functions (50), and
Medical Terminology and Miscellaneous (45).

Every question was solved independently. Every answer was then checked against a Wikipedia article and
the exact quote was recorded in `audit/verified-science-anatomy.json` (300 rows, 303 quotes including the
three corrections).

## Content corrections

| Q | Was | Now | Why |
|---|---|---|---|
| 1 | About 300 bones at birth | About 270 bones | Wikipedia, *Human skeleton*: "It is composed of around 270 bones at birth – this total decreases to around 206 bones by adulthood". 300 was an older textbook figure. |
| 5 | "Which is the strongest bone?" | "Which bone is the only bone in the upper leg?" | No Wikipedia article states that the femur is the strongest bone. *Femur*: "the femur is the only bone in the upper leg and the longest bone in the human body." Key C and all options unchanged. |
| 294 | "What is the smallest cell?" | "Which of these is the male gamete?" | No Wikipedia article states that the sperm is the smallest human cell. *Sperm*: "is the male reproductive cell, or gamete". Key D and all options unchanged. |

## Checks that passed

- **Keys:** 299 of 300 were already correct. Q1 was the only wrong figure; Q5 and Q294 were unsupported
  superlatives, not wrong keys.
- **Explanations:** 296 were below the 90/70-character gate or tautological. All 300 were expanded in
  English and Assamese, each naming the keyed answer and adding a factual context sentence. Minimum
  lengths: EN 153, AS 126.
- **Positions:** A57 B83 C72 D88 (19/28/24/29%) — every letter inside the 10–40% band, longest run 5.
  No rebalancing.
- **Crosscheck:** A0 C0 E0 F0 (no answer printed in a stem, no year mismatch, no negative stem, no
  duplicate option text).
- **Removal:** 300 → 300 questions, 1,200 → 1,200 options.
- **Quotes:** `verify_quotes.py` 303/303 OK; `verified_coverage.py` missing=[], extra=[].
- **Deep check:** 251 OK, 36 ANSWER, 13 QUOTE, 0 NOENTRY. The ANSWER/QUOTE rows are wording-overlap
  advisories (for example, the answer says "five litres" while the quote says "5 l"); every one is backed
  by an exact quote and, where the count needs arithmetic, a `logic` note.

## Numeric rows with explicit logic

- **Q10** adult vertebral column: 33 vertebrae at birth; the adult has 24 free vertebrae plus the fused
  sacrum (1 bone) and coccyx (1 bone) = **26 bones**.
- **Q23** upper limb: 1 humerus + 1 radius + 1 ulna + 8 carpals + 5 metacarpals + 14 phalanges = **30**.
- **Q30** metacarpals: one for each of the **five** digits.
- **Q246** skin: the epidermis and dermis are the two primary layers; the hypodermis below them is the
  third layer.

## Categories checked

- **Skeletal:** 206 adult / 270 newborn, 22 skull, 8 cranial, 14 facial, 26 vertebral, 7 cervical,
  12 thoracic, 5 lumbar, 5 sacral, 4 coccygeal, 12 rib pairs, 7 true, 5 false, 11th–12th floating,
  30 upper limb, 30 lower limb, 8 carpals, 5 metacarpals, 14 hand phalanges, 7 tarsals, 5 metatarsals,
  14 foot phalanges.
- **Muscular:** 600+ muscles, three types, voluntary/involuntary, largest/smallest/longest, attachments,
  sarcomere, actin/myosin, ATP, atrophy, cramp, fatigue.
- **Organ systems:** 11 systems, each function and organ list, homeostasis, skin as the largest organ.
- **Sense organs:** eye layers and fluids, rods/cones, ear ossicles, cochlea, semicircular canals,
  taste, smell, touch, myopia/hypermetropia, cataract.
- **Joints:** fibrous/cartilaginous/synovial, six synovial types and examples, sutures, knee/hip/shoulder,
  synovial fluid, gout, arthritis.
- **Organs:** heart chambers and pacemaker, liver/bile, kidneys/nephron, lungs and lobes, brain parts,
  digestion, endocrine glands, blood cells and plasma, bladder, uterus, skin layers.
- **Terminology:** prefixes and suffixes, histology/cytology/anatomy/physiology, cell structures,
  chromosomes/DNA, vital signs, anaemia/diabetes/hypertension, immunity, metabolism, ovum/sperm.
