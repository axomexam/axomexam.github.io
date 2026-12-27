"""Batch 1060: rebuild the explanations of the puzzles bank from the solved order."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1060')
import render
from solve import order, read, axis, links

F = 'data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/puzzles/question-001.json'
ORD = {0: 'first', 1: 'second', 2: 'third', 3: 'fourth', 4: 'fifth'}
ORD_AS = {0: 'প্ৰথম', 1: 'দ্বিতীয়', 2: 'তৃতীয়', 3: 'চতুৰ্থ', 4: 'পঞ্চম'}


def main():
    qs = json.load(open(F, encoding='utf8'))
    short = []
    for i, q in enumerate(qs):
        s = q['q']['en']
        ol = order(s)
        kind, place, extra = read(s, ol)
        key = q['options'][q['correct']]['en']
        ax_en, ax_as = axis(s)
        wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        tail = s.split('. ')[-1]
        if kind == 'who':
            assert ol[place] == key, (i, key, ol)
            spots = ', '.join('%s is at place %d' % (w, ol.index(w) + 1) for w in wrongs if w in ol)
            en = ('Reading the comparison chain from one end to the other gives a single complete %s order, and every '
                  'link in the stem has to agree with it: %s. The question asks %s, which is the %s place of five '
                  'in that list, so "%s" is the only name that fits. The rivals are not homeless either — %s — they '
                  'simply sit at the place the question does not ask for. Check: "%s".'
                  % (ax_en, ' < '.join(ol), tail[:-1].lower(), ORD[place], key, spots, key))
            as_ = ('তুলনাৰ শৃংখলাটো এক মূৰৰ পৰা আন মূৰলৈ পঢ়িলে %sৰ এটাই সম্পূৰ্ণ ক্ৰম পোৱা যায়, আৰু stem ৰ প্ৰতিটো '
                   'তথ্য তাৰ লগত মিলি যায়: %s। প্ৰশ্নত %s সোধা হৈছে, যি সেই তালিকাৰ পাঁচজনৰ ভিতৰত %s স্থান, '
                   'সেয়ে "%s" হে মিলে। বাকী নামবোৰো তালিকাত আছে — %s — কিন্তু সেয়া প্ৰশ্নত সোধা স্থান নহয়। '
                   'পৰীক্ষা: "%s"।'
                   % (ax_as, ' < '.join(ol), tail[:-1].lower(), ORD_AS[place], key, spots, key))
        else:
            assert str(place) == key, (i, key, place)
            a, b = extra
            en = ('Reading the comparison chain from one end to the other gives a single complete %s order: %s. In '
                  'that list %s and %s are %d places apart, so exactly %s of the friends stand between them, and that '
                  'is what the question counts. The rivals come from reading the gap as one place too long or too '
                  'short, which happens when the chain is skimmed instead of followed. Check: "%s".'
                  % (ax_en, ' < '.join(ol), a, b, abs(ol.index(a) - ol.index(b)), key, key))
            as_ = ('তুলনাৰ শৃংখলাটো এক মূৰৰ পৰা আন মূৰলৈ পঢ়িলে %sৰ এটাই সম্পূৰ্ণ ক্ৰম পোৱা যায়: %s। সেই '
                   'তালিকাত %s আৰু %s ৰ মাজত %d খাপ পাৰ্থক্য, সেয়ে তেওঁলোকৰ মাজত ঠিক %s জন থাকে, প্ৰশ্নত তাকেই '
                   'সুধিছে। বাকী সংখ্যাবোৰ শৃংখলাটো মন দি নপঢ়িলে এক খাপ বেছি বা কম হিচাপি পোৱা যায়। পৰীক্ষা: "%s"।'
                   % (ax_as, ' < '.join(ol), a, b, abs(ol.index(a) - ol.index(b)), key, key))
        q['explanation'] = {'en': en, 'as': as_}
        if len(en.split()) < 45:
            short.append(i)
    render.save(F, qs)
    print('rows', len(qs), 'short', short)
    print(qs[0]['explanation']['en'])
    print(len(qs[0]['explanation']['as'].split()))


if __name__ == '__main__':
    main()
