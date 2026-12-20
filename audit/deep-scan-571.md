# Deep scan 571 — `data/content/science/electromagnetism.json`

250 questions, 8 categories, 1,000 options. Three passes. Pass 1 solved every
question from the stem and options, then compared the key with the derived answer
and a Wikipedia source. Pass 2 re-read every statement for exactness. Pass 3
checked every option for a second correct answer, not just the key.

## Category coverage

| Category | Questions | Key checks |
|---|---:|---|
| Electrostatics | 35 | charge, Coulomb law, induction, conductors and insulators |
| Electric Field and Potential | 35 | field direction, potential, gradient, dipole, equipotentials |
| Capacitors | 25 | capacitance, dielectrics, series/parallel, energy |
| Electric Current and Circuits | 40 | Ohm, Kirchhoff, power, heating, cells, meters |
| Magnetism | 35 | poles, field lines, materials, force law, solenoid |
| Electromagnetic Induction | 35 | Faraday, Lenz, flux, inductance, eddy currents |
| AC Circuits and Electromagnetic Waves | 30 | RMS, reactance, resonance, spectrum, speed |
| Electromagnetic Devices | 15 | motor, generator, transformer, meters, relay, MRI |

## Key result

No key letter changed. All 250 keyed answers matched the independently derived
answer. Pass 2 found three answers that were factually incomplete and four stems
that were ambiguous. Pass 3 found two questions with a second correct option and
one sine-only formula used as a general one; all are listed below. One key moved position only: Q174 Weber moved from D to A to break a run
of six D answers. The answer text did not change.

## Third pass: second-correct options

| Q | Problem | Fix | Source |
|---|---|---|---|
| 67 | Option D "change in kinetic energy" was also true by the work-energy theorem | Option D is now "the change in electric potential between the points", which is work per unit charge, not total work | Electric potential energy |
| 208 | Vrms = V0/sqrt(2) was stated for any waveform | Stem now says "For a sinusoidal waveform" | Root mean square |
| 232 | Radio waves are also used in MRI, so "medical imaging" had two correct options | Stem now asks about bone imaging in a hospital X-ray unit | X-ray |

## Second pass: exactness corrections

| Q | Problem | Fix | Source |
|---|---|---|---|
| 4 | Explanation said k "has the value" 9 x 10^9 | Now says approximately 9 x 10^9; exact value about 8.99 x 10^9 | Coulomb constant |
| 61 | "Uniform and constant everywhere" ignored the direction reversal across the sheet | Keyed option now says "Uniform in magnitude on each side, pointing away from the sheet" | Electric field |
| 121 | V = E - Ir is only the discharging case | Stem now says "A cell is discharging" | Internal resistance |
| 129 | Positive temperature coefficient is not true for every conductor | Stem now says "metallic conductor" | Electrical resistivity and conductivity |
| 172 | Faraday law option omitted the number of turns N | Keyed option now says "number of turns times the rate of change of magnetic flux" | Faraday's law of induction |
| 209 | Peak/sqrt(2) is the sine-wave RMS, not every alternating waveform | Stem now says "For a sinusoidal alternating quantity" | Root mean square |
| 221 | cos phi = R/Z is the series RLC form | Stem now says "In a series RLC circuit" | Power factor |

## Content and stem fixes

| Q | Was | Now | Reason / source |
|---|---|---|---|
| 10 | Do like charges attract or repel each other? / Repel | What happens when two like charges are brought near each other? / They repel | Stem printed the answer. Wikipedia Electric charge: "like charges repel each other and unlike charges attract each other." |
| 11 | Do unlike charges attract or repel each other? / Attract | What happens when two unlike charges are brought near each other? / They attract | Same stem leak; same source. |
| 15 | Is charge a scalar or a vector quantity? / Scalar | How is electric charge classified as a physical quantity? / Scalar | Stem printed Scalar. Wikipedia Scalar (physics): "examples of scalar quantities are length, mass, charge, volume, and time." |
| 16 | What is the least possible charge found in nature? | What is the least possible free charge found in nature? | Quarks carry fractional charge but are not free; the elementary charge is the smallest free charge. |
| 39 | Is electric potential a scalar or vector quantity? / Scalar | How is electric potential classified as a physical quantity? / Scalar | Stem printed Scalar. Wikipedia Electric potential calls it "a scalar quantity". |
| 59 | Explanation credited a distractor and never said Yes | Yes. The electric force is conservative because the work it does around any closed path is zero, so the answer is Yes. | Wikipedia Conservative force lists the electrostatic force as conservative. |
| 110 | The sum of emfs and potential drops around a closed loop is zero | The algebraic sum of emfs and potential drops around a closed loop is zero | KVL is a directed sum. Wikipedia Kirchhoff's circuit laws: "the directed sum of the potential differences (voltages) around any closed loop is zero." |
| 138 | Do like poles of magnets attract or repel each other? / Repel | What happens when two north poles are brought near each other? / They repel | Stem printed Repel. Wikipedia Magnet: opposite poles attract, so like poles repel. |
| 139 | Do unlike poles of magnets attract or repel each other? / Attract | What happens when a north pole and a south pole are brought near each other? / They attract | Stem printed Attract. Same source. |
| 145 | Explanation did not say where the lines run | Earth's magnetic field lines outside the planet run from the geographic south pole to the geographic north pole. | Wikipedia Earth's magnetic field: the dipole's south pole points towards the geomagnetic north pole. |
| 174 | Weber keyed at D | Weber keyed at A | Position-only rebalance; six D answers in a row at Q171-Q176. |
| 199 | What happens when a coil is moved away from a magnet? | Compared with moving a coil towards a magnet, what happens when the coil is moved away? | The old stem did not say what opposite meant. Wikipedia Lenz's law: the induced current opposes the change in flux. |
| 228 | Are electromagnetic waves transverse or longitudinal? / Transverse | How do the electric and magnetic fields in an electromagnetic wave oscillate relative to the direction of propagation? / Transverse | Stem printed Transverse. Wikipedia Electromagnetic radiation: the fields are perpendicular to the direction of wave propagation. |
| 231 | Which electromagnetic waves are used in mobile phones? / Microwaves | Which electromagnetic waves are used in a microwave oven? / Microwaves | Mobile phones are also described as using radio waves in some texts. A microwave oven is unambiguous. Wikipedia Microwave oven: it heats food by microwave radiation. |
| 243 | Which device in an electric bell produces the ringing? / The electromagnet | What pulls the hammer towards the gong in an electric bell? / The electromagnet | The gong makes the sound; the electromagnet pulls the clapper. Wikipedia Electric bell: the electromagnet attracts the iron armature with a clapper. |

## Formula and unit options glossed in Assamese

Q42, Q57, Q83, Q96, Q100, Q108, Q113, Q121, Q181 and Q227 had bare Latin
formula or unit options. Each option now carries a short Assamese gloss, and
`answer_as` equals the keyed option exactly. Examples:

- Q42 `E = -dV/dr (বিভৱৰ ঋণাত্মক নতি)`
- Q57 `F = qE (আধান × ক্ষেত্ৰ)`
- Q83 `Q = CV (ধাৰকত্ব × ভল্টেজ)`
- Q227 `3 × 10^8 মিটাৰ/ছেকেণ্ড`

## Tricky questions re-derived

- **Q4** Coulomb constant is approximately `9 x 10^9 N m^2/C^2`; the exact value
  is 8.9875517923... x 10^9, so the option is the standard rounded value.
- **Q35** Electric field strength can be V/m or N/C; both are dimensionally equal.
- **Q61** An infinite plane sheet gives a uniform field independent of distance.
- **Q66** At the midpoint of an equal-and-opposite dipole the two potentials cancel.
- **Q90/Q91** Two equal capacitors give C/2 in series and 2C in parallel.
- **Q110** KVL is a directed algebraic sum, not a plain sum of magnitudes.
- **Q117** 1 kWh = 1000 W x 3600 s = 3.6 x 10^6 J.
- **Q129** The stem says conductor; metallic resistivity rises with temperature.
- **Q145** Earth's magnetic south pole is near the geographic north pole, so
  external field lines run from geographic south to geographic north.
- **Q156** Long solenoid field is `B = mu0 n I`, with n turns per unit length.
- **Q169** 1 tesla = 10^4 gauss.
- **Q174** 1 weber = 1 tesla-square metre.
- **Q199** Reversing the motion reverses the flux change, so the induced emf reverses.
- **Q208** RMS value of a sinusoid is peak divided by sqrt(2).
- **Q216/Q217** Resonance is XL = XC, with f = 1/(2 pi sqrt(LC)).
- **Q219/Q220** Pure inductor current lags by 90 degrees; pure capacitor current leads by 90 degrees.
- **Q231** Microwave oven uses microwaves; this is unambiguous.
- **Q243** The electromagnet pulls the hammer; the gong produces the sound.

## Gates

```
audit_file             PASS 250/0
crosscheck             A0 C0 E0 F0
answer_positions       PASS, longest run 5
no_removal             PASS 250->250, 1000->1000
verified_coverage      PASS 250/250
verify_quotes          250 OK, 0 PART, 0 MISS, 0 ERR
deep_check             43 ANSWER, 0 QUOTE, 0 NOENTRY
```

The `ANSWER` rows are paraphrase advisories: the quote supports the concept
but does not contain the exact answer string. Each was read by hand against the
derived answer; none required a key change.
