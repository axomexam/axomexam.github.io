# Batch 128 — `data/content/gk/latitudes-longitudes-equator-idl.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **15** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 15 |
| Questions already correct (no change) | 10 |
| Questions removed | **0** |

## Explanations rewritten

15 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | What are latitudes? | Latitudes are imaginary horizontal lines running east-west that measure distance north or sout… | Latitudes are drawn as circles parallel to the Equator, and each one is measured in degrees north or south of that line, so the v… |
| 2 | What is the Equator? | The Equator is the imaginary line at 0° latitude that divides the Earth into the Northern and … | The Equator circles the earth at zero degrees latitude, and it divides the planet into the northern and southern hemispheres and … |
| 4 | What is the range of latitude values? | Latitude ranges from 0° at the Equator to 90° North and 90° South at the poles. | Latitude runs from 0 degrees at the Equator to 90 degrees at each pole, so a place is named by its value and the hemisphere, as 2… |
| 5 | What is the range of longitude values? | Longitude ranges from 0° at the Prime Meridian to 180° east and 180° west. | Longitude runs from 0 degrees at the Prime Meridian to 180 degrees east or west, and the 180 degree line is where the Internation… |
| 6 | What is the standard latitude of the Tropic of Canc… | The Tropic of Cancer is located at 23.5° North latitude. | The Tropic of Cancer lies at 23.5 degrees north, the farthest north the sun stands overhead at noon, which happens at the June so… |
| 7 | What is the standard latitude of the Tropic of Capr… | The Tropic of Capricorn is located at 23.5° South latitude. | The Tropic of Capricorn lies at 23.5 degrees south, the farthest south the sun stands overhead, which happens at the December sol… |
| 8 | What is the latitude of the Arctic Circle? | The Arctic Circle is located at 66.5° North latitude. | The Arctic Circle stands at 66.5 degrees north, and beyond it the sun stays above the horizon for a full day in summer and below … |
| 9 | What is the latitude of the Antarctic Circle? | The Antarctic Circle is located at 66.5° South latitude. | The Antarctic Circle stands at 66.5 degrees south, the mirror of the Arctic Circle, and it marks the northern edge of the region … |
| 16 | What is the relation between longitudes and time? | The Earth rotates 360° in 24 hours, so each 15° of longitude corresponds to one hour of time d… | The earth turns 360 degrees in 24 hours, so 15 degrees of longitude pass under the sun in one hour, and each degree is worth four… |
| 17 | How many degrees does the Earth rotate in one hour? | The Earth rotates 15° in one hour (360° divided by 24 hours). | The earth completes one turn of 360 degrees in 24 hours, and 360 divided by 24 gives 15 degrees for each hour of rotation. |
| 19 | Which city is located near the Prime Meridian? | Greenwich in London, England is located near the Prime Meridian. | Greenwich, on the south bank of the Thames in London, is where the Prime Meridian is marked, and the old royal observatory there … |
| 21 | How many longitudes are there in total? | There are 360 longitudes in total — 180 east and 180 west, including the 0° and 180° lines. | There are 360 lines of longitude, counted as 180 east and 180 west from the Prime Meridian, and the two halves meet at the 180 de… |
| 22 | How many latitudes are there? | There are 181 latitudes when counted by whole degrees — 90 north, 90 south and the Equator. | There are 181 whole degree lines of latitude, from 90 south through the Equator to 90 north, and each one is a full circle or a p… |
| 23 | Which country does the Equator pass through in Sout… | In South America, the Equator passes through Ecuador, Colombia and Brazil. | In South America the Equator crosses Ecuador, Colombia and Brazil, and Ecuador takes its name from the line because the country s… |
| 24 | What is the length of the equator? | The circumference of the Earth at the Equator is about 40,075 km. | The Equator is about 40,075 kilometres long, the widest circle of the earth, which is why it is longer than a meridian that runs … |

## Verification

```
python3 audit/audit_file.py data/content/gk/latitudes-longitudes-equator-idl.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
