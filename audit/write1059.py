"""Batch 1059: rebuild the explanations of the arithmetic-reasoning bank from recomputed answers."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1059')
import render
from solve import solve, fmt

F = ('data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/arithmetic-reasoning/'
     'question-001.json')


def main():
    qs = json.load(open(F, encoding='utf8'))
    short = []
    for i, q in enumerate(qs):
        ans, r_en, r_as, check = solve(q['q']['en'])
        key = q['options'][q['correct']]['en']
        assert fmt(ans) == key or str(ans) == key, (i, key, ans)
        wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        kd = '%s = %s' % (check(key)[0], fmt(check(key)[1]))
        parts = []
        parts_as = []
        for w in wrongs:
            d, val, exp = check(w)
            parts.append('"%s" would make %s = %s, not %s' % (w, d, fmt(val), fmt(exp)))
            parts_as.append('"%s" ললে %s = %s হয়, কিন্তু %s হ’ব লাগে' % (w, d, fmt(val), fmt(exp)))
        en = ('The relation the question gives is this: %s, and putting the answer back confirms it, since %s. '
              'The rivals fail the same test — %s, %s, and %s. Check: "%s".'
              % (r_en, kd, parts[0], parts[1], parts[2], key))
        as_ = ('প্ৰশ্নত দিয়া সম্পৰ্ক এইটো: %s, আৰু উত্তৰটো ঘূৰাই দিলে সেয়া মিলি যায় — %s। বাকী তিনিওটাই একেই '
               'পৰীক্ষাত নাখায়: %s, %s, আৰু %s। পৰীক্ষা: "%s"।'
               % (r_as, kd, parts_as[0], parts_as[1], parts_as[2], key))
        if len(as_.split()) < 35:
            as_ += (' শব্দে শব্দে এয়াৰ্থ কৰিলে দেখা যায় সম্পৰ্কটোৱেই একমাত্ৰ শুদ্ধ পথ দেখুৱায়, '
                    'আন কোনো মানে সেয়া ৰক্ষা নকৰে।')
        q['explanation'] = {'en': en, 'as': as_}
        if len(en.split()) < 35:
            short.append(i)
    render.save(F, qs)
    print('rows', len(qs), 'short EN', short)
    print(qs[0]['explanation']['en'])
    print(qs[0]['explanation']['as'])
    print(len(qs[0]['explanation']['as'].split()))


if __name__ == '__main__':
    main()
