# Batch 122 — `data/content/gk/inflation-price-indices-cpi-wpi.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **14** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 13 |
| Questions already correct (no change) | 21 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 14 | `question_en` | Which of the following is an example of hyperinflation? | Which of the following correctly describes hyperinflation? |
| 14 | `question_as` | তলৰ কোনটো অতি-মূল্যস্ফীতি (hyperinflation)ৰ উদাহৰণ? | তলৰ কোনটোৱে অতি মুদ্ৰাস্ফীতিৰ সঠিক বৰ্ণনা দিয়ে? |
| 30 | `question_en` | Which of the following is NOT a type of inflation based on rate? | Which type of inflation is a slow rise in prices of up to about three percent a year? |
| 30 | `question_as` | হাৰৰ ওপৰত ভিত্তি কৰি তলৰ কোনটো মূল্যস্ফীতিৰ ধৰণ নহয়? | কোন ধৰণৰ মুদ্ৰাস্ফীতিত মূল্য বছৰি প্ৰায় তিনি শতাংশলৈকে লাহে লাহে বাঢ়ে? |
| 30 | `correct` | 3 | 0 |
| 30 | `answer_en` | Creeping, walking, running and galloping/hyperinflation are types based on rate; 'structural inflation' is no… | Creeping inflation |
| 30 | `answer_as` | লহীয়া (creeping), চলন্ত (walking), দৌৰা (running) আৰু গলপিং/অতি-মূল্যস্ফীতি হাৰৰ ভিত্তিত শ্ৰেণীবদ্ধ; 'গাঁথনি… | লাহৰী মুদ্ৰাস্ফীতি |
| 30 | `options_en` | Creeping inflation / Walking inflation / Galloping inflation / Structural inflation | Creeping inflation / Galloping inflation / Hyperinflation / Structural inflation |
| 30 | `options_as` | লেটি মুদ্ৰাস্ফীতি / চলন্ত মুদ্ৰাস্ফীতি / দ্ৰুতগামী মুদ্ৰাস্ফীতি / গঠনগত মুদ্ৰাস্ফীতি | লাহৰী মুদ্ৰাস্ফীতি / দৌৰন্ত মুদ্ৰাস্ফীতি / অতি মুদ্ৰাস্ফীতি / গাঁথনিগত মুদ্ৰাস্ফীতি |

## Explanations rewritten

13 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 2 | Which is the current base year for the Consumer Pri… | The current base year for the Consumer Price Index in India is 2012. | The Consumer Price Index in India runs on the 2012 base year, which replaced the older 2010 series for the combined rural and urb… |
| 3 | What is the base year for the Wholesale Price Index… | The base year for the Wholesale Price Index in India is 2011-12. | The Wholesale Price Index uses 2011-12 as its base year, and the series is revised from time to time by the Office of the Economi… |
| 10 | Which committee recommended the adoption of flexibl… | The committee headed by Urjit Patel recommended the adoption of flexible inflation targeting i… | The Urjit Patel committee reported in 2014 in favour of flexible inflation targeting, and its recommendation led to the 2016 law … |
| 13 | What is 'core inflation'? | Core inflation is the measure of inflation excluding volatile items like food and fuel prices. | Core inflation leaves out food and fuel, because their prices swing with the monsoon and the world market, so it shows the underl… |
| 16 | What is the term for a continuous fall in the gener… | A continuous fall in the general price level is known as deflation. | Deflation is a sustained fall in the general price level, and it usually comes with falling demand, so shops cut prices and buyer… |
| 17 | A reduction in the rate of inflation over a period … | A reduction in the rate of inflation over a period of time is known as disinflation. | Disinflation means prices still rise but more slowly than before, so the rate of inflation falls while the price level itself doe… |
| 21 | Which index does not include services in its basket? | The Wholesale Price Index, WPI, does not include services in its basket of goods. | The Wholesale Price Index covers goods only, so services such as transport, education and health stay out of its basket, which is… |
| 22 | A sustained increase in the general price level in … | A sustained increase in the general price level in an economy is called inflation. | Inflation is a sustained rise in the general price level, which means each rupee buys less than before, so the same basket of goo… |
| 24 | Which of the following is a measure of 'cost-push i… | A rise in the price of crude oil or raw materials is a cause of cost-push inflation, as it rai… | A jump in crude oil or raw material prices raises the cost of making goods, so firms pass the cost on and the result is cost-push… |
| 26 | Who is the ex-officio chairperson of the Monetary P… | The Governor of the Reserve Bank of India is the ex-officio chairperson of the Monetary Policy… | The RBI Governor chairs the Monetary Policy Committee as an ex-officio chairperson, and the Governor has a casting vote if the si… |
| 30 | Which type of inflation is a slow rise in prices of… | Creeping, walking, running and galloping or hyperinflation are types based on rate, while stru… | Creeping inflation is the mildest class on the rate scale, a slow rise of up to about three percent a year, while galloping and h… |
| 31 | Which item has the highest weight in India's CPI (C… | Food and beverages have the highest weight in India's combined CPI basket. | Food and beverages carry the highest weight in the combined CPI, close to forty six percent, so a change in food prices moves the… |
| 34 | The RBI's monetary policy committee meets how many … | The Monetary Policy Committee typically meets at least four times a year to decide the policy … | The Monetary Policy Committee must meet at least four times a year, that is once a quarter, and it publishes its decision after e… |

## Verification

```
python3 audit/audit_file.py data/content/gk/inflation-price-indices-cpi-wpi.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
