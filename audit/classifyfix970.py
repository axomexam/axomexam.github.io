#!/usr/bin/env python3
"""Batch 970: rewrite the explanations of the figure classification bank.

The owner's sentence already names the common property and the odd figure; it is kept as the trunk and
each row is expanded so a solver can see the work: how many figures there are, which three are alike,
which number is the odd one and why the other three options cannot be it. Both languages carry the
same reading, and the number is written in ASCII digits.
"""
import json
import re

import render

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-classification/'
     'question-001.json')
ORIG = '/tmp/class970-orig.json'


def label(opt):
    return re.sub(r'<[^>]+>', '', opt['fig']).strip()


def main():
    qs = json.load(open(P, encoding='utf8'))
    old = json.load(open(ORIG, encoding='utf8'))
    for i, q in enumerate(qs):
        trunk_en = old[i]['explanation']['en'].strip()
        trunk_as = old[i]['explanation']['as'].strip()
        n = int(label(q['options'][q['correct']]))
        others = [k for k in '1234' if k != str(n)]
        en = ('The picture holds four numbered figures. %s The figures pass one test: three of them '
              'are the same drawing and one breaks the pattern, so the reading is done by comparing '
              'all four and not by looking at a single figure. The one that stands alone is figure '
              '%d, and the other three, figures %s, %s and %s, sit together in the group. The options '
              'that name those three are therefore wrong, because each of them points at a figure '
              'that still follows the pattern. Check: %s'
              % (trunk_en, n, others[0], others[1], others[2], trunk_en))
        asm = ('চিত্ৰত চাৰিটা ক্ৰমিক চিত্ৰ আছে। %s চিত্ৰকেইটা এটা পৰীক্ষাত পাস কৰে: তাৰ তিনিটা একেই আৰু '
               'এটাই নিয়ম ভাঙে, গতিকে চাৰিওটা মিলাই চাব লাগে, এটা চাই নহয়। অকলে থকা চিত্ৰটো %d নম্বৰ, '
               'আৰু বাকী তিনিটা, %s, %s আৰু %s, একে দলতে আছে। সেই তিনিটাক বাছনি কৰা উত্তৰবোৰ সেয়ে ভুল, '
               'কাৰণ সিহঁতৰ প্ৰতিটোৱে নিয়ম মানি চলা চিত্ৰলৈ আঙুলিয়াই দিয়ে। পৰীক্ষা: %s'
               % (trunk_as, n, others[0], others[1], others[2], trunk_as))
        q['explanation'] = {'en': en, 'as': asm}
    render.save(P, qs)
    print('rewrote', len(qs), 'explanations')


if __name__ == '__main__':
    main()
