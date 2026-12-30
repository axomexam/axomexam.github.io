#!/usr/bin/env python3
"""Build the order-ranking explanations from the numbers in each row."""
import json
import re

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/order-ranking/question-001.json'
qs = json.load(open('/tmp/b1347.json', encoding='utf8'))
ORD = r'(\d+)(?:st|nd|rd|th)'
out = {}


def wrongs(q):
    return [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]


def put(i, fact_en, cl_en, fact_as, cl_as):
    out[str(i)] = (fact_en, cl_en, fact_as, cl_as)


for i, q in enumerate(qs):
    s, key, w = q['q']['en'], q['options'][q['correct']]['en'], wrongs(q)
    m = re.search(rf'stands {ORD} from the top in a class of (\d+)', s)
    if m:
        t, n, c = int(m.group(1)), int(m.group(2)), int(key.rstrip('stndrh')) if key[0].isdigit() else None
        c = n - t + 1
        put(i, f'From the bottom the rank is {n} − {t} + 1 = {c}, because {t - 1} students stand above him in a class of {n}.',
            'A rank of ' + ', '.join(f'{x} would need a class of {int(x.rstrip("stndrh")) + t - 1}' for x in w) + f', and none of those is {n}.',
            f'তলৰ পৰা স্থান {n} − {t} + 1 = {c}, কাৰণ {n} জনৰ শ্ৰেণীত তেওঁৰ ওপৰত {t - 1} জন আছে।',
            ', '.join(f'{x}ৰ বাবে {int(x.rstrip("stndrh")) + t - 1} জনৰ শ্ৰেণী লাগে' for x in w) + f', এটাও {n} নহয়।')
        continue
    m = re.search(rf'is {ORD} from the bottom in a line of (\d+)', s)
    if m:
        b, n = int(m.group(1)), int(m.group(2))
        c = n - b + 1
        put(i, f'From the top the position is {n} − {b} + 1 = {c}, since {b - 1} students stand below her in a line of {n}.',
            ', '.join(f'{x} from the top would leave {n - int(x.rstrip("stndrh")) + 1} from the bottom' for x in w) + f', and none of those is {b}.',
            f'ওপৰৰ পৰা স্থান {n} − {b} + 1 = {c}, কাৰণ {n} জনৰ শাৰীত তেওঁৰ তলত {b - 1} জন আছে।',
            ', '.join(f'{x} ওপৰৰ পৰা হলে তলৰ পৰা {n - int(x.rstrip("stndrh")) + 1} হব' for x in w) + f', এটাও {b} নহয়।')
        continue
    m = re.search(rf'stands {ORD} from the top and {ORD} from the bottom of a class', s)
    if m:
        t, b = int(m.group(1)), int(m.group(2))
        c = t + b - 1
        put(i, f'The class holds {t} + {b} − 1 = {c} students, because she is counted once in each rank and the person herself is counted twice.',
            ', '.join(f'a class of {x} would make the two ranks add to {int(x) + 1}' for x in w) + f', not {t + b}, where the two ranks are {t} and {b}.',
            f'শ্ৰেণীত {t} + {b} − 1 = {c} জন আছে, কাৰণ তেওঁ দুয়ো স্থানত গণা হয় আৰু নিজে দুবাৰ গণা হয়।',
            ', '.join(f'{x} জনৰ শ্ৰেণীত দুয়ো স্থানৰ যোগ {int(x) + 1} হব' for x in w) + f', {t + b} নহয়, য''ত দুয়ো স্থান {t} আৰু {b}।')
        continue
    m = re.search(rf'A is {ORD} from the left and B is {ORD} from the left', s)
    if m:
        a, b = int(m.group(1)), int(m.group(2))
        c = b - a - 1
        put(i, f'The persons between them are {b} − {a} − 1 = {c}, because the gap leaves out both A and B.',
            ', '.join(f'a gap of {x} would put B at {a + int(x) + 1} from the left' for x in w) + f', not {b}.',
            f'দুয়োৰ মাজত {b} − {a} − 1 = {c} জন, কাৰণ A আৰু B দুয়োটাক বাদ দিয়া হয়।',
            ', '.join(f'{x} জনৰ ব্যৱধান হলে B বাওঁফালৰ পৰা {a + int(x) + 1}তম হব' for x in w) + f', {b}তম নহয়।')
        continue
    m = re.search(rf'A queue has (\d+) persons\. A is {ORD} from the left end and B is {ORD} from the right end', s)
    if m:
        n, al, br = int(m.group(1)), int(m.group(2)), int(m.group(3))
        bl = n - br + 1
        c = bl - al - 1
        put(i, f'B is {n} − {br} + 1 = {bl} from the left, so the persons between A and B are {bl} − {al} − 1 = {c}.',
            ', '.join(f'a gap of {x} would put B at {al + int(x) + 1} from the left' for x in w) + f', not {bl}.',
            f'B বাওঁফালৰ পৰা {n} − {br} + 1 = {bl}তম, গতিকে মাজত {bl} − {al} − 1 = {c} জন।',
            ', '.join(f'{x} জনৰ ব্যৱধান হলে B বাওঁফালৰ পৰা {al + int(x) + 1}তম হব' for x in w) + f', {bl}তম নহয়।')
        continue
    m = re.search(r'In a row of (\d+) students', s)
    if m:
        n = int(m.group(1))
        c = (n + 1) // 2
        put(i, f'The middle of a row of {n} is ({n} + 1)/2 = {c}, and {n} is odd so one student holds it.',
            ', '.join(f'{x} would be the middle of a row of {2 * int(x.rstrip("stndrh")) - 1}' for x in w) + f', not {n}.',
            f'{n} জনৰ শাৰীৰ মাজৰ স্থান ({n} + 1)/2 = {c}, আৰু {n} অযুগ্ম হোৱাৰ বাবে এজন ছাত্ৰই সেই স্থানত থাকে।',
            ', '.join(f'{x} হৈছে {2 * int(x.rstrip("stndrh")) - 1} জনৰ শাৰীৰ মাজ' for x in w) + f', {n} জনৰ নহয়।')
        continue
    m = re.search(rf'B is {ORD} from the right\. After A and B interchange places, A becomes {ORD} from the left', s)
    if m:
        br, np = int(m.group(1)), int(m.group(2))
        c = np + br - 1
        put(i, f'A now stands where B stood, so the row holds {np} + {br} − 1 = {c} persons.',
            ', '.join(f'a row of {x} would put B at {int(x) - br + 1} from the left' for x in w) + f', not {np}.',
            f'A এ এতিয়া B ৰ স্থানত, গতিকে শাৰীত {np} + {br} − 1 = {c} জন।',
            ', '.join(f'{x} জনৰ শাৰীত B বাওঁফালৰ পৰা {int(x) - br + 1}তম হব' for x in w) + f', {np}তম নহয়।')
        continue
    m = re.search(rf'A person is {ORD} from the left end and {ORD} from the right end', s)
    if m:
        l, r = int(m.group(1)), int(m.group(2))
        c = l + r - 1
        put(i, f'The least number of persons is {l} + {r} − 1 = {c}, since the person is counted in both ranks.',
            ', '.join(f'a row of {x} would make the two counts add to {int(x) + 1}' for x in w) + f', not {l + r}, where the two counts are {l} and {r}.',
            f'কমেও {l} + {r} − 1 = {c} জন, কাৰণ ব্যক্তিজন দুয়ো স্থানত গণা হয়।',
            ', '.join(f'{x} জনৰ শাৰীত দুয়ো গণনাৰ যোগ {int(x) + 1} হব' for x in w) + f', {l + r} নহয়, য''ত দুয়ো গণনা {l} আৰু {r}।')
        continue
    m = re.search(rf'Sunil is {ORD} from the left in a line of (\d+)', s)
    if m:
        l, n = int(m.group(1)), int(m.group(2))
        c = n - l + 1
        put(i, f'From the right his position is {n} − {l} + 1 = {c}, because {l - 1} persons stand to his left in a line of {n}.',
            ', '.join(f'{x} from the right would make the line {int(x.rstrip("stndrh")) + l - 1} long' for x in w) + f', not {n}.',
            f'সোঁফালৰ পৰা স্থান {n} − {l} + 1 = {c}, কাৰণ {n} জনৰ শাৰীত তেওঁৰ বাওঁফালে {l - 1} জন আছে।',
            ', '.join(f'{x} সোঁফালৰ পৰা হলে শাৰী {int(x.rstrip("stndrh")) + l - 1} জনীয়া হব' for x in w) + f', {n} নহয়।')
        continue
    m = re.search(r'(Among 5 friends|In a test), (.+?)\. Who (?:is at position (\d+) from the top of this order|scored the (\w+ ?\w*)|is the (\w+))', s)
    if m:
        body = m.group(2)
        pairs = re.findall(r'(\w+) (?:is|scored) (\w+) than (\w+)', body)
        order = [pairs[0][0]]
        for hi, _, lo in pairs:
            if hi not in order:
                order.append(hi)
            if lo not in order:
                order.append(lo)
        order = order[:5]
        pos = {p: k + 1 for k, p in enumerate(order)}
        if m.group(3):
            k = int(m.group(3))
            q_en = f'position {k} from the top'
        elif m.group(4):
            k = 2 if m.group(4).startswith('second') else (1 if m.group(4) == 'highest' else 5)
            q_en = m.group(4)
        else:
            k = 5 if m.group(5) in ('least', 'poorest', 'shortest', 'youngest') else 1
            q_en = m.group(5)
        put(i, f'The order from the top is {" > ".join(order)}, so {q_en} is {key}.',
            ', '.join(f'{x} stands at position {pos[x]}' for x in w if x in pos) + f', so only {key} holds the asked place.',
            f'ওপৰৰ পৰা ক্ৰম {" > ".join(order)}, গতিকে {q_en} হৈছে {key}।',
            ', '.join(f'{x} ৰ স্থান {pos[x]}' for x in w if x in pos) + f', গতিকে কেৱল {key} য়ে সোধা স্থানত আছে।')
        continue
    raise SystemExit(f'row {i} not parsed: {s}')

ASQ = {'poorest': 'দৰিদ্ৰতম', 'richest': 'ধনীতম', 'heaviest': 'গধুৰতম', 'youngest': 'কনিষ্ঠ',
       'shortest': 'চুটিতম', 'tallest': 'ওখতম', 'highest': 'সৰ্বোচ্চ', 'least': 'সৰ্বনিম্ন',
       'second highest': 'দ্বিতীয় সৰ্বোচ্চ'}
for k, v in out.items():
    fa, ca = v[2], v[3]
    for en, asw in ASQ.items():
        fa = fa.replace(f'হৈছে {en}।', f'হৈছে {asw}।')
        fa = fa.replace(en, asw) if en in fa else fa
    fa = re.sub(r'position (\d+) from the top', r'ওপৰৰ পৰা \1 নম্বৰ স্থান', fa)
    ca = re.sub(r'(\d+)(?:st|nd|rd|th)', r'\1তম', ca)
    fa = re.sub(r'(\d+)(?:st|nd|rd|th)', r'\1তম', fa)
    out[k] = (v[0], v[1], fa, ca)

json.dump(out, open('audit/expl-rank-1347.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
