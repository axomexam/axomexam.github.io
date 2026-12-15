# Batch 86 — `data/content/gk/dwarf-planets-asteroids-comets-meteors.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **11** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 11 |
| Questions already correct (no change) | 14 |
| Questions removed | **0** |

## Explanations rewritten

11 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 1 | Who defined the term 'dwarf planet'? | The term 'dwarf planet' was defined by the International Astronomical Union (IAU) in 2006. | The International Astronomical Union is the body that votes on names and categories, and its 2006 general assembly is where the d… |
| 2 | Name the five recognized dwarf planets. | The five recognized dwarf planets are Ceres, Pluto, Haumea, Makemake and Eris. | Five bodies are recognised, Ceres in the belt and Pluto, Haumea, Makemake and Eris beyond Neptune, and more candidates are waitin… |
| 3 | Where is Pluto located? | Pluto is located in the Kuiper Belt, a region beyond Neptune's orbit. | Pluto sits in the Kuiper Belt, the ring of icy bodies beyond Neptune, which is why its orbit crosses that of Neptune. |
| 4 | When was Pluto reclassified from a planet to a dwar… | Pluto was reclassified from a planet to a dwarf planet in 2006 by the IAU. | The reclassification came at the 2006 IAU assembly, when the new definition of a planet required a body to have cleared its orbit… |
| 5 | Who discovered Pluto? | Pluto was discovered by Clyde Tombaugh in 1930. | Clyde Tombaugh found Pluto in 1930 at the Lowell Observatory, and it was announced as the ninth planet that year. |
| 8 | What is the largest asteroid? | Ceres is the largest object in the asteroid belt and is classified as a dwarf planet. | Ceres is the largest asteroid at about 940 kilometres across, and it is the only one in the belt that is round enough to count as… |
| 10 | What are the parts of a comet? | A comet consists of a nucleus, coma, hydrogen envelope and two tails (dust tail and ion tail). | A comet has a nucleus of ice and dust, a coma of gas around it, a hydrogen envelope further out, and an ion tail and a dust tail … |
| 11 | What is Halley's Comet's orbital period? | Halley's Comet has an orbital period of about 76 years. | Halley returns about every 76 years, and its last appearance was in 1986, which puts the next one around 2061. |
| 14 | What is a meteor shower? | A meteor shower occurs when Earth passes through the debris trail left by a comet. | A shower happens when Earth crosses the dust trail a comet left behind, and the meteors all seem to radiate from one point in the… |
| 15 | What is the Perseid meteor shower associated with? | The Perseid meteor shower is associated with comet Swift-Tuttle. | The Perseids come from Comet Swift-Tuttle, and they peak in August each year when Earth crosses the trail. |
| 19 | What is a near-Earth object (NEO)? | A near-Earth object (NEO) is an asteroid or comet whose orbit brings it close to Earth's orbit. | A near-Earth object is one whose orbit comes within about 0.05 astronomical units of Earth, so it is tracked for impact risk. |

## Verification

```
python3 audit/audit_file.py data/content/gk/dwarf-planets-asteroids-comets-meteors.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
