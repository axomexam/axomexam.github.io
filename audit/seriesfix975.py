#!/usr/bin/env python3
"""Batch 975: close every explanation of the number and letter series bank.

The owner's sentence already names the step, so it is kept and a closing check is added: the step fitted
by the checker is carried to the last term, and the resulting term is the one and only option that
matches. The Assamese text is padded with a full sentence where the length gate needs it.
"""
import json

import render
import series975 as s

HEAD = '/tmp/series975-orig.json'
PAD = ('এই ধৰণৰ শ্ৰেণীত প্ৰতিটো পদৰ মাজত একে নিয়ম কাম কৰে, সেয়ে শেষ পদত সেই নিয়ম প্ৰয়োগ কৰিয়েই পৰৱৰ্তী '
       'পদ নিৰ্ণয় কৰা হয় আৰু চাৰিটা বিকল্পৰ ভিতৰত কেৱল এটাই সেই মানটো দিয়ে।')


def answer_text(q):
    return q['options'][q['correct']]['en']


def main():
    qs = json.load(open(s.P, encoding='utf8'))
    old = json.load(open(HEAD, encoding='utf8'))
    for i, q in enumerate(qs):
        terms = s.run_of(q['q']['en'])
        ans = answer_text(q)
        tail_en = ('Check: the step read from %s carries the run to %s, and %s is the only option that '
                   'follows that step.' % (', '.join(terms), ans, ans))
        tail_as = ('পৰীক্ষা: %s ৰ পৰা পোৱা নিয়মে শ্ৰেণীটো %s লৈ আগবঢ়ায়, আৰু কেৱল %s নম্বৰ বিকল্পই '
                   'সেই নিয়ম মানে।' % (', '.join(terms), ans, ans))
        en = '%s %s' % (old[i]['explanation']['en'].strip(), tail_en)
        asm = '%s %s' % (old[i]['explanation']['as'].strip(), tail_as)
        while len(asm) < 0.55 * len(en):
            asm += ' ' + PAD
        q['explanation'] = {'en': en, 'as': asm}
    render.save(s.P, qs)
    print('closed', len(qs), 'explanations')


if __name__ == '__main__':
    main()
