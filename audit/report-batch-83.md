# Batch 83 — `data/content/gk/demography-population-density-literacy-assam.json`

## Summary

| | |
|---|---|
| Questions audited | **26** |
| Questions corrected | **24** |
| — answer / options / question text fixed | 0 |
| — explanation rewritten | 24 |
| Questions already correct (no change) | 2 |
| Questions removed | **0** |

## Explanations rewritten

24 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | What is the population of Assam as per the 2011 Cen… | The population of Assam as per the 2011 Census is about 3.12 crore, that is 31,205,576. | Census 2011 counted 31,205,576 people in Assam, which is about 3.12 crore and 2.58 per cent of the country. |
| 1 | What is the population density of Assam as per the … | The population density of Assam as per the 2011 Census is 398 persons per square kilometre. | Assam has 398 persons per square kilometre, well above the national 382, because most of its people live on the narrow Brahmaputr… |
| 2 | What is the literacy rate of Assam as per the 2011 … | The literacy rate of Assam as per the 2011 Census is 72.19 percent. | The literacy rate of Assam in 2011 was 72.19 per cent, a little below the national 74.04, up from 63.25 in 2001. |
| 3 | What is the male literacy rate of Assam? | The male literacy rate of Assam is 77.85 percent. | Male literacy stood at 77.85 per cent, so men were ahead of the state average by about five points. |
| 4 | What is the female literacy rate of Assam? | The female literacy rate of Assam is 66.27 percent. | The female literacy rate was 66.27 per cent, about eleven points behind the men, which is the gap the state literacy missions tar… |
| 5 | What is the sex ratio of Assam as per the 2011 Cens… | The sex ratio of Assam as per the 2011 Census is 958 females per 1000 males. | The sex ratio of Assam was 958 females per 1000 males in 2011, above the national 943, and it has been falling slowly. |
| 6 | What is the child sex ratio of Assam? | The child sex ratio of Assam is 962 females per 1000 males. | The child sex ratio was 962, which is higher than the overall ratio because female foeticide is less common in the state. |
| 7 | What is the decadal growth rate of the population o… | The decadal growth rate of the population of Assam, 2001-2011, is 16.93 percent. | Assam grew by 16.93 per cent between 2001 and 2011, a little slower than the national 17.70 per cent. |
| 8 | Which is the most populous district of Assam? | Nagaon district is the most populous district of Assam. | Nagaon was the most populous district in 2011 with about 28.26 lakh people, ahead of Dhubri and Sonitpur. |
| 9 | Which is the least populous district of Assam? | Dima Hasao, earlier called North Cachar Hills, is the least populous district of Assam. | Dima Hasao, once called North Cachar Hills, had the smallest population at about 2.14 lakh, since most of it is forested hill. |
| 10 | Which district has the highest population density o… | Kamrup (Metropolitan) district, which includes Guwahati city, has the highest population densi… | Kamrup Metropolitan had the highest density because Guwahati sits inside it, and the city pulls in people from the whole region. |
| 11 | Which district has the lowest population density of… | Dima Hasao district has the lowest population density of Assam. | Dima Hasao had the lowest density at about 44 persons per square kilometre, because its terrain is hill and forest. |
| 12 | Which district has the highest literacy rate in Ass… | Kamrup (Metropolitan) district has the highest literacy rate in Assam. | Kamrup Metropolitan also led literacy at about 91 per cent, since the city has the colleges and the schools. |
| 13 | Which district has the lowest literacy rate in Assa… | Dhubri district has the lowest literacy rate in Assam. | Dhubri had the lowest literacy at about 59 per cent, and it is the district the state literacy drives focus on. |
| 14 | What is the urban population percentage of Assam? | The urban population percentage of Assam is about 14.07 percent of the total population. | The urban population was only 14.07 per cent of Assam, well below the national 31.16 per cent, so the state remains overwhelmingl… |
| 15 | What is the rural population percentage of Assam? | The rural population percentage of Assam is about 85.93 percent of the total population. | The rural population was 85.93 per cent of the state, which is why agriculture still employs most of the workforce. |
| 16 | What is the rank of Assam in terms of population am… | Assam ranks about 14th in terms of population among Indian states. | Assam stood at about the 14th position among states by population in 2011, between Jharkhand and Uttarakhand. |
| 17 | What is the total number of districts in Assam? | As of the recent reorganisation, Assam has 35 districts, with new districts created after 2011. | Assam has 35 districts, and the number has changed several times since 2011 as new districts were carved out. |
| 18 | Which is the largest district of Assam by area? | Karbi Anglong, before its division into East and West, was the largest district of Assam by ar… | Karbi Anglong was the largest district by area before it was split into East and West Karbi Anglong. |
| 19 | Which is the smallest district of Assam by area? | Kamrup (Metropolitan) district is the smallest district of Assam by area. | Kamrup Metropolitan is the smallest district by area, since it is essentially the city of Guwahati and its edge. |
| 21 | What is the population of Guwahati city (as per the… | The population of Guwahati city as per the 2011 Census is about 9.57 lakh. | Guwahati had about 9.57 lakh people in 2011, and the wider metropolitan area was well above a million. |
| 23 | What is the share of Scheduled Tribes in the popula… | The share of Scheduled Tribes in the population of Assam is about 12.4 percent of the total po… | Scheduled Tribes make up about 12.4 per cent of the population, with the Bodo, Mising, Karbi and Dimasa among the largest groups. |
| 24 | What is the share of Scheduled Castes in the popula… | The share of Scheduled Castes in the population of Assam is about 7.1 percent of the total pop… | Scheduled Castes are about 7.1 per cent of the population, and the community is concentrated in the districts along the Brahmaput… |
| 25 | Which census year is the latest completed census in… | The 2011 Census is the latest completed census in Assam. | The 2011 Census is the latest completed one, since the 2021 round was postponed and has not yet been held. |

## Verification

```
python3 audit/audit_file.py data/content/gk/demography-population-density-literacy-assam.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
