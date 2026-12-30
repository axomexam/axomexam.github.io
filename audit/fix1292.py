#!/usr/bin/env python3
"""Batch 1292, cause and effect: rebuild all 80 explanations.

All 80 keys stood. The first pass used one framing for every row, which read as a
template. This pass keeps the per-pair reason and rotates six framings so neighbouring
rows do not open the same way, and each row names its own two statements.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1292
import render

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/cause-effect/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

EN_CAUSE = [
 'Statement {c} is the cause and statement {e} is its effect, because {r}. Reading the pair backwards would make the effect produce its own cause, and calling the two unrelated would throw away the link between them.',
 'Statement {c} comes first in the chain because {r}, and statement {e} is what follows from it. Reverse the two and the chain runs uphill; call them independent and the second statement is left unexplained.',
 'What ties the two statements is that {r}. That makes statement {c} the cause and statement {e} its effect, and it rules out both the reversed reading and the reading that treats them as separate events.',
 'Since {r}, statement {c} is the cause and statement {e} is the effect. A cause can be stated without its effect, but this effect cannot be accounted for without its cause.',
 'Take the pair in order: {r}, so statement {c} is the cause and statement {e} is its effect. The reversed order would leave the first statement with no source, and the independent reading would leave both without one.',
 'The link is one way. {r}, which makes statement {c} the cause and statement {e} its effect; no part of the second statement can produce the first.',
]
AS_CAUSE = [
 'বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} তাৰ ফল, কাৰণ {r}। ওলোটা পঢ়িলে ফলেই নিজৰ কাৰণ জন্ম দিয়া যেন হয়, আৰু দুয়োটাক সম্পৰ্কহীন বুলিলে সিহঁতৰ মাজৰ যোগসূত্ৰ হেৰায়।',
 'শৃংখলত বিবৃতি {c} আগত, কাৰণ {r}, আৰু বিবৃতি {e} তাৰ পৰাই আহে। ওলোটা কৰিলে শৃংখল উজাই যায়, আৰু স্বতন্ত্ৰ বুলিলে দ্বিতীয় বিবৃতিৰ ব্যাখ্যা নোহোৱা হয়।',
 'দুয়োটা বিবৃতিক জুৰি থকা কথাটো হ’ল {r}। সেয়ে বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} ফল, আৰু ই ওলোটা পঢ়া আৰু সম্পৰ্কহীন পঢ়া দুয়োটাকে নাকচ কৰে।',
 'যিহেতু {r}, বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} ফল। কাৰণ ফল নকৈও থাকিব পাৰে, কিন্তু এই ফলক কাৰণ নোহোৱাকৈ ব্যাখ্যা কৰিব নোৱাৰি।',
 'শৃংখল মতে চোৱা: {r}, সেয়ে বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} তাৰ ফল। ওলোটা কৰিলে প্ৰথম বিবৃতিৰ উৎস নোহোৱা হয়।',
 'যোগসূত্ৰটো একমুখী। {r}, যাৰ বাবে বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} ফল; দ্বিতীয়ৰ পৰা প্ৰথম সৃষ্টি হ’ব নোৱাৰে।',
]
EN_COMMON = [
 'Both statements are effects of a common cause, namely {k}. Neither produces the other, so the pair is not a cause and effect chain, and the two are not independent either.',
 'Here {k} lies behind both statements. Since neither produces the other, they are effects of a common cause and not a chain, and calling them independent misses the shared event.',
 'The shared event is {k}: it explains both statements at once. That makes them effects of a common cause, not a cause and effect pair and not two unrelated events.',
]
AS_COMMON = [
 'দুয়োটা বিবৃতিয়েই এটা সাধাৰণ কাৰণৰ ফল, অৰ্থাৎ {k}। এটাই আনটো সৃষ্টি নকৰে, সেয়ে ই শৃংখল নহয় আৰু স্বতন্ত্ৰও নহয়।',
 'ইয়াত {k} য়েই দুয়োটা বিবৃতিৰ পিছত আছে। এটাই আনটো সৃষ্টি নকৰে, সেয়ে দুয়োটা সাধাৰণ কাৰণৰ ফল।',
 'সাধাৰণ ঘটনাটো {k}: ই দুয়োটা বিবৃতিক একেলগে ব্যাখ্যা কৰে। সেয়ে ইহঁত শৃংখল নহয়, দুয়োটা সাধাৰণ কাৰণৰ ফল।',
]
EN_INDEP = [
 'Both statements are independent causes, because {n}. No chain runs from one to the other, so neither is the other effect and no shared event links them.',
 '{n}, so the two statements are independent causes. Statement I is about {a} and statement II about {b}, and neither explains the other.',
 'Nothing in statement I ({a}) can produce statement II ({b}): {n}. The pair is therefore two independent causes, not a chain and not one shared cause.',
]
AS_INDEP = [
 'দুয়োটা বিবৃতিয়েই স্বতন্ত্ৰ কাৰণ, কাৰণ {n}। এটাৰ পৰা আনটোলৈ শৃংখল নাই, সেয়ে এটা আনটোৰ ফল নহয়।',
 '{n}, সেয়ে দুয়োটা বিবৃতি স্বতন্ত্ৰ কাৰণ। বিবৃতি I ৰ কথা {a} আৰু বিবৃতি II ৰ কথা {b}, এটাই আনটো ব্যাখ্যা নকৰে।',
 'বিবৃতি I ({a}) ৰ পৰা বিবৃতি II ({b}) সৃষ্টি হ’ব নোৱাৰে: {n}। সেয়ে ইহঁত দুটা স্বতন্ত্ৰ কাৰণ।',
]


def parts(stem, mi='Statement I: ', mii='Statement II: '):
    body = stem.split(mi, 1)[-1]
    a, _, b = body.partition(mii)
    return a.strip().rstrip('.'), b.strip().rstrip('.')


def main():
    qs = json.load(open(P, encoding='utf8'))
    if len(qs) != 80:
        raise SystemExit(f'expected 80 rows, found {len(qs)}')
    for i, q in enumerate(qs):
        if i < 60:
            r_en, r_as = facts1292.PAIR_REASONS[i // 2]
            c, e = ('I', 'II') if i % 2 == 0 else ('II', 'I')
            en = EN_CAUSE[i % len(EN_CAUSE)].format(c=c, e=e, r=r_en)
            as_ = AS_CAUSE[i % len(AS_CAUSE)].format(c=c, e=e, r=r_as)
            check_en = f'Check: statement {c} is the cause and statement {e} is its effect.'
            check_as = f'পৰীক্ষা: বিবৃতি {c} কাৰণ আৰু বিবৃতি {e} তাৰ ফল।'
        elif i < 70:
            k_en, k_as = facts1292.COMMON_CAUSE[i]
            en = EN_COMMON[i % len(EN_COMMON)].format(k=k_en)
            as_ = AS_COMMON[i % len(AS_COMMON)].format(k=k_as)
            check_en = 'Check: both statements are effects of a common cause.'
            check_as = 'পৰীক্ষা: দুয়োটা বিবৃতিয়েই এটা সাধাৰণ কাৰণৰ ফল।'
        else:
            n_en, n_as = facts1292.INDEPENDENT_NOTES[(i - 70) % len(facts1292.INDEPENDENT_NOTES)]
            a_en, b_en = parts(q['q']['en'])
            a_as, b_as = parts(q['q']['as'], 'বিবৃতি I: ', 'বিবৃতি II: ')
            en = EN_INDEP[i % len(EN_INDEP)].format(n=n_en, a=a_en, b=b_en)
            as_ = AS_INDEP[i % len(AS_INDEP)].format(n=n_as, a=a_as, b=b_as)
            check_en = 'Check: both statements are independent causes.'
            check_as = 'পৰীক্ষা: দুয়োটা বিবৃতিয়েই স্বতন্ত্ৰ কাৰণ।'
        q['explanation'] = {'en': f'{en} {check_en}', 'as': f'{as_} {check_as}'.translate(ASSAMESE_DIGITS)}
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
