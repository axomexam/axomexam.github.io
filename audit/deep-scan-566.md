# Deep scan — batch 566, `data/content/science/astrophysics.json`

250 questions in seven categories: Solar System (40), Sun and Stars (40), Moon, Eclipses and Tides (30),
Planets and Satellites (30), Galaxies, Universe and Cosmology (40), Space Exploration (35), and Celestial
Objects (35).

Every question was solved independently. Every answer was then checked against a Wikipedia article and
the exact quote was recorded in `audit/verified-science-astrophysics.json` (250 rows, 255 quotes including
the five corrections).

## Content corrections

| Q | Was | Now | Why |
|---|---|---|---|
| 14 | Coldest planet: Neptune (C) | Uranus (A) | *Uranus*: "The lowest temperature recorded in Uranus's tropopause is 49 K, making Uranus the coldest planet in the Solar System." Neptune is cold but not the coldest. |
| 20 | Options A Uranus and B Venus were both retrograde | Option A is Mars; key B Venus | *Venus*: "Venus has retrograde rotation ... it rotates clockwise around its own axis". Uranus is also retrograde, so the original had two correct options. |
| 31 | "Which planet is called the King of the solar system?" | "Which planet is the most massive of the eight planets?" | The "King" epithet is not in Wikipedia. *Jupiter*: "As the most massive of the eight planets, the gravitational influence of Jupiter has helped shape the Solar System." |
| 209 | "First reusable spacecraft in history" | "First operational orbital spacecraft designed for reuse" | *Space Shuttle*: "the space shuttle was the first operational orbital spacecraft designed for reuse". The broader claim ignores the suborbital X-15. |
| 218 | "Most famous short-period comet" | "Which comet's return was first predicted by Edmond Halley?" | *Halley's Comet* records the "first predicted return"; Wikipedia does not call it "most famous". |

## Format fixes found by the gate

- **Q93**: `answer_as` differed from the keyed option by one conjunct; set to the option text exactly.
- **Q212**: PSLV/SSLV/GSLV/LVM3 were bare Latin acronyms; transliterated to পি এছ এল ভি, এছ এছ এল ভি,
  জি এছ এল এম মাৰ্ক 2 and এল ভি এম 3.
- **Q31**: the Assamese explanation was under half the English length; lengthened.

## Checks that passed

- **Keys:** 249 of 250 were already correct; Q14 was the only wrong key. Q20 was a double-correct
  ambiguity, not a wrong key.
- **Explanations:** 193 were below the 90/70-character gate or tautological. All 250 were expanded in
  English and Assamese (minimum EN 147, AS 104).
- **Positions:** A59 B58 C63 D70 (24/23/25/28%) — all inside the 10–40% band. No rebalancing.
- **Crosscheck:** A0 C0 E0 F0 (no answer printed in a stem, no year mismatch, no negative stem, no
  duplicate option text).
- **Removal:** 250 → 250 questions, 1,000 → 1,000 options.
- **Quotes:** `verify_quotes.py` 255/255 OK; `verified_coverage.py` missing=[], extra=[].
- **Deep check:** 183 OK, 35 QUOTE, 32 ANSWER, 0 NOENTRY. The ANSWER/QUOTE rows are wording-overlap
  advisories (for example, "150 million km" vs the AU definition); every one has an exact quote and a
  logic note where a count or qualifier is needed.

## Numeric and superlative rows with explicit logic

- **Q14** Uranus 49 K tropopause → coldest planet; Neptune is cold but not the coldest.
- **Q18** 1 AU = 149,597,870.7 km ≈ 150 million km.
- **Q19** 8.3 minutes ≈ 8 minutes 20 seconds.
- **Q22** Jupiter System I period 9 h 50 m 30 s → shortest rotation.
- **Q23** Venus sidereal day 243 Earth days > 224.7-day year.
- **Q27** Uranus axial tilt 82.23° → rotates almost on its side.
- **Q28** Olympus Mons 21.287 km → Mars's tallest volcano.
- **Q30** Saturn 293 confirmed moons > all other planets combined.
- **Q39** Venus has no natural satellites; Mercury likewise has none.
- **Q46** solar core 10–15 million K ≈ 15 million °C.
- **Q49/Q50** B-type stars are blue; M-type stars are red and cool.
- **Q136** Jupiter is third-brightest after the Moon and Venus → second-brightest planet.

## Categories checked

- **Solar System:** eight planets and order, inner/outer, asteroid belt, Kuiper belt, Oort cloud,
  heliosphere, AU, sunlight travel time, retrograde rotation, exoplanets.
- **Sun and Stars:** composition, fusion, core temperature, photosphere/chromosphere/corona, sunspots,
  flares, CMEs, solar wind, stellar life cycle, H-R diagram, magnitudes, binary stars, clusters.
- **Moon, Eclipses and Tides:** phases, sidereal/synodic periods, eclipses, umbra/penumbra, tides,
  spring/neap, lunar surface, Apollo 11.
- **Planets and Satellites:** moons of Mars/Jupiter/Saturn/Neptune, Galilean moons, Titan, Triton,
  density, magnetic field, orbital speed, Jovian/terrestrial/ice giants, discovery.
- **Galaxies, Universe and Cosmology:** Milky Way, Andromeda, Hubble's law, CMB, dark matter/energy,
  redshift, quasars, black holes, light-year/parsec, inflation, Big Rip, gravitational waves.
- **Space Exploration:** ISRO, Mangalyaan, Chandrayaan, Gaganyaan, Aditya-L1, NASA, Roscosmos, CNSA,
  Apollo, Sputnik, ISS, Hubble/JWST, geostationary orbit, LVM3.
- **Celestial Objects:** comets, Halley, meteors/meteoroids/meteorites, showers, asteroids, Ceres,
  Trojans, NEOs, dwarf planets, Tunguska, Chelyabinsk, Shoemaker-Levy 9.
