"""Batch 1044: rebuild the important-days explanations from the observance each date marks."""
import glob
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'important-days/question-001.json')

# The bank carried a half-translated string for this option: "first Wednesday of ফেব্ৰুৱাৰী".
OPT_AS_FIX = {'first Wednesday of ফেব্ৰুৱাৰী': 'ফেব্ৰুৱাৰীৰ প্ৰথম বুধবাৰ',
              'first Wednesday of ফ': 'ফেব্ৰুৱাৰীৰ প্ৰথম বুধবাৰ'}
FIRST_WED_EN = 'first Wednesday of February'
FIRST_WED_AS = 'ফেব্ৰুৱাৰীৰ প্ৰথম বুধবাৰ'


def load():
    out = {}
    for p in sorted(glob.glob('audit/pp1044/g0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        out.update(ns['REASON'])
    return out


def main():
    qs = json.load(open(F, encoding='utf8'))
    reason = load()
    assert len(reason) == len(qs), (len(reason), len(qs))
    for i, q in enumerate(qs):
        en_reason, as_reason = reason[i]
        own = q['options'][q['correct']]['en']
        wrong = [q['options'][j] for j in range(len(q['options'])) if j != q['correct']]
        dates = [(o['en'], o['as']) for o in wrong if re.match(r'\d{1,2} ', o['en'])][:2]
        if dates:
            en_dates = ' and '.join(d for d, _ in dates)
            as_dates = ' আৰু '.join(a for _, a in dates)
            decoy_en = ('The dates %s in the options belong to other observances, so they cannot be '
                        'the answer here.' % en_dates)
            decoy_as = ('বিকল্পত থকা %s তাৰিখ আন আন দিৱসৰ, সেয়ে ইয়াত সেইবোৰ উত্তৰ নহয়।' % as_dates)
        else:
            decoy_en = ('The other options name a different part of the month or a different festival, '
                        'so none of them fits this observance.')
            decoy_as = ('বাকী বিকল্পবোৰ মাহৰ বেলেগ সময় বা বেলেগ উৎসৱ সূচায়, সেয়ে এই দিৱসৰ বাবে সেইবোৰ শুদ্ধ নহয়।')
        own_as = q['options'][q['correct']]['as']
        if own == FIRST_WED_EN:
            own_as = FIRST_WED_AS
        check_en = 'Check: "%s is observed on %s."' % (own, own)
        check_as = 'পৰীক্ষা: "%s %s তাৰিখে পালন কৰা হয়।"' % (
            re.match(r'On which date is (.+?) observed\?', q['q']['en']).group(1), own_as)
        q['explanation'] = {'en': ' '.join([en_reason, decoy_en, check_en]),
                            'as': ' '.join([as_reason, decoy_as, check_as])}
        for opt in q['options']:
            opt['as'] = OPT_AS_FIX.get(opt['as'], opt['as'])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
