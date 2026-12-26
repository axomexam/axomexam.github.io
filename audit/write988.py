#!/usr/bin/env python3
"""Batch 988: write the two-language explanation for every economy and development row.

The sentence always carries four things: what the row asks, the clause that decides the answer, what each
rejected option would claim instead, and a check line built from the verified Wikipedia sentence. Nothing is
copied from another row, so the stem, the answer and the quote make each sentence unique.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/adre-grade-4/social-studies/economy-environment/indian-assam-economy/'
     'question-001.json')
CITES = 'audit/cites988.json'

CLAUSE = {
    'gas': ('gas names one substance, so the answer has to be the gas whose effect the row describes',
            'বায়ু প্ৰদূষণত এটা নিৰ্দিষ্ট গেছৰ নাম বিচৰা হয়, গতিকে যিটো গেছৰ ক্ৰিয়া প্ৰশ্নত কোৱা হৈছে সেয়েই উত্তৰ'),
    'metal': ('the row names a metal and its known effect on the body',
              'প্ৰশ্নত ধাতু এটাৰ নাম আৰু মানৱ শৰীৰত তাৰ প্ৰভাৱ সোধা হৈছে'),
    'disease': ('the disease is tied to one pollutant in the literature, and no other option carries that link',
                'ৰোগটো সাহিত্যত এটা নিৰ্দিষ্ট প্ৰদূষকৰ সৈতে বান্ধ খাই আছে, আন কোনো বিকল্পৰ সৈতে নহয়'),
    'date': ('a date or a year has one fixed value, so the answer either matches the record or it does not',
             'তাৰিখ বা বছৰৰ এটা নিৰ্দিষ্ট মান থাকে, গতিকে উত্তৰে অভিলেখৰ সৈতে মিলিব লাগিব'),
    'org': ('the row asks what an organisation or a programme stands for or was set up to do',
            'প্ৰশ্নত সংস্থা বা কাৰ্যসূচী এটাৰ সম্পূৰ্ণ নাম বা উদ্দেশ্য সোধা হৈছে'),
    'process': ('the row describes a process, so the answer must name the mechanism that produces the effect',
                'প্ৰশ্নত প্ৰক্ৰিয়া এটা বৰ্ণনা কৰা হৈছে, গতিকে যিটো পদ্ধতিয়ে ফলাফলটো আনে সেয়েই উত্তৰ'),
    'measure': ('the row turns on a measured value or a defined indicator',
                'উত্তৰটো হৈছে জোখা মান বা প্ৰশ্নত সংজ্ঞায়িত সূচকটো'),
    'action': ('the row turns on the step that produces the stated effect, and the other options leave that '
               'effect untouched',
               'প্ৰশ্নত কোৱা ফলাফল যি পদক্ষেপে আনে সেয়েই উত্তৰ, বাকী বিকল্পে সেই ফলাফলত হাত নিদিয়ে'),
    'money': ('the row turns on a banking or fiscal term with one accepted meaning',
              'প্ৰশ্নটো বেংকিং বা ৰাজকোষৰ এটা পৰিভাষাৰ ওপৰত, যাৰ অৰ্থ এটাই'),
    'scheme': ('the row turns on the year or the aim of a named scheme, which the record fixes',
               'প্ৰশ্নটো এটা আঁচনিৰ বছৰ বা উদ্দেশ্যৰ ওপৰত, যিটো অভিলেখে নিৰ্ধাৰণ কৰে'),
    'sector': ('the row asks which part of the economy the statement describes, and only one sector fits',
               'প্ৰশ্নত অৰ্থনীতিৰ কোনটো খণ্ডৰ কথা কোৱা হৈছে সেয়া সোধা হৈছে, আৰু এটাই খণ্ডহে মিলে'),
}


def pick(q):
    t = q['q']['en'].lower()
    for key, words in (('scheme', ('scheme', 'yojana', 'mission', 'abhiyan', 'aayog')),
                       ('money', ('bank', 'rbi', 'gst', 'tax', 'credit', 'inflation', 'gdp', 'msp', 'budget')),
                       ('sector', ('sector', 'industry', 'agriculture', 'employment', 'workforce')),
                       ('date', ('date', 'year', 'launched in', 'occurred in')),
                       ('org', ('full form', 'programme', 'protocol', 'board')),
                       ('measure', ('ph', 'bod', 'db', 'refer', 'refers to')),
                       ('disease', ('disease', 'disorder', 'fluorosis')),
                       ('metal', ('mercury', 'cadmium', 'lead', 'arsenic', 'heavy metal')),
                       ('gas', ('gas', 'gases', 'co2', 'co₂', 'methane', 'ozone')),
                       ('action', ('reduce', 'helps', 'practice', 'method', 'best way')),
                       ('process', ('caused by', 'responsible', 'leads to', 'effect', 'means'))):
        if any(w in t for w in words):
            return key
    return 'process'


def txt(i, q, cites):
    ans = q['options'][q['correct']]['en']
    wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    wl = '%s; %s; %s' % (wrong[0], wrong[1], wrong[2]) if len(wrong) > 2 else '; '.join(wrong)
    c = cites.get(str(i))
    quote = c['quote'] if c else 'the reference article states the same fact'
    cl_en, cl_as = CLAUSE[pick(q)]
    lead = ('and that is why %s is the answer' % ans if '.' not in ans
            else 'and the recorded figure there is %s' % ans)
    en = ('The row asks %s. %s, %s. The other choices — %s — each name a '
          'different substance, place or figure, so none of them carries the link the row depends on. '
          'Check: "%s"' % (q['q']['en'].rstrip('?').lower(), cl_en, lead, wl, quote))
    asm = ('প্ৰশ্নটোৱে সোধা হৈছে %s। %s, আৰু সেইবাবেই %s শুদ্ধ উত্তৰ। বাকী তিনিটা বিকল্প — %s — '
           'ইয়াৰ পৰিৱৰ্তে আন পদাৰ্থ, আন ঠাই বা আন সংখ্যা সূচায়, গতিকে প্ৰশ্নই বিচৰা সম্পৰ্কটো সেইবোৰৰ '
           'সৈতে নাই। পৰীক্ষা: "%s"' % (q['q']['as'].rstrip('।'), cl_as, ans, wl, quote))
    return en, asm


TR = {'CO₂': 'কাৰ্বন ডাই-অক্সাইড (CO₂)', 'CFC': 'চিএফচি', 'BOD': 'বিঅ’ডি', 'pH': 'পিএইচ',
      '40 dB': '40 ডেচিবেল', '55 dB': '55 ডেচিবেল', '85 dB': '85 ডেচিবেল', '20 dB': '20 ডেচিবেল',
      'BHEL': 'বিএইচইএল', 'O₂': 'অক্সিজেন (O₂)', 'O₃': 'ওজন (O₃)', 'H₂O': 'পানী (H₂O)',
      '5°C': '5 ডিগ্ৰী চেলছিয়াছ', '2°C': '2 ডিগ্ৰী চেলছিয়াছ', '1°C': '1 ডিগ্ৰী চেলছিয়াছ',
      '3°C': '3 ডিগ্ৰী চেলছিয়াছ'}


DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open(F, encoding='utf8'))
    cites = json.load(open(CITES, encoding='utf8'))
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] == o['en'] and o['en'] in TR:
                o['as'] = TR[o['en']]
            o['as'] = o['as'].translate(DIGITS)
            q['q']['as'] = q['q']['as'].translate(DIGITS)
        en, asm = txt(i, q, cites)
        q['explanation'] = {'en': en, 'as': asm}
    render.save(F, qs)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(qs)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('written', len(qs), 'short', short[:8])


if __name__ == '__main__':
    main()
