# Batch 93 — `data/content/gk/earth-rotation-revolution-seasons.json`

## Summary

| | |
|---|---|
| Questions audited | **25** |
| Questions corrected | **12** |
| — answer / options / question text fixed | 3 |
| — explanation rewritten | 12 |
| Questions already correct (no change) | 13 |
| Questions removed | **0** |

## Answer, option and question-text fixes

| Q# | Field | Was | Now |
|---|---|---|---|
| 1 | `answer_en` | About 24 hours (23 hours 56 minutes 4 seconds) | About 24 hours |
| 1 | `answer_as` | প্ৰায় 24 ঘণ্টা (23 ঘণ্টা 56 মিনিট 4 ছেকেণ্ড) | প্ৰায় 24 ঘণ্টা |
| 3 | `answer_en` | About 365.25 days (one year) | About 365.25 days |
| 3 | `answer_as` | প্ৰায় 365.25 দিন (এটা বছৰ) | প্ৰায় 365.25 দিন |
| 12 | `answer_as` | প্ৰায় 23 ছেপ্টেম্বৰত, শৰৎ ঋতুৰ আৰম্ভণি চিহ্নিত কৰে | প্ৰায় 23 ছেপ্টেম্বৰত, শৰৎৰ আৰম্ভণি |

## Explanations rewritten

12 explanations replaced. Old text was either a tautology
(it restated the answer), too short to teach anything, or carried the same
wrong fact as a wrong answer.

| Q# | Question | Was | Now |
|---|---|---|---|
| 0 | What is the rotation of the Earth? | Rotation is the spinning of Earth on its own axis from west to east, causing day and night. | Rotation is the spin about the planet’s own axis, and it takes the Earth from west to east, which is why the Sun appears to rise … |
| 1 | How long does the Earth take to complete one rotati… | Earth takes about 24 hours (23 hours 56 minutes 4 seconds) to complete one rotation on its axi… | A solar day runs from one noon to the next, but the spin against the stars takes 23 hours 56 minutes 4 seconds, because the Earth… |
| 3 | How long does the Earth take to complete one revolu… | Earth takes about 365.25 days (one year) to complete one revolution around the Sun. | One full orbit takes 365 days and about six hours, and the leftover quarter day is why every fourth year gains an extra day. |
| 4 | What is the axial tilt of the Earth? | The Earth's axis is tilted at an angle of about 23.5 degrees from the vertical. | The axis leans about 23.5 degrees from the vertical, and that lean is what makes the Sun’s height in the sky change through the y… |
| 8 | When is the summer solstice in the Northern Hemisph… |  |  |
| 9 | When is the winter solstice in the Northern Hemisph… |  |  |
| 12 | What is the autumnal equinox? |  |  |
| 13 | What is the Earth's orbital plane called? | Earth's orbital plane is called the ecliptic plane. | The plane of Earth’s orbit is the ecliptic, and the Sun appears to travel along it through the year against the background stars. |
| 15 | What is the Circle of Illumination? |  |  |
| 16 | In which direction does the Earth rotate? | Earth rotates from west to east, which is why the Sun appears to rise in the east. | The spin runs from west to east, and that direction is why the Sun, Moon and stars all appear to move across the sky from east to… |
| 18 | Why are days longer in summer and shorter in winter? |  |  |
| 21 | What is the actual length of a solar day? | A solar day (noon to noon) is 24 hours long, while the sidereal day is about 23 hours 56 minut… | A solar day, from one noon to the next, is 24 hours on average, and it is the day we use on the clock rather than the 23 hour 56 … |

## Verification

```
python3 audit/audit_file.py data/content/gk/earth-rotation-revolution-seasons.json --check
```

Every question must pass the gate (correct answer and correct explanation
in English and Assamese) before the batch is reported as finished.
