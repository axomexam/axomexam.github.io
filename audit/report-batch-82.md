# Batch 82 — `data/content/gk/demographics-hdi-census-india.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **20** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 20 |
| Questions already correct (no change) | 15 |
| Questions removed | **0** |

## Explanations rewritten

20 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | What was the total population of India as per the C… | The total population of India as per Census 2011 was 121.08 crore, often rounded to about 121 … | Census 2011 counted 1,210,854,977 people, which is 121.08 crore, and it made India the second most populous country at the time. |
| 2 | In which year was the first census of independent I… | The first census of independent India was conducted in 1951. | The first census of independent India was held in 1951, and it covered the whole country except Jammu and Kashmir in part. |
| 4 | What is the term for the number of females per 1000… | The number of females per 1000 males in a population is called the sex ratio. | The sex ratio counts females for every thousand males, so 943 means 943 women for each 1000 men in the population. |
| 5 | As per Census 2011, what was the sex ratio of India? | As per Census 2011, the sex ratio of India was 943 females per 1000 males. | Census 2011 put the sex ratio at 943, an improvement from 933 in 2001, and Kerala led while Haryana trailed. |
| 6 | What was the literacy rate of India as per Census 2… | The overall literacy rate of India as per Census 2011 was 74.04 percent. | The literacy rate in 2011 was 74.04 per cent, up from 64.83 in 2001, with male literacy at 82.14 and female at 65.46. |
| 7 | Which state has the highest literacy rate in India … | Kerala has the highest literacy rate of about 94 percent as per Census 2011. | Kerala had the highest literacy at about 94 per cent, and Lakshadweep and Mizoram followed close behind. |
| 9 | What is the term for the ratio of dependents (child… | The ratio of dependents, children and the aged, to the working-age population is called the de… | The dependency ratio compares the young and the old with the working-age group, and a high figure means fewer earners per depende… |
| 12 | Which organization publishes the Human Development … | The United Nations Development Programme, UNDP, publishes the annual Human Development Report. | The UNDP publishes the Human Development Report, and it has done so every year since 1990 with a ranked HDI. |
| 14 | Health in the HDI is measured by which indicator? | Health in the HDI is measured by life expectancy at birth. | Health enters the HDI through life expectancy at birth, which stands in for how long and how healthy a life the country delivers. |
| 15 | Education in the HDI is measured by which indicator… | Education in the HDI is measured by mean years of schooling and expected years of schooling. | Education uses two figures, the mean years of schooling for adults and the expected years for a child starting school now. |
| 17 | As per the latest UNDP Human Development Report, In… | India falls in the medium human development category as per the recent UNDP Human Development … | India sits in the medium human development band, with an HDI of about 0.685, below the high and very high bands. |
| 18 | Which country topped the UNDP Human Development Ind… | Switzerland has topped the UNDP Human Development Index in several recent reports. | Switzerland has held the top HDI rank for several recent reports, with Norway and Iceland close behind it. |
| 19 | The HDI value ranges between which two numbers? | The HDI value ranges between 0 and 1. | The HDI runs from 0 to 1, and no country has ever reached either end, since the scale is built from the best and worst observed v… |
| 20 | Which of the following statements is TRUE about Ind… | India has a young population with a large proportion in the working-age group, giving it a dem… | India’s age structure is young, with about two thirds of the people of working age, and that is the base of the demographic divid… |
| 22 | The Census 2021 in India was postponed primarily du… | The Census 2021 in India was postponed primarily due to the COVID-19 pandemic. | Census 2021 was pushed back because of the COVID-19 pandemic, and the exercise has been rescheduled rather than cancelled. |
| 23 | What is the term for the difference between the bir… | The difference between the birth rate and the death rate of a population is called the natural… | Natural growth is births minus deaths, and it leaves out the effect of people moving in or out of the country. |
| 25 | As per Census 2011, which state has the highest pop… | Uttar Pradesh has the highest population among Indian states as per Census 2011. | Uttar Pradesh had the largest population in 2011 at about 199.8 million, ahead of Maharashtra and Bihar. |
| 27 | What is the national average population density of … | The national average population density of India as per Census 2011 was 382 persons per square… | The national density in 2011 was 382 persons per square kilometre, up from 325 in 2001, with Bihar the densest state. |
| 28 | The population of India is projected to surpass whi… | India surpassed China to become the world's most populous nation in 2023. | India passed China as the most populous country in 2023, according to the United Nations population estimates. |
| 34 | What is the full form of UNDP? | UNDP stands for the United Nations Development Programme, which publishes the Human Developmen… | UNDP stands for the United Nations Development Programme, and it runs the HDI, the SDG work and the country offices. |

## Verification

```
python3 audit/audit_file.py data/content/gk/demographics-hdi-census-india.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
