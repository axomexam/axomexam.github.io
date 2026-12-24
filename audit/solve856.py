"""Independent re-derivation of every complex-puzzles answer from the stem text alone (all four frames)."""
import json, re, sys

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/complex-puzzles/question-001.json'
DAYS = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday']
d = json.load(open(P, encoding='utf8'))
bad = 0

for i, q in enumerate(d):
    s = q['q']['en']
    m = re.search(r'in the order ([A-Z](?:, [A-Z])+)', s)
    if m:
        o = [x.strip() for x in m.group(1).split(',')]
        if mm := re.search(r'between ([A-Z]) and ([A-Z])', s):
            ans = o[o.index(mm.group(1)) + 1]
        elif mm := re.search(r'How many .* (?:above|to the right of|after) ([A-Z])', s):
            ans = str(len(o) - o.index(mm.group(1)) - 1)
        elif mm := re.search(r'immediately (?:above|to the right of|after) ([A-Z])', s):
            ans = o[o.index(mm.group(1)) + 1]
        elif mm := re.search(r'immediately (?:below|to the left of|before) ([A-Z])', s):
            ans = o[o.index(mm.group(1)) - 1]
        elif re.search(r'second (?:floor from the top|from the right end|from the last)', s):
            ans = o[-2]
        elif re.search(r'(top floor|right end of the shelf|right end of the row|last in the race)', s):
            ans = o[-1]
        elif re.search(r'(ground floor|left end of the shelf|left end of the row|first in the race)', s):
            ans = o[0]
        else:
            print('UNPARSED', i, s); bad += 1; continue
    else:
        mp = dict(re.findall(r'([A-F])\s+(?:on|—)\s+(Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)', s))
        if mm := re.search(r'day immediately after the day ([A-F]) goes', s):
            nxt = DAYS[DAYS.index(mp[mm.group(1)]) + 1]
            ans = next(p for p in mp if mp[p] == nxt)
        elif 'latest day of the week' in s:
            ans = max(mp, key=lambda p: DAYS.index(mp[p]))
        elif mm := re.search(r'Who goes on (Monday|Tuesday|Wednesday|Thursday|Friday|Saturday)', s):
            ans = next(p for p in mp if mp[p] == mm.group(1))
        else:
            print('UNPARSED', i, s); bad += 1; continue
    key = q['options'][q['correct']]['en']
    if key != ans:
        bad += 1
        print(f'MISMATCH Q{i}: solver={ans!r} key={key!r} :: {s[:130]}')

print(f'{len(d)} rows solved independently, {bad} mismatches')
sys.exit(1 if bad else 0)
