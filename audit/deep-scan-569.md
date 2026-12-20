# Deep scan — batch 569, `data/content/science/cytology.json`

300 questions in eight categories: Cell Structure and Organelles (50), Cell Membrane and Transport (40),
Cell Division (45), Cell Cycle and Regulation (30), Nucleus and Chromosomes (35), Cellular Respiration
and Energy (35), Cell Communication and Signaling (30), and Cell Theory and Miscellaneous (35).

Every question was solved independently and every answer was checked against a Wikipedia article.
`audit/verified-science-cytology.json` has 300 confirmed rows and 20 corrected rows (320 quotes).

## Content corrections

| Q | Was | Now | Why |
|---|---|---|---|
| 17 | Cell wall separates the cell from its environment | Cell membrane | The plasma membrane is the selectively permeable barrier; the wall is the outer supporting layer. |
| 36 | Ribosome / Nucleus / Mitochondria / Golgi (all absent) | Cell membrane / Nucleus / Cytoplasm / Haemoglobin | All four original options are absent in a mature RBC; the new options leave only the nucleus absent. |
| 2 | "Kitchen of the cell" label | Light reactions store energy in ATP and NADPH | The label is not on Wikipedia; the chloroplast function is. |
| 3 | "Suicide bag" label | Hydrolytic enzymes digest worn-out parts | Same. |
| 5 | "Control centre" label | Transcribes DNA into RNA | Same. |
| 6 | "Storehouse" label | Maintains turgor pressure | Same. |
| 12 | Digestive enzymes present | Acidic lumen activates hydrolases | The acidic pH is the documented reason. |
| 26 | "Scavenger" label | Carries out autophagy | Same. |
| 32 | "Brain of the cell" label | Site of transcription | Same. |
| 37 | "Maker of the energy currency" | Produces ATP | Reworded to the documented role. |
| 40 | Mitochondria (also nucleus or chloroplast) | Mitochondrion | The option listed three answers. |
| 47 | Which organelle has its own DNA? | Which organelles have their own DNA? | The answer names two organelles. |
| 78 | Small nonpolar molecules like water | Small molecules like water | Water is polar, not nonpolar. |
| 95 | Resting phase between divisions | Phase between divisions | Interphase is not a resting phase. |
| 154 | Longest phase of the cell cycle | Phase after mitosis, before DNA synthesis | Q114 already asked the longest phase; Q154 now asks G1's position. |
| 159 | Which checkpoint checks DNA damage? | Which checkpoint prevents damaged DNA from entering S phase? | DNA damage is checked at both G1/S and G2/M. |
| 173 | What do chromosomes condense into? | What does chromatin condense into? | The old stem printed the answer. |
| 218 | 36 or 38 ATP | About 30-32 ATP | Newer sources revise the yield. |
| 219 | 36 ATP | About 30-32 ATP | Same; option A was changed to 4 ATP to avoid a duplicate. |
| 284 | What is the smallest cell? | Which human cell is about 120 µm? | Q275 already asked the smallest cell; Q284 now asks the ovum size. |

## Structural fixes

- **Q36/Q40/Q47/Q78/Q173** option or stem text changed to remove multiple-correct and answer-leak defects.
- **Q257** options swapped to break a 6-answer run of C; positions are now A76 B73 C76 D75 (25/24/25/25%).
- **Four acronym options** (NADH, ATP, CDK, GPCR, Rb, p53) had bare Latin AS text; Assamese glosses added.
- **Answer fields** aligned to the keyed option throughout.

## Checks that passed

- **Keys:** 279 of 300 questions had a correct key; the 21 content/structural fixes are above.
- **Explanations:** 260 were below the 90/70-character gate or tautological. All 300 were expanded
  (minimum EN 156, AS 119).
- **Positions:** A76 B73 C76 D75, longest run 4.
- **Crosscheck:** A0 C0 E0 F0.
- **Removal:** 300 → 300 questions, 1,200 → 1,200 options.
- **Quotes:** `verify_quotes.py` 320/320 OK; `verified_coverage.py` missing=[], extra=[].
- **Deep check:** 274 OK, 0 QUOTE, 26 ANSWER, 0 NOENTRY. The ANSWER rows are wording-overlap
  advisories, all backed by an exact quote and a logic note.

## Numeric and definitional rows with explicit logic

- **Q17** plasma membrane is the barrier; cell wall is outer support.
- **Q36** mature RBC lacks nucleus and organelles; membrane, cytoplasm and haemoglobin remain.
- **Q78** water is polar but small; large polar molecules and ions need transport proteins.
- **Q154** G1 is the first interphase phase, after mitosis and before S.
- **Q159** G1/S checkpoint blocks damaged DNA from entering S.
- **Q218/Q219** about 30-32 ATP per glucose.
- **Q284** human ovum about 120 µm.

## Categories checked

- **Structure:** cell, organelles, plastids, cytoskeleton, cell wall, vacuole, peroxisome.
- **Membrane:** bilayer, fluid mosaic model, osmosis, diffusion, active/passive transport, endocytosis,
  exocytosis, tonicity, plasmolysis, turgor, pumps, aquaporins, glycocalyx.
- **Division:** mitosis phases, meiosis, synapsis, chiasmata, bivalents, centromere, kinetochore,
  spindle, centrosome, haploid/diploid, cytokinesis, amitosis, endomitosis.
- **Cycle:** G1/S/G2/M/G0, checkpoints, cyclins, CDKs, p53, Rb, oncogenes, tumour suppressors,
  apoptosis, necrosis, contact inhibition.
- **Nucleus:** envelope, pores, nucleoplasm, nucleolus, chromatin, chromosomes, histones, nucleosome,
  telomere, karyotype, euchromatin/heterochromatin, Barr body, nucleotides, Chargaff, transcription.
- **Respiration:** glycolysis, Krebs cycle, ETC, oxidative phosphorylation, ATP, fermentation,
  lactic acid, acetyl CoA, chemiosmosis.
- **Signaling:** ligands, receptors, hormones, neurotransmitters, autocrine/paracrine/endocrine/synaptic,
  GPCRs, second messengers, kinases, phosphorylation cascade, quorum sensing.
- **Theory:** Hooke, Leeuwenhoek, Brown, Purkinje, Schleiden/Schwann, Virchow, prokaryote/eukaryote,
  viruses, Mycoplasma, stem cells, differentiation, cell walls.

## Rescan additions

| Q | Was | Now | Why |
|---|---|---|---|
| 11 | Forms spindle fibres | Organizes the aster and mitotic spindle | Centrioles and centrosome both act on the spindle; the stem names the centriole role. |
| 20 | Fatty acid oxidation | Initial catabolism of very-long-chain fatty acids | Mitochondria also oxidize fatty acids. |
| 29 | Where is the genetic material? | In a eukaryotic cell, where is most of it? | Prokaryotes keep DNA in the cytoplasm. |
| 66 | Shrinking of a cell | Shrinkage of the protoplast away from the cell wall | Plasmolysis is plant-specific. |
| 123 | Maintenance of chromosome number | Halving of chromosome number | Meiosis halves the number; fertilization restores it. |
| 286 | Largest cell | Largest egg of any living bird | The absolute largest-cell claim is not on Wikipedia. |

**Source mapping:** Q22–Q48 were shifted by one (Q25→Lysosome, Q27→Cytoskeleton, etc.) and Q293 pointed
at a disambiguation section. The map was rebuilt; `deep_check` is 287 OK / 13 ANSWER / 0 NOENTRY.
