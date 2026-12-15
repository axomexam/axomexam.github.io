# Batch 31 — `data/content/articles/computer.json`

## Summary

| | |
|---|---|
| Questions audited | **16** |
| Questions corrected | **5** |
| — answer / options / question text fixed | 5 |
| — explanation rewritten | 0 |
| Questions already correct (no change) | 11 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `answer_en` | The history of computing devices is very old. The Abacus was the first calculating device, invented in China … | The history of computing devices is very old. The Abacus was the first calculating device, and it is still us… |
| 1 | `answer_as` | গণনা যন্ত্ৰৰ ইতিহাস বহু পুৰণি। Abacus আছিল প্ৰথম গণনা যন্ত্ৰ, খ্ৰীষ্টপূৰ্ব 3000 চনৰ আশে-পাশে চীনত আৱিষ্কাৰ হৈ… | গণনা যন্ত্ৰৰ ইতিহাস বহু পুৰণি। Abacus আছিল প্ৰথম গণনা যন্ত্ৰ, আৰু আজিও ই ব্যৱহৃত হয়: চুমেৰীয় এবাকাছ খ্ৰীষ্ট… |
| 2 | `answer_en` | Input devices are the hardware parts used to enter data and instructions into the computer. The keyboard is t… | Input devices are the hardware parts used to enter data and instructions into the computer. The keyboard is t… |
| 2 | `answer_as` | ইনপুট ডিভাইচ হৈছে কম্পিউটাৰত তথ্য আৰু নিৰ্দেশনা সুমুৱাবলৈ ব্যৱহৃত হাৰ্ডৱেৰ অংশ। কীব'ৰ্ড আটাইতকৈ সাধাৰণ ইনপুট … | ইনপুট ডিভাইচ হৈছে কম্পিউটাৰত তথ্য আৰু নিৰ্দেশনা সুমুৱাবলৈ ব্যৱহৃত হাৰ্ডৱেৰ অংশ। কীব'ৰ্ড আটাইতকৈ সাধাৰণ ইনপুট … |
| 3 | `answer_en` | Output devices are the hardware parts that show or give the processed result to the user. The monitor, also c… | Output devices are the hardware parts that show or give the processed result to the user. The monitor, also c… |
| 3 | `answer_as` | আউটপুট ডিভাইচ হৈছে কম্পিউটাৰৰ সেই হাৰ্ডৱেৰ অংশ, যি প্ৰক্ৰিয়াকৃত ফলাফল ব্যৱহাৰকাৰীক দেখুৱায় বা দিয়ে। মনিটৰ,… | আউটপুট ডিভাইচ হৈছে কম্পিউটাৰৰ সেই হাৰ্ডৱেৰ অংশ, যি প্ৰক্ৰিয়াকৃত ফলাফল ব্যৱহাৰকাৰীক দেখুৱায় বা দিয়ে। মনিটৰ,… |
| 12 | `answer_en` | Computer security means protecting the computer system and data from harm, theft and unauthorised access. A c… | Computer security means protecting the computer system and data from harm, theft and unauthorised access. A c… |
| 12 | `answer_as` | কম্পিউটাৰ সুৰক্ষা মানে ক্ষতি, চুৰি আৰু অনুজ্ঞাবিহীন প্ৰৱেশৰ পৰা কম্পিউটাৰ চিষ্টেম আৰু তথ্য ৰক্ষা কৰা। কম্পিউট… | কম্পিউটাৰ সুৰক্ষা মানে ক্ষতি, চুৰি আৰু অনুজ্ঞাবিহীন প্ৰৱেশৰ পৰা কম্পিউটাৰ চিষ্টেম আৰু তথ্য ৰক্ষা কৰা। কম্পিউট… |
| 14 | `answer_en` | Abbreviations are a very important part of computer awareness questions. CPU stands for Central Processing Un… | Abbreviations are a very important part of computer awareness questions. CPU stands for Central Processing Un… |
| 14 | `answer_as` | সংক্ষিপ্ত ৰূপসমূহ কম্পিউটাৰ জ্ঞান প্ৰশ্নৰ অতি গুৰুত্বপূৰ্ণ অংশ। CPU য়ে Central Processing Unit বুজায়। RAM হ… | সংক্ষিপ্ত ৰূপসমূহ কম্পিউটাৰ জ্ঞান প্ৰশ্নৰ অতি গুৰুত্বপূৰ্ণ অংশ। CPU য়ে Central Processing Unit বুজায়। RAM হ… |

## Verification

```
python3 audit/audit_file.py data/content/articles/computer.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
