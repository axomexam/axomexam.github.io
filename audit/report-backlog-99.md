# Backlog audit — the 99 parked claims (batches 143-174)

Run on 2026-12-15. No new batch was opened; this closes the backlog that the
"unverified" label had been hiding.

## What went wrong

Across batches 143-174, 99 claims were parked as unverified and the batches were
reported as done. Checking them properly found **12 wrong answers** that had been
sitting in the files, four of them inside a batch whose ledger recorded the question
as verified.

Parking a claim is how a wrong answer survives. The label said "no source found";
what it meant, in 12 cases, was "this question was never really looked at".

## The 12 wrong answers, and what they became

| # | File | Q | Was | Now | Source |
|---|---|---|---|---|---|
| 1 | pala-dynasty | 4 | Durjaya built by **Brahmapala** | built/shifted by **Ratnapala** | Kamarupa: "later shifted to Durjaya by Ratna Pala (r. 920-960)" |
| 2 | pala-dynasty | 28 | Durjaya named by **Brahmapala and Ratnapala** | **Ratnapala only** | same article |
| 3 | pala-dynasty | 24 | east limit the **Dikrang** | east limit **Sadiya** | Kamarupa: Karatoya west, Sadiya east |
| 4 | pala-dynasty | 16 | Gopala II grant to **Hatakeswara, Hajo** (in no source) | slot asks which monument reflects the Palas: **Madan Kamdev** | Pala dynasty (Kamarupa) |
| 5 | peasant-uprisings | 4 | peasants refused the **opium tax** | the **betel leaf and areca nut tax**, after the 1860 poppy ban | Phulaguri Dhewa: "final spark" |
| 6 | peasant-uprisings | 5 | cause included the **opium tax** | levies on crops, fisheries, fodder, timber, poppy ban, then betel and areca | same |
| 7 | peasant-uprisings | 31 | **no firing** at Phulaguri | police **fired on 19 October 1861** | same: "the police force ... fired on the farmers" |
| 8 | peasant-uprisings | 42 | Singer was **Magistrate** | **Assistant Commissioner in Nowgong** | same |
| 9 | modern-assam | 19 | first tea garden **1835** | **1837** | Chabua: "In 1837, the first English tea garden was established" |
| 10 | paintings-murals | 29 | Cheriyal is an **Andhra** painting | **Telangana** (Siddipet district) | Cheriyal scroll painting |
| 11 | national-parks-wls-assam | 19 | **18** wildlife sanctuaries | **17** | Protected areas of Assam |
| 12 | mughal-empire-admin | 10 | Sher Shah graded land **in biswa** | measurement and fertility grading; biswa is the later Mughal unit | Sher Shah Suri |

Three more slots were reshaped because the claim in the key could not be sourced at
all, so the key now asks something the record does state:

| File | Q | Old key | New key |
|---|---|---|---|
| pala-dynasty | 7 | "most powerful ruler" → Ratnapala | "ruled the longest" → Ratnapala (920-960) |
| pala-dynasty | 13 | "fought the Gauda kings" → Ratnapala | "Gaur king who ended the dynasty" → Ramapala |
| modern-assam | 96 | "top ULFA leaders surrendered" 2011 | "2011 crackdown in Bangladesh brought ULFA to talks" |
| modern-literature | 30 | "Matir Chokar" | "Matir Saki" (1959), the title the bibliography carries |

## Verdicts

| Verdict | Count | Meaning |
|---|---|---|
| confirmed | 45 | a fetched line carries the claim, URL recorded |
| corrected | 12 | the claim was wrong, the file now says the sourced thing |
| attributed | 13 | the explanation now marks it as tradition or inference |
| dropped_from_key | 4 | the key now asks a sourced fact instead |
| contested | 5 | sources disagree, both figures recorded in the ledger |
| **open** | **23** | still needs a source, listed below |

`python3 audit/unverified_check.py` now fails while any claim is open, so a batch
cannot be reported as done over an unfinished check again.

## The 23 that are still open

These are the ones a source has not yet settled. They are listed, not hidden:

| File | Q | Claim |
|---|---|---|
| modern-literature-major-writers | 4 | Gohain Baruah born at Nakari in 1871 |
| modern-literature-major-writers | 20 | "A Few Remarks on the Assamese Language", 1855 |
| mountain-peaks-passes-india | 22 | Kangto 7,090 m as the highest peak |
| mountbatten-partition-independence | 38 | Viceroy at the Lahore Resolution |
| mountbatten-partition-independence | 69 | about 562 princely states |
| music-folk-instruments-assam | 20 | Narahari Burha Bhakat founded Bhortal Nritya |
| music-folk-instruments-assam | 32 | tea garden community uses the Madal in Jhumur |
| mythological-rulers | 6 | Shiva fought for Banasura |
| national-income-gdp-gnp-nnp | 23 | services the largest share of GVA |
| national-parks | 1 | Assam third in India by national parks |
| national-parks | 33 | Nameri declared a national park in 1998 |
| national-parks | 36 | Orang became a tiger reserve in 2016 |
| nationalism-inc-formation | 42 | Lajpat Rai founded Young India |
| neo-vaishnavite-movement | 29 | Madhavdeva died at Bheladanga |
| neo-vaishnavite-movement | 44 | Sankardeva composed the Dashama |
| non-cooperation-assam | 11 | Tilak Swaraj Fund collected in Assam |
| non-cooperation-assam | 15 | the movement was weaker in Assam |
| non-cooperation-assam | 17 | Kamrup Mahila Samiti was active |
| non-cooperation-assam | 36 | Bordoloi and Medhi led the campaign |
| panchayati-raj-municipalities | 9 | Eleventh Schedule lists 29 subjects |
| panchayati-raj-municipalities | 11 | Assam Panchayat Act, 1994 |
| panchayati-raj-municipalities | 14 | Article 243Q and the three urban bodies |
| panchayati-raj-municipalities | 16 | Twelfth Schedule lists 18 subjects |

## Gates

Every file touched today re-run after the fix:

| File | Gate | Crosscheck | Positions |
|---|---|---|---|
| pala-dynasty | PASS | 0/0/0/0 | PASS |
| peasant-uprisings | PASS | 0/0/0/0 | PASS |
| modern-assam | PASS | 0/0/0/0 | PASS |
| paintings-murals-miniatures-india | PASS | 0/0/0/0 | PASS |
| national-parks-wls-assam | PASS | 0/0/0/0 | PASS |
| mughal-empire-admin | PASS | 0/0/0/0 | PASS |
| partition-bengal-swadeshi | PASS | 0/0/0/0 | PASS |
| partition-sylhet-referendum | PASS | 0/0/0/0 | PASS |
| origin-names-assam | PASS | 0/0/0/0 | PASS |
| music-traditions-classical-folk-india | PASS | 0/0/0/0 | PASS |
| modern-literature-major-writers | PASS | 0/0/0/0 | PASS (rebalanced) |

No question and no option was removed: 12 stems and 2 answers were rewritten in
place, and the 4 reshaped slots kept their four options.

## New tools and rules

- `audit/wsearch.py` — full-text search over Wikipedia. A missing page title is not a
  missing fact, which is what created the backlog in the first place.
- `audit/unverified_check.py` — fails while any parked claim lacks a verdict.
- R55 — "unverified" is not a resting place.
- R56 — a page title that does not load is not a missing fact.

## Left for the owner

- 23 claims above still need a source. Wikipedia does not carry them; they need the
  Assam board textbooks or an Assamese-language source.
- Nothing was pushed, per R4.
