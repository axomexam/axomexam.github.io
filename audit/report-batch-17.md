# Batch 17 — `data/content/gk/assam-act-east-border-trade.json`

## Summary

| | |
|---|---|
| Questions audited | **35** |
| Questions corrected | **9** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 7 |
| Questions already correct (no change) | 26 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 4 | `correct` | 2 | 0 |
| 4 | `answer_en` | Bangladesh shares the longest international border with Assam (about 263 km). | Bhutan |
| 4 | `answer_as` | বাংলাদেশে অসমৰ সৈতে দীর্ঘতম আন্তঃৰাষ্ট্ৰীয় সীমান্ত (প্ৰায় 263 কিলোমিটাৰ) ভাগ বনায়। | ভূটান |
| 5 | `answer_en` | Districts like Baksa, Udalguri, Kokrajhar, Chirang and Sivasagar (in part) share borders with Bhutan. | Baksa, Udalguri, Kokrajhar and Chirang |
| 5 | `answer_as` | বাক্সা, ওদালগুৰি, কোকৰাঝাৰ, চিৰাং আৰু (আংশিকভাৱে) শিৱসাগৰৰ দৰে জিলাই ভূটানৰ সৈতে সীমান্ত ভাগ বনায়। | বাক্সা, ওদালগুৰি, কোকৰাঝাৰ আৰু চিৰাং |
| 31 | `question_en` | Which tea-based product is a major export of Assam to China and Russia? | Which tea types of Assam are major exports to Russia and the Middle East? |
| 31 | `question_as` | চীন আৰু ৰাছিয়ালৈ অসমৰ পৰা ৰপ্তানি হোৱা চাহ-ভিত্তিক প্ৰধান সামগ্ৰী কোনটো? | অসমৰ কোনবোৰ চাহ প্ৰকাৰ ৰাছিয়া আৰু মধ্য প্ৰাচ্যলৈ প্ৰধান ৰপ্তানি? |

## Explanations rewritten

7 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | Which policy was renamed as 'Act East Policy' in 20… | The 'Look East Policy' launched in 1991 was renamed the 'Act East Policy' in 2014. | The Look East Policy was launched in 1991 by the Narasimha Rao government, and it was renamed the Act East Policy in 2014. |
| 4 | Which neighbouring country shares the longest inter… | Bangladesh shares the longest international border with Assam, about 263 km. | Assam's border with Bhutan runs 267 km, a little longer than its 262 km border with Bangladesh, so Bhutan is the longer of the tw… |
| 6 | Which is the major border trade point between Assam… | Karimganj (Sutarkandi) and Dhubri are the major border trade points between Assam and Banglade… | Sutarkandi in Karimganj and Dhubri are the two main land trade points with Bangladesh, and Sutarkandi has the busiest land custom… |
| 16 | Which river-based trade route links Assam to Bangla… | Under the India-Bangladesh Protocol on Inland Water Transit, the Brahmaputra (NW-2) links Assa… | Under the India-Bangladesh Protocol on Inland Water Transit, the Brahmaputra and its channels carry cargo to Bangladesh through N… |
| 20 | Which government body promotes export from Assam? | The Directorate of Industries and Commerce, the FIEO and the Ministry of DoNER work to promote… | The Directorate of Industries and Commerce, FIEO and the Ministry of DoNER run export promotion for Assam, along with the state's… |
| 21 | Which is the major export product of Assam to South… | Tea is the leading export product of Assam to Southeast Asian and global markets. | Tea is the leading export of Assam, and the state supplies orthodox and CTC grades to Southeast Asia, Russia and the wider world … |
| 22 | Which Indian city is considered the 'Gateway to the… | Guwahati, the largest city of the North East, is known as the 'Gateway to the North East' for … | Guwahati, the largest city of the North East, is called the Gateway to the North East because road, rail and air routes to the re… |

## Verification

```
python3 audit/audit_file.py data/content/gk/assam-act-east-border-trade.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
