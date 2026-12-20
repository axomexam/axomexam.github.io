# Batch 589 — `data/exams/assam-police-si/general-knowledge-science-current-affairs/indian-world-geography/question-001.json`

## Summary

| | |
|---|---|
| Questions audited | **8** |
| Questions corrected | **8** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 8 |
| Questions already correct (no change) | 0 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 2 | `question_en` | How many National Parks are there in Assam at present? | How many National Parks are there in Assam as of 2024? |
| 2 | `question_as` | বৰ্তমান অসমত কিমানখন ৰাষ্ট্ৰীয় উদ্যান আছে? | 2024 চনলৈকে অসমত কিমানখন ৰাষ্ট্ৰীয় উদ্যান আছে? |
| 5 | `question_en` | Which is the largest north-bank tributary of the Brahmaputra in Assam? | Which is the largest tributary of the Brahmaputra in Assam? |
| 5 | `question_as` | অসমত ব্ৰহ্মপুত্ৰৰ উত্তৰ পাৰৰ আটাইতকৈ ডাঙৰ উপনদী কোনখন? | অসমত ব্ৰহ্মপুত্ৰৰ আটাইতকৈ ডাঙৰ উপনদী কোনখন? |
| 7 | `options_en` | Ganga / Godavari / Brahmaputra / Indus | Ganges / Godavari / Brahmaputra / Indus |

## Explanations rewritten

8 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which is the highest mountain peak in the world? | Mount Everest is the highest mountain peak in the world. | Mount Everest rises 8,849 m in the Himalayas and is ranked first among Earth's mountains, so the answer is Mount Everest. |
| 1 | In which year was Kaziranga declared a National Par… | Kaziranga was declared a National Park in 1974. | Kaziranga was declared a national park on 11 February 1974, after serving as a reserve forest, so the answer is 1974. |
| 2 | How many National Parks are there in Assam as of 20… | Assam currently has 7 National Parks. | Assam has seven national parks, including Kaziranga, Manas, Nameri and Orang, as listed by the state forest department, so the an… |
| 3 | Which planet is closest to the Sun? | Mercury is the planet closest to the Sun. | Mercury orbits nearest to the Sun and completes one revolution in about 88 Earth days, so the answer is Mercury. |
| 4 | The Brahmaputra is known by which name in Tibet? | In Tibet the Brahmaputra is known as the Yarlung Tsangpo. | The Brahmaputra is called Yarlung Tsangpo in Tibet, Dihang in Arunachal Pradesh and Jamuna in Bangladesh, so the answer is Yarlun… |
| 5 | Which is the largest tributary of the Brahmaputra i… | The Subansiri is the largest north-bank tributary of the Brahmaputra. | The Subansiri is the largest tributary of the Brahmaputra, contributing 7.92% of its total flow, so the answer is Subansiri. |
| 6 | Which is the only hill station of Assam? | Haflong is the only hill station of Assam. | Haflong, the headquarters of Dima Hasao district, is the only hill station in Assam, so the answer is Haflong. |
| 7 | Which is the longest river in India? | The Ganga is the longest river flowing within India. | The Ganges is India's longest river; the Godavari is second and the Brahmaputra flows through Tibet and Bangladesh, so the answer… |

## Verification

```
python3 audit/audit_file.py data/exams/assam-police-si/general-knowledge-science-current-affairs/indian-world-geography/question-001.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
