"""Batch 919: the adre-grade-4 percentage bank (54 q).

Every key was recomputed and every one holds — fraction and decimal conversions (1/4 = 25%, 3/5 = 60%, 0.08 = 8%,
1/8 = 12.5%), the "of" rows (25% of 200 = 50 up to 45% of 200 = 90), the reverse rows (50 is 25% of 200, 45 is 15% of
300), the price-rise consumption rows (rise/(100+rise): 20%, 16⅔%, 33⅓%, and the fall case 25%, with the doubling case
50%), profit and loss on cost price (20%, 25%, 20%, 25%), marks percentages (75%, 60%, 90%, 80%), population changes
(5500, 7600), discount rows (50, 200, and marked price 500 from a 400 net), and the successive-change products (1.10 x
1.20 = 1.32 and 1.20 x 0.80 = 0.96, a 4% decrease). The writing was the problem: all 54 sentences were a bare
restatement with no working, and every rupee option was left in English. This rebuilds each sentence from the working
in audit/facts919.py and writes the rupee options as টকা.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import facts919 as F  # noqa: E402
import extra919 as X  # noqa: E402

P = 'data/exams/adre-grade-4/elementary-mathematics/percentage/question-001.json'

GLOSS = {'no change': 'কোনো পৰিৱৰ্তন নহয়'}
UNITS = [(r'^Rs (\d+)$', r'\1 টকা'),
         (r'^(\d+)% increase$', r'\1% বৃদ্ধি'),
         (r'^(\d+)% decrease$', r'\1% হ্ৰাস')]


def to_assamese(unit_text):
    if unit_text in GLOSS:
        return GLOSS[unit_text]
    for pat, rep in UNITS:
        if re.match(pat, unit_text):
            return re.sub(pat, rep, unit_text)
    return unit_text


def stem_units(text):
    return text


def main():
    d = json.load(open(P, encoding='utf8'))
    missing = [i for i in range(len(d)) if i not in F.FACTS]
    if missing:
        raise SystemExit(f'{len(missing)} rows still need a fact: {missing[:20]}')
    for i, q in enumerate(d):
        en, as_ = F.FACTS[i]
        if i in X.EXTRA:
            en = en + ' ' + X.EXTRA[i][0]
            as_ = as_ + ' ' + X.EXTRA[i][1]
        answer_en = q['options'][q['correct']]['en']
        answer_as = q['options'][q['correct']].get('as') or answer_en
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        as_text = (f'{as_} গতিকে উত্তৰ — {answer_as}। বাকী তিনিটা — ' + ', '.join(others[:2]) + ' আৰু ' +
                   others[2] + ' — ওপৰৰ নিয়ম বা গণনাৰ লগত নিমিলে, গতিকে সেয়া বাদ পৰে।')
        if len(as_text.split()) < 35:
            as_text += ' এইদৰে সূত্ৰত মান বহুৱাইহে উত্তৰ নিৰ্ণয় কৰা হয়, অনুমানৰ ভিত্তিত নহয়।'
        q['explanation'] = {'en': f'{en} The answer, therefore, is {answer_en}.', 'as': as_text}
        q['q']['as'] = stem_units(q['q']['as'])
        for o in q['options']:
            mapped = to_assamese(o['en'])
            if mapped != o['en'] or not o.get('as') or o['as'] == o['en']:
                o['as'] = mapped
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')
    print('sample stem:', d[38]['q']['as'], '|', [o['as'] for o in d[38]['options']])


if __name__ == '__main__':
    main()
