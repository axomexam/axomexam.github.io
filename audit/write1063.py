"""Batch 1063: rebuild the syllogism explanations so both languages carry the chain above the tautology floor."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1063')
sys.path.insert(0, 'audit/pp1062')
import render
from solve import decide, premises, why, option

F = 'data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/syllogism/question-001.json'

EN = {
    'all_all': 'An "all" statement puts one group inside another, so the first group travels inside the second and '
               'then inside the third: the chain carries the first group all the way in',
    'all_no': 'One statement declares two groups separate, and the first group sits inside one of those separate '
              'groups, so it inherits the separation',
    'no_all': 'The two groups declared separate stay separate, and anything sitting inside one of them cannot reach '
              'the other',
    'some_all': 'The members that are named by the "some" statement also belong to the wider group, so a part of '
                'the wider group is named',
    'all_some': 'The wider group is reached by the part that the "some" statement names, so the conclusion can only '
                'speak about part of it',
    'some_no': 'The members the "some" statement names lie in a group that is declared wholly separate from another, '
               'so those members cannot be in that other group',
}
AS = {
    'all_all': 'প্ৰথম বিবৃতিয়ে এটা দলক দ্বিতীয়ৰ ভিতৰত ৰাখে, দ্বিতীয়টোৱে সেই দলক তৃতীয়ৰ ভিতৰত ৰাখে, সেয়ে প্ৰথম '
               'দলটো শেষৰ দলটোৰ ভিতৰত পৰে',
    'all_no': 'এটা বিবৃতিয়ে দুটা দলক সম্পূৰ্ণ পৃথক বুলি কয়, আৰু প্ৰথম দলটো সেই পৃথক দলসমূহৰ এটাত পৰে, সেয়ে সিও '
              'পৃথকত্ব পায়',
    'no_all': 'যি দুটা দলক পৃথক কোৱা হৈছে সেই দুয়ো পৃথকেই থাকে, আৰু তাৰ এটাত থকা কোনো বস্তুৱে আনটোত প্ৰৱেশ কৰিব '
              'নোৱাৰে',
    'some_all': '"কিছু" বিবৃতিয়ে যিবোৰ বস্তুৰ কথা কয় সেইবোৰ বহল দলটোতো পৰে, সেয়ে বহল দলটোৰো এটা অংশৰ কথা '
                'কোৱা হয়',
    'all_some': 'বহল দলটোত "কিছু" বিবৃতিৰ বস্তুবোৰো পৰে, সেয়ে সিদ্ধান্তই দলটোৰ এটা অংশৰহে কথা কব পাৰে',
    'some_no': '"কিছু" বিবৃতিয়ে যিবোৰ বস্তুৰ কথা কয় সেইবোৰ এটা দলত পৰে, আৰু সেই দলটো আন এটাৰ পৰা সম্পূৰ্ণ '
               'পৃথক, সেয়ে সেই বস্তুবোৰে আনটোত প্ৰৱেশ কৰিব নোৱাৰে',
}


def as_premises(stem_as):
    body = stem_as.split('বিবৃতি:', 1)[-1]
    for cut in ('কোনটো সিদ্ধান্ত', 'কোন সিদ্ধান্ত'):
        if cut in body:
            body = body.split(cut)[0]
    return body.strip().rstrip('।').strip() + '।'


def main():
    qs = json.load(open(F, encoding='utf8'))
    short = []
    for i, q in enumerate(qs):
        opts = [o['en'] for o in q['options']]
        hit, cl = decide(q['q']['en'], opts)
        assert hit == q['correct'], (i, hit, q['correct'])
        prem = premises(q['q']['en'])
        shape = why(prem, opts[q['correct']])
        shape = shape[0] if shape else None
        key_en = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        def say(k, a, b):
            if k == 'all':
                return 'all %s are %s' % (a, b)
            if k == 'no':
                return 'no %s are %s' % (a, b)
            if k == 'somenot':
                return 'some %s are not %s' % (a, b)
            return 'some %s are %s' % (a, b)
        pre_en = ' and '.join(say(k, a, b) for k, a, b in prem)
        en = ('The two statements place the terms group by group: %s. %s. That is exactly the conclusion "%s", and the '
              'other three options all push a group outside the place the statements gave it, or reverse a link that '
              'only runs one way. Check: "%s".'
              % (pre_en, EN.get(shape, 'so the only safe conclusion is the one that stays inside the groups already '
                                      'fixed').capitalize(), key_en, key_en))
        as_ = ('বিবৃতিটোৱে দলবোৰক ক্ৰমে ৰাখিছে: %s %s। সেয়ে সিদ্ধান্ত "%s" হে শুদ্ধ, কাৰণ বাকী তিনিটা বিকল্পই দলক '
               'বিবৃতিত দিয়া ঠাইৰ বাহিৰলৈ ঠেলি দিয়ে বা এটা দিশেহে চলা সংযোগ ওলোটাই দিয়ে। পৰীক্ষা: "%s"।'
               % (as_premises(q['q']['as']), AS.get(shape, 'সেয়ে আগৰ পৰাই নিৰ্ধাৰিত দলৰ ভিতৰত থকা সিদ্ধান্তহে নিৰাপদ'),
                  key_as, key_as))
        q['explanation'] = {'en': en, 'as': as_}
        if len(as_) < 120:
            short.append(i)
    render.save(F, qs)
    print('rows', len(qs), 'short AS', short)
    print(qs[0]['explanation']['en'])
    print(qs[0]['explanation']['as'])


if __name__ == '__main__':
    main()
