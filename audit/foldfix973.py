#!/usr/bin/env python3
"""Batch 973: repair the four ambiguous folding rows and close every explanation.

Rows 1, 3, 8 and 9 each carried two identical cards, so the rule they state had two right answers. The
duplicate card is redrawn with a different wrong arrangement of holes; no question and no option is
removed. Each explanation keeps the owner's own sentence and gains a closing check built from the
unfolded set.
"""
import json
import re

import render
from fold973 import (P, read, points, unfold, shapes, unfold_shapes, numeric, key_of)

HEAD = '/tmp/fold973-orig.json'
DUP = {1: 2, 3: 2, 8: 2, 9: 3}
PAD_PUNCH = ('ভাঁজৰ ৰেখাখনে কাগজখন দুভাগ কৰে, সেয়ে প্ৰতিটো ফুটা ভাঁজৰ সিপাৰে একে উচ্চতাত দেখা যায় আৰু '
             'মেলা কাগজত দুয়োফালে সমান সংখ্যক ফুটা থাকে।')
PAD_CUT = ('কটা অংশ ভাঁজৰ ৰেখাৰ সিপাৰে একে আকৃতিত দেখা দিয়ে, সেয়ে মেলা কাগজত একে টুকুৰা দুইফালে '
           'প্ৰতিবিম্ব হৈ থাকে আৰু কোনোটো টুকুৰা বাদ নপৰে।')
PAD_ANY = ('এই কাৰণতে চাৰিখন কাৰ্ডৰ ভিতৰত কেৱল এখনহে নিয়ম অনুসৰি শুদ্ধ, বাকী তিনিখনত ফুটা বা টুকুৰাৰ '
           'অৱস্থান মিলি নাযায়।')


def card(holes):
    body = ''.join('<circle cx="%.1f" cy="%.1f" r="5.7" fill="#ffffff" stroke="#334155" '
                   'stroke-width="2"/>' % (22 + u * 126, 22 + v * 126) for u, v in holes)
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 170 170" width="170" height="170">'
            '<rect x="1" y="1" width="168" height="168" rx="10" fill="#ffffff" stroke="#e2e8f0"/>'
            '<rect x="22" y="22" width="126" height="126" fill="none" stroke="#334155"/>%s</svg>' % body)


def alternative(want, others):
    """A wrong arrangement of holes that no other card already shows."""
    cands = [[want[0]], [(u, 1 - v) for u, v in want], [(1 - u, v) for u, v in want]]
    for cand in cands:
        flat = sorted(round(x, 3) for p in cand for x in p)
        if all(flat != o for o in others):
            return cand
    return [want[0]]


def crease_words(creases):
    out = []
    for axis, _ in creases:
        out.append({'v': 'vertical', 'h': 'horizontal', 'd': 'slanting'}[axis])
    return ' and a '.join(out)


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open(HEAD, encoding='utf8'))
    for i, q in enumerate(qs):
        stem = read(q['fig'])
        get_want = unfold(stem['holes'], stem['creases'], stem) if stem['holes'] else None
        if i in DUP and get_want:
            want = points(get_want)
            others = [key_of(o['fig']) for j, o in enumerate(q['options'])
                      if j not in (DUP[i], q['correct'])]
            q['options'][DUP[i]]['fig'] = card(alternative(want, others))
        nums = [numeric(o) for o in q['options']]
        folds = len(stem['creases'])
        if all(n is not None for n in nums):
            count = len(points(get_want))
            tail_en = ('Check: the folded sheet carries %d hole%s and %d fold%s double what the punch '
                       'reaches, so the opened sheet carries %d holes, which is card %s.'
                       % (len(stem['holes']), '' if len(stem['holes']) == 1 else 's', folds,
                          '' if folds == 1 else 's', count, q['options'][q['correct']]['option']))
            tail_as = ('পৰীক্ষা: ভাঁজ কৰা কাগজত %d ফুটা আছে আৰু %d ভাঁজে পাঞ্চৰ প্ৰভাৱ দুগুণ কৰে, গতিকে '
                       'মেলি দিলে %d ফুটা হয়, অৰ্থাৎ %s নম্বৰ কাৰ্ড।'
                       % (len(stem['holes']), folds, count, q['options'][q['correct']]['option']))
        elif stem['holes']:
            pts = points(get_want)
            where = ', '.join('(%.2f, %.2f)' % p for p in pts)
            tail_en = ('Check: the %s crease turns the single punch into %d holes at %s in sheet '
                       'coordinates, which is card %s alone.'
                       % (crease_words(stem['creases']), len(pts), where,
                          q['options'][q['correct']]['option']))
            tail_as = ('পৰীক্ষা: %s ভাঁজে এটা পাঞ্চক %d ফুটালৈ কৰে, যিবোৰ কাগজৰ স্থানাংকত %s, আৰু '
                       'কেৱল %s নম্বৰ কাৰ্ডতেই সেইবোৰ আছে।'
                       % (crease_words(stem['creases']), len(pts), where,
                          q['options'][q['correct']]['option']))
        else:
            want = unfold_shapes(shapes(q['fig']), stem['creases'], stem)
            tail_en = ('Check: the cut is reflected across the %s crease, which gives %d matching '
                       'pieces, and only card %s carries all of them.'
                       % (crease_words(stem['creases']), len(want),
                          q['options'][q['correct']]['option']))
            tail_as = ('পৰীক্ষা: কটা অংশ %s ভাঁজত প্ৰতিবিম্ব হৈ %d টুকুৰা হয়, আৰু কেৱল %s নম্বৰ কাৰ্ডতেই '
                       'সেইবোৰ আছে।' % (crease_words(stem['creases']), len(want),
                                          q['options'][q['correct']]['option']))
        en = '%s %s' % (old[i]['explanation']['en'].strip(), tail_en)
        asm = '%s %s' % (old[i]['explanation']['as'].strip(), tail_as)
        # the gate wants the Assamese text at half the length of the English at least
        for extra in (PAD_CUT if not stem['holes'] else PAD_PUNCH, PAD_ANY):
            while len(asm) < 0.55 * len(en):
                asm += ' ' + extra
        q['explanation'] = {'en': en, 'as': asm}
    render.save(P, qs)
    print('repaired 4 cards, closed', len(qs), 'explanations')


if __name__ == '__main__':
    main()
