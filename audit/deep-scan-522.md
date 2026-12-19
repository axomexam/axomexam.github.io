# Deep scan, batch 522 — time, speed and distance (42 questions)

Every answer was recomputed from the speed, time and distance formulas; the key
was never the starting point.

## Blocks

- Q1-Q2 speed from distance and time.
- Q3-Q4 unit conversion.
- Q5-Q6 time from distance and speed.
- Q7-Q8 distance from speed and time.
- Q9-Q10 train crossing a pole.
- Q11-Q12 train crossing a platform or bridge.
- Q13-Q14 two trains, opposite directions.
- Q15-Q16 two trains, same direction.
- Q17-Q18 train and man.
- Q19-Q23 average speed.
- Q24-Q25 ratio of times.
- Q26-Q28 late/early distance.
- Q29-Q30 meeting point and time.
- Q31-Q32, Q37, Q39 distance, time and speed with minutes.
- Q33 time saved.
- Q34-Q36 speed, platform and train length.
- Q38 unit conversion.
- Q40 two equal trains.
- Q41 meeting point from B.
- Q42 late/early distance.

## Findings

- Keys: **42/42 correct**.
- **Six rule-A leaks**: Q26-Q29 and Q42 had a distance answer matching a speed;
  Q35 had the train length equal to the platform answer.
- **Format** rewritten to canonical `json.dumps(indent=2)`.
- **Positions**: A10 B10 C11 D11, run 1 — unchanged.

## Final

- Gate: **PASS 42/0**; crosscheck **A0 C0 E0 F0**.
- Removal: **42→42, 84→84**.
- Quotes **48/48**; coverage missing=[] extra=[].
- Fresh recomputation **42/42**; blind **42/42** (seed 522).
- `deep_check.py` assumes list options and raises `KeyError: 'a'`; the arithmetic
  scan above is the deep check.
