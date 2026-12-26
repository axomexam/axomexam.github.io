#!/usr/bin/env python3
"""Batch 972: close every explanation of the mirror and water image bank with its check.

The owner's own explanation already states the reversal and says where the other cards stand, so it is
kept whole and only the closing check is added: which card is the reversal, and what the other three
actually are. Nothing is re-stated twice.
"""
import json
import re

import render
from mirror972 import P, matrix, mul, MIRROR, WATER

HEAD = '/tmp/mirror972-orig.json'
TURN = (-1.0, 0.0, 0.0, -1.0)
RULES = json.load(open('audit/mirror972-rules.json', encoding='utf8'))


def what(m, base):
    if m == base:
        return ('an unchanged copy', 'অপৰিৱৰ্তিত প্ৰতিলিপি')
    if m == tuple(round(x, 6) for x in mul(MIRROR, base)):
        return ('the left-right mirror', 'বাওঁ-সোঁ প্ৰতিবিম্ব')
    if m == tuple(round(x, 6) for x in mul(WATER, base)):
        return ('the top-bottom water image', 'ওপৰ-তল পানী-প্ৰতিবিম্ব')
    if m == tuple(round(x, 6) for x in mul(TURN, base)):
        return ('a half turn', 'আধা ঘূৰণ')
    return ('a turned copy', 'ঘূৰোৱা প্ৰতিলিপি')


# Rows 20 and 36 were duplicates of rows 16 and 32: same shape, same four cards, same text. The stem is
# redrawn with an extra step so each row carries its own figure; the cards are transforms of the stem,
# so every key keeps its place and stays verifiable.
REDRAW = {
    20: '79.5,110.5 79.5,74.1 115.9,74.1 115.9,46.8 150.025,46.8 150.025,19.5 170.5,19.5 192.0,19.5 '
        '192.0,8.0',
    36: '66.0,110.5 66.0,82.0 96.0,82.0 96.0,58.0 126.0,58.0 126.0,34.0 156.0,34.0 156.0,14.0 '
        '176.0,14.0',
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open(HEAD, encoding='utf8'))
    for i, q in enumerate(qs):
        base = matrix(q['fig'])
        mats = [matrix(o['fig']) for o in q['options']]
        kind = RULES[str(i)]
        name_en = 'the left-right mirror' if kind == 'mirror' else 'the top-bottom water image'
        name_as = 'বাওঁ-সোঁ প্ৰতিবিম্ব' if kind == 'mirror' else 'ওপৰ-তল পানী-প্ৰতিবিম্ব'
        key = q['correct']
        wrong = [(what(mats[j], base), q['options'][j]['option']) for j in range(4) if j != key]
        if i in REDRAW:
            q['fig'] = re.sub(r'<polyline points="[^"]*"',
                              '<polyline points="%s"' % REDRAW[i], q['fig'])
        en = old[i]['explanation']['en'].strip()
        asm = old[i]['explanation']['as'].strip()
        q['explanation'] = {
            'en': ('%s Check: card %s is %s, while %s is %s, %s is %s and %s is %s, so card %s is the '
                   'only one carrying the reversal.'
                   % (en, q['options'][key]['option'], name_en, wrong[0][1], wrong[0][0][0],
                      wrong[1][1], wrong[1][0][0], wrong[2][1], wrong[2][0][0],
                      q['options'][key]['option'])),
            'as': ('%s পৰীক্ষা: %s নম্বৰ কাৰ্ডটোৱেই %s, আনহাতে %s নম্বৰ %s, %s নম্বৰ %s আৰু %s নম্বৰ %s, '
                   'গতিকে ওলোটা কৰা কাৰ্ডটো কেৱল %s।'
                   % (asm, q['options'][key]['option'], name_as, wrong[0][1], wrong[0][0][1],
                      wrong[1][1], wrong[1][0][1], wrong[2][1], wrong[2][0][1],
                      q['options'][key]['option'])),
        }
    render.save(P, qs)
    print('closed', len(qs), 'explanations')


if __name__ == '__main__':
    main()
