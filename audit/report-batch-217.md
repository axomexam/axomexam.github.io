# Batch 217 — `data/content/gk/timezones-standard-time-calculation.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **25** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 25 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Explanations rewritten

25 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | What is a time zone? | A time zone is a region of the Earth where the same standard time is used, generally based on … | Clocks inside one zone agree for legal and commercial convenience, and zones follow country borders rather than strict meridians;… |
| 1 | How many time zones exist around the world? | Ideally there are 24 time zones, 360 degrees divided by 15 degrees, but in practice there are … | The 24 nominal zones come from 360 degrees divided by 15, but the list of UTC offsets runs to about 40 rows because several count… |
| 2 | What is the standard meridian of India? | India's standard meridian is 82.5 degrees East, which passes through Mirzapur in Uttar Pradesh. | The reference longitude of IST is 82°30'E, passing near Vindhyachal in Mirzapur district of Uttar Pradesh, roughly the middle of … |
| 3 | What is Indian Standard Time (IST)? | Indian Standard Time is UTC+5:30, the time used uniformly across India. | IST runs at UTC+5:30 and appears as Asia/Kolkata in the IANA database; the half-hour offset is why Indian clocks never sit on a w… |
| 4 | What is UTC? | UTC, Coordinated Universal Time, is the primary global time standard, roughly equivalent to GM… | UTC is the global standard kept by an ensemble of atomic clocks, and every offset is written against it, while GMT survives as th… |
| 5 | Why is India's standard meridian 82.5°E? | India's standard meridian is 82.5 degrees East because it was chosen so that a single time zon… | One meridian near the centre of the country keeps a single clock for all of India, and the IST article sets that against the two-… |
| 6 | How do you calculate time difference between two pl… | To calculate the time difference between two places, divide the difference in longitude by 15;… | The Earth turns 360 degrees in 24 hours, so 15 degrees of longitude equals one hour of time and one degree equals four minutes. |
| 7 | If it is 12 noon at Greenwich (0°), what is the loc… | If it is 12 noon at Greenwich, the local time at 15 degrees East is 1:00 PM, because it is eas… | Each 15 degrees east adds an hour, so 15°E is one hour ahead of Greenwich and shows 1:00 PM while London shows noon. |
| 8 | How is time calculated for a place east of the Prim… | For places east of the Prime Meridian, add the time difference to the GMT or UTC to get local … | The Sun rises in the east, so places east of the prime meridian reach noon earlier and the longitude difference is added to GMT t… |
| 9 | How is time calculated for a place west of the Prim… | For places west of the Prime Meridian, subtract the time difference from the GMT or UTC to get… | West of the prime meridian the Sun arrives later, so the clock falls behind Greenwich and the longitude hours are subtracted from… |
| 10 | What is the formula to find longitude from time dif… | To find longitude from time difference, multiply the time difference in hours by 15 degrees. | Longitude and time move together at 15 degrees per hour, so multiplying the hours by 15 gives the degrees and dividing the degree… |
| 11 | What is daylight saving time (DST)? | Daylight Saving Time is the practice of advancing clocks by one hour during summer months to e… | Clocks go forward in spring and back in autumn so that evening daylight lasts longer; most of Europe and North America do it, whi… |
| 12 | Does India observe daylight saving time? | India does not observe daylight saving time; it uses IST, UTC+5:30, all year round. | The IST article records 'dst use: none' and says India does not observe daylight saving time or other seasonal adjustments, so th… |
| 13 | What is Greenwich Mean Time (GMT)? | Greenwich Mean Time is the mean solar time at the Prime Meridian, 0 degree longitude, at Green… | Greenwich Mean Time is the mean solar time on the 0-degree meridian at the Royal Observatory, and it was the world's civil time s… |
| 14 | What is the difference between GMT and UTC? | GMT is based on the Earth's rotation and is an astronomical time, while UTC is an atomic time … | GMT follows the irregular rotation of the Earth, which is why atomic clocks took over; UTC is kept by an ensemble of atomic clock… |
| 15 | Which country spans the most time zones? | France spans the most time zones, about 12, including its overseas territories, while Russia s… | France keeps 12 zones across its overseas territories, from UTC-10 in the Gambier Islands to UTC+12 in Wallis and Futuna, one mor… |
| 16 | What is the standard time of the USA (EST)? | Eastern Standard Time of the USA is UTC-5, and Eastern Daylight Time is UTC-4. | The Eastern zone runs five hours behind UTC in winter and four in summer, because daylight saving moves the clocks forward by an … |
| 17 | What is the time in India when it is 12 noon GMT? | When it is 12 noon GMT, it is 5:30 PM in India, since IST is GMT plus 5:30. | India's offset is +5:30, so noon at Greenwich becomes half past five in the evening in Delhi; the gap holds all year because Indi… |
| 18 | What is a local mean time? | Local mean time is the average solar time at a specific longitude, based on the position of th… | Local mean time averages the uneven apparent solar day at one meridian, which is why every town kept its own clock before railway… |
| 19 | Which line of longitude is used for the Internation… | The International Date Line is based on the 180 degrees longitude line. | The line runs roughly along the 180th meridian through the Pacific and bends around island groups so that no country is cut in tw… |
| 20 | What happens to the date when crossing the Internat… | Crossing the International Date Line from east to west, you add one day, moving forward in dat… | Crossing the International Date Line westbound adds a day to the calendar and crossing it eastbound takes one away, moving the tr… |
| 21 | If a place is at 45°E and Greenwich is at 0°, what … | If a place is at 45 degrees East and Greenwich is at 0 degrees, when it is 12 noon at Greenwic… | The difference of 45 degrees is three hours at 15 degrees an hour, and because the place is east the local clock runs three hours… |
| 22 | What is China's standard time? | China uses a single standard time zone, Beijing Time, which is UTC+8. | The country spans five geographical zones but runs a single clock at UTC+8, which the Time in China article calls the largest sov… |
| 23 | Why does Japan use UTC+9? | Japan uses UTC+9 because Japan Standard Time is determined by the 135-degree East meridian, wh… | Japan fixed 135°E as its standard meridian by imperial ordinance from 1 January 1888, and 135 divided by 15 gives the nine hours … |
| 24 | What is the problem with the International Date Lin… | The problem with the International Date Line is that adjacent places on either side of the lin… | The line is a cartographic convention rather than a treaty, so countries have moved it for convenience; Kiribati is wrapped by a … |

## Verification

```
python3 audit/audit_file.py data/content/gk/timezones-standard-time-calculation.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
