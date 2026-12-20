# Batch 579 — `data/content/science/modern-physics.json`

## Summary

| | |
|---|---|
| Questions audited | **250** |
| Questions corrected | **2** |
| — answer / options / question text fixed | 2 |
| — explanation rewritten | 2 |
| Questions already correct (no change) | 248 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 38 | `question_en` | What is the wavelength range of X-rays? | What is the approximate full wavelength range of X-rays? |
| 38 | `question_as` | এক্স-ৰশ্মিৰ তৰংগদৈৰ্ঘ্যৰ পৰিসৰ কিমান? | এক্স-ৰেৰ প্ৰায় সম্পূৰ্ণ তৰংগদৈৰ্ঘ্যৰ পৰিসৰ কি? |
| 159 | `question_en` | What happens to the mass of a body as its speed approaches the speed of light? | What happens to the relativistic mass of a body as its speed approaches the speed of light? |
| 159 | `question_as` | বস্তুৰ বেগ পোহৰৰ বেগলৈ পোছ গলে তাৰ ভৰৰ কি হয়? | শৰীৰৰ বেগ পোহৰৰ বেগৰ ওচৰ চাপিলে ইয়াৰ আপেক্ষিক ভৰৰ কি হয়? |
| 159 | `answer_en` | Its mass increases | Its relativistic mass increases |
| 159 | `answer_as` | ইয়াৰ ভৰ বৃদ্ধি পায় | ইয়াৰ আপেক্ষিক ভৰ বাঢ়ে |
| 159 | `options_en` | Its mass increases / Its mass decreases / Its mass remains the same / Its mass becomes zero | Its relativistic mass increases / Its mass decreases / Its mass remains the same / Its mass becomes zero |
| 159 | `options_as` | ইয়াৰ ভৰ বৃদ্ধি পায় / ইয়াৰ ভৰ হ্ৰাস পায় / ইয়াৰ ভৰ একে থাকে / ইয়াৰ ভৰ শূন্য হয় | ইয়াৰ আপেক্ষিক ভৰ বাঢ়ে / ইয়াৰ ভৰ হ্ৰাস পায় / ইয়াৰ ভৰ একে থাকে / ইয়াৰ ভৰ শূন্য হয় |

## Explanations rewritten

2 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 38 | What is the approximate full wavelength range of X-… | X-rays have wavelengths in the range of about 0.01 nm to 10 nm. About 0.01 nm to 10 nm is the … | X-rays span roughly 0.01 nm to 10 nm; shorter wavelengths are gamma rays and longer ones are ultraviolet, so this is the full X-r… |
| 159 | What happens to the relativistic mass of a body as … | As the speed of a body approaches the speed of light, its mass increases according to relativi… | Relativistic mass rises with speed because the Lorentz factor grows, while the invariant rest mass stays the same. |

## Verification

```
python3 audit/audit_file.py data/content/science/modern-physics.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
