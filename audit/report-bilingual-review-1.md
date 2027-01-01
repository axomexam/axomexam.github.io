# Batch bilingual-review-1 — `data/content/gk/revolt-of-1857.json`

## Summary

| | |
|---|---|
| Questions audited | **70** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 68 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 57 | `question_en` | Who was the leader of the revolt in Bareilly? | Who organised the initial defence of the British Residency at Lucknow during the uprising of 1857? |
| 57 | `question_as` | বৰেলীতে বিদ্ৰোহেৰ নেতা কোন আছিল? | 1857 চনৰ বিদ্ৰোহৰ সময়ত লক্ষ্ণৌৰ ব্ৰিটিছ ৰেছিডেন্সিৰ প্ৰাৰম্ভিক প্ৰতিৰক্ষাৰ ব্যৱস্থা কোনে কৰিছিল? |
| 57 | `answer_en` | Khan Bahadur Khan. | Henry Lawrence |
| 57 | `answer_as` | খান বাহাদুৰ খান। | হেনৰী লৰেন্স |
| 57 | `options_en` | Liaqat Ali / Khan Bahadur Khan / Maulvi Ahmadullah Shah / Kunwar Singh | Henry Havelock / Henry Lawrence / Colin Campbell / Hugh Rose |
| 57 | `options_as` | লিয়াকত আলী / খান বাহাদুৰ খান / মৌলভী আহমদুল্লা শ্বাহ / কুঁৱৰ সিং | হেনৰী হেভলক / হেনৰী লৰেন্স / কলিন কেম্পবেল / হিউ ৰোজ |
| 65 | `question_en` | What was the result of the Revolt of 1857? | Which British officer commanded the force that relieved the besieged house at Arrah in Bihar in August 1857? |
| 65 | `question_as` | 1857 চনৰ বিদ্ৰোহেৰ ফলাফল কি আছিল? | 1857 চনৰ আগষ্টত বিহাৰৰ আৰাত অৱৰুদ্ধ ঘৰটোৰ লোকসকলক উদ্ধাৰ কৰা বাহিনীৰ নেতৃত্ব কোনজন ব্ৰিটিছ বিষয়াই দিছিল? |
| 65 | `answer_en` | The rule of the East India Company ended and India came under the direct rule of the British Crown. | Vincent Eyre |
| 65 | `answer_as` | ইস্ট ইন্ডিয়া কোম্পানীৰ শাসন শেষ হৈ ভাৰত ব্ৰিটিশ ৰাজশাসনাধীনে আহিছিল। | ভিনচেণ্ট আয়াৰ |
| 65 | `options_en` | India became independent / The rule of the East India Company ended and India came under the direct rule of t… | Colin Campbell / Vincent Eyre / Hugh Rose / Henry Lawrence |
| 65 | `options_as` | ভাৰত স্বাধীন হৈছিল / ইষ্ট ইণ্ডিয়া কোম্পানীৰ শাসন অন্ত হৈ ভাৰত পোনপটীয়াকৈ ব্ৰিটিছ মুকুটৰ শাসনলৈ আহিছিল / মোগ… | কলিন কেম্পবেল / ভিনচেণ্ট আয়াৰ / হিউ ৰোজ / হেনৰী লৰেন্স |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 57 | Who organised the initial defence of the British Re… | Khan Bahadur Khan raised Bareilly and the Rohilkhand country, and he kept a court that issued … | Henry Lawrence prepared the Residency for a siege and was mortally wounded early in the fighting. Henry Havelock helped a relief … |
| 65 | Which British officer commanded the force that reli… | The result of the Revolt of 1857 was that the Company's rule ended and India came under the di… | Vincent Eyre led a small column to Arrah and broke the siege. A relief column approaches from outside, while a garrison defends t… |

## Verification

```
python3 audit/audit_file.py data/content/gk/revolt-of-1857.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
