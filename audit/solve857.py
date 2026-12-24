"""Independent re-derivation of every decision-making answer from the stem text alone."""
import json, re, sys

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/decision-making/question-001.json'
d = json.load(open(P, encoding='utf8'))

CAT = {
    'valid driving licence': ('has a valid driving licence', 'does not have a valid driving licence', 'driving licence'),
    'fluency in assamese': ('is fluent in assamese', 'is not fluent in assamese', 'fluent'),
    'diploma in computer applications': ('has a diploma in computer applications', 'does not have a diploma', 'diploma'),
    'degree in science': ('has a degree in science', 'does not have a degree', 'degree'),
    'indian citizenship': ('is an indian citizen', 'is not an indian citizen', 'citizen'),
}
NUM = {
    'age': (r'minimum age of (\d+) years', r'is (\d+) years old'),
    'marks': (r'at least (\d+) per cent marks', r'scored (\d+) per cent'),
    'height': (r'height of at least (\d+) cm', r'is (\d+) cm tall'),
    'exp': (r'(\w+) years of work experience', r'has (\d+) years of experience'),
}
WORDS = {'two': 2, 'three': 3, 'four': 4, 'five': 5}
bad = 0

for i, q in enumerate(d):
    s = q['q']['en'].lower()
    key = q['options'][q['correct']]['en']
    fails, missing = [], []

    for name, (need, fact) in NUM.items():
        mn = re.search(need, s)
        if not mn:
            continue
        want = WORDS.get(mn.group(1), None)
        want = int(mn.group(1)) if mn.group(1).isdigit() else want
        fm = re.search(fact, s)
        if not fm:
            missing.append(name)
        elif int(fm.group(1)) < want:
            fails.append(name)

    for name, (pos, neg, label) in CAT.items():
        if name not in s:
            continue
        if neg in s:
            fails.append(label)
        elif pos not in s:
            missing.append(label)

    if fails:
        decision = 'no'
    elif missing:
        decision = 'cant'
    else:
        decision = 'yes'

    got = 'yes' if key.lower().startswith('yes') else ('no' if key.lower().startswith('no') else 'cant')
    if got != decision:
        bad += 1
        print(f'MISMATCH Q{i}: solver={decision} key={key!r} fails={fails} missing={missing} :: {s[:110]}')
        continue
    # a "No" key must name the failing condition
    if decision == 'no':
        words = {'age': ['year'], 'marks': ['per cent'], 'height': ['cm'], 'exp': ['experience']}
        ok = any(w in key.lower() for f in fails for w in words.get(f, [f]))
        if not ok:
            bad += 1
            print(f'REASON Q{i}: key={key!r} does not name the failing {fails}')

print(f'{len(d)} rows decided independently, {bad} problems')
sys.exit(1 if bad else 0)
