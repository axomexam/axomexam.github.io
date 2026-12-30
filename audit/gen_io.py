#!/usr/bin/env python3
"""Build explanations for the input-output bank from the machine each row states."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/input-output/question-001.json'
import sys
qs = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/b1352w.json', encoding='utf8'))


def seq_of(items, asc=True):
    a = list(items)
    out = []
    for k in range(len(a)):
        pick = (min if asc else max)(a[k:])
        j = a.index(pick, k)
        a[k], a[j] = a[j], a[k]
        out.append(list(a))
    return out


def split(text, word):
    return [x.strip() for x in text.split(',')] if word else text.split()


out = {}
for i, q in enumerate(qs):
    en = q['q']['en']
    word = 'word-arrangement' in en
    asc = True if word else ('ascending' in en)
    inp = re.search(r'Input:\s*(.+?)\.\s', en).group(1).strip()
    items = split(inp, word)
    seq = seq_of(items, asc=asc)
    joiner = ', ' if word else ' '
    key = q['options'][q['correct']]['en']
    wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    order_word = 'alphabetical' if word else ('ascending' if asc else 'descending')
    order_as = 'বৰ্ণানুক্ৰম' if word else ('সৰুৰ পৰা ডাঙলৈ' if asc else 'ডাঙৰৰ পৰা সৰুলৈ')
    unit = 'word' if word else 'number'

    if 'how many steps' in en:
        label, label_as = 'the step count', 'ধাপৰ সংখ্যা'
        fact = (f'The input {inp} has {len(items)} {unit}s, which need {len(items) - 1} placements, because the last {unit} '
                f'falls into place by itself, so the arrangement is complete in {len(items) - 1} steps.')
        fact_as = (f'দিয়া {inp} ত {len(items)} টা {("শব্দ" if word else "সংখ্যা")} আছে, সজাবলৈ {len(items) - 1} টা স্থাপন লাগে, '
                   f'কাৰণ শেষটো নিজে ঠাইত পৰে, গতিকে {len(items) - 1} ধাপত সজা হয়।')
        why, why_as = [], []
        for w in wrongs:
            n = int(w)
            if n > len(items) - 1:
                why.append(f'{w} counts the last {unit}, which needs no step')
                why_as.append(f'{w} এ শেষ {("শব্দ" if word else "সংখ্যা")}টোকো ধৰে, যাৰ বাবে ধাপ নালাগে')
            else:
                why.append(f'{w} stops before the last placement, leaving two {unit}s out of order')
                why_as.append(f'{w} এ শেষ স্থাপনৰ আগতে ৰয়, দুটা {("শব্দ" if word else "সংখ্যা")} অসজোৱাকৈ থাকে')
    else:
        if 'final step' in en:
            label, label_as = 'the final step', 'শেষ ধাপ'
            fact = f'The final step is the full {order_word} order, {key}.'
            fact_as = f'শেষ ধাপত গোটেই শাৰীটো {order_as} ক্ৰমত, {key}।'
        else:
            k = int(re.search(r'Step (\d)', en).group(1))
            label, label_as = f'step {k}', f'{k} নম্বৰ ধাপ'
            placed = seq[k - 1][:k]
            fact = (f'Step {k} has put {joiner.join(str(x) for x in placed)} in the first {k} place'
                    f'{"s" if k > 1 else ""} and leaves the rest as they were, so step {k} reads {key}.')
            fact_as = (f'{k} নম্বৰ ধাপত {joiner.join(str(x) for x in placed)} প্ৰথম {k} টা স্থানত ৰাখি বাকীবোৰ আগৰ দৰে ৰয়, '
                       f'গতিকে {k} নম্বৰ ধাপ {key}।')
        why, why_as = [], []
        for w in wrongs:
            wi, ki = split(w, word), split(key, word)
            if len(wi) != len(ki):
                why.append(f'{w} does not even carry {len(ki)} {unit}s')
                why_as.append(f'{w} ত {len(ki)} টা {("শব্দ" if word else "সংখ্যা")}ও নাই')
                continue
            spot = next((p for p in range(len(ki)) if wi[p] != ki[p]), 0)
            why.append(f'{w} has {wi[spot]} at place {spot + 1}, where {ki[spot]} belongs')
            why_as.append(f'{w} ত {spot + 1} নম্বৰ স্থানত {wi[spot]} আছে, যত {ki[spot]} থকা উচিত')
    out[str(i)] = (fact, f'For the input {inp} at {label}, ' + '; '.join(why) + '.',
                   fact_as, f'ইনপুট {inp} ৰ {label_as} ৰ বাবে, ' + ', '.join(why_as) + '।')

json.dump(out, open('audit/expl-io-1352.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
for i in ('0', '21', '25', '36', '16'):
    print(i, '|', out[i][0])
    print('   ', out[i][1])
    print('   AS:', out[i][2])
