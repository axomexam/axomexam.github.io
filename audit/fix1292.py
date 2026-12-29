#!/usr/bin/env python3
"""Batch 1292, cause and effect: rebuild all 80 explanations.

Every key was read against its own option set and stood: rows 0 to 59 are thirty
pairs written twice, once in cause order and once reversed, so each pair holds the
two mirrored answers; rows 60 to 69 hold two effects of one cause; rows 70 to 79
hold two unrelated events. The work of the batch is the explanation, which was an
Assamese stub of the English on 60 rows and a stem repeat on 30.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1292
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/cause-effect/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

EN_PAIR = ('Statement {c} is the cause and statement {e} is its effect, because {r}. '
           'The second statement follows the first and cannot produce it, so the reversed reading fails '
           'and the pair is not two unrelated events. '
           'Check: statement {c} is the cause and statement {e} is its effect.')
AS_PAIR = ('বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} তাৰ ফল, কাৰণ {r}। দ্বিতীয় বিবৃতিটো প্ৰথমটোৰ পিছত আহে, '
           'সেয়ে ই প্ৰথমটো সৃষ্টি কৰিব নোৱাৰে, আৰু দুয়োটাক সম্পৰ্কহীন বুলি কোৱাও ভুল। '
           'পৰীক্ষা: বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} তাৰ ফল।')

EN_COMMON = ('Both statements are effects of a common cause, namely {c}. Neither statement produces the other, '
             'so the pair does not form a cause and effect chain and the two cannot be called independent causes. '
             'Check: both statements are effects of a common cause.')
AS_COMMON = ('দুয়োটা বিবৃতিয়েই এটা সাধাৰণ কাৰণৰ ফল, অৰ্থাৎ {c}। এটাই আনটো সৃষ্টি নকৰে, সেয়ে ই কাৰণ-ফল শৃংখল নহয় '
             'আৰু দুয়োটাক স্বতন্ত্ৰ কাৰণ বুলিও কোৱা নাযায়। পৰীক্ষা: দুয়োটা বিবৃতিয়েই এটা সাধাৰণ কাৰণৰ ফল।')

EN_INDEP = ('Both statements are independent causes, because {n}. Statement I is about {a}, while statement II is '
            'about {b}, and no chain of cause runs from the one to the other, so neither is the effect of the other. '
            'Check: both statements are independent causes.')
AS_INDEP = ('দুয়োটা বিবৃতিয়েই স্বতন্ত্ৰ কাৰণ, কাৰণ {n}। বিবৃতি I ৰ কথা {a}, আনহাতে বিবৃতি II ৰ কথা {b}, আৰু এটাৰ পৰা '
            'আনটোলৈ কোনো কাৰণ-শৃংখল নাই, সেয়ে এটা আনটোৰ ফল নহয়। পৰীক্ষা: দুয়োটা বিবৃতিয়েই স্বতন্ত্ৰ কাৰণ।')


def parts(stem, marker_i='Statement I: ', marker_ii='Statement II: '):
    body = stem.split(marker_i, 1)[-1]
    a, _, b = body.partition(marker_ii)
    return a.strip().rstrip('.'), b.strip().rstrip('.')


def main():
    base = '/tmp/b1292.json' if os.path.exists('/tmp/b1292.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')
    for i, q in enumerate(qs):
        if i < 60:
            r_en, r_as = facts1292.PAIR_REASONS[i // 2]
            c, e = ('I', 'II') if i % 2 == 0 else ('II', 'I')
            en = EN_PAIR.format(c=c, e=e, r=r_en)
            as_ = AS_PAIR.format(c=c, e=e, r=r_as)
        elif i < 70:
            c_en, c_as = facts1292.COMMON_CAUSE[i]
            en = EN_COMMON.format(c=c_en)
            as_ = AS_COMMON.format(c=c_as)
        else:
            n_en, n_as = facts1292.INDEPENDENT_NOTES[(i - 70) % len(facts1292.INDEPENDENT_NOTES)]
            a_en, b_en = parts(q['q']['en'])
            a_as, b_as = parts(q['q']['as'], 'বিবৃতি I: ', 'বিবৃতি II: ')
            en = EN_INDEP.format(n=n_en, a=a_en, b=b_en)
            as_ = AS_INDEP.format(n=n_as, a=a_as, b=b_as)
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
