#!/usr/bin/env python3
"""Batch 1291, DHS/DME polity: repair four rows and rebuild 162 explanations.

Repairs: row 297 keyed the Public Accounts Committee to the Lok Sabha alone, but the committee has
22 members, 15 from the Lok Sabha and 7 from the Rajya Sabha, so the key moves to "members of both
Houses". Row 238 keyed Article 39A to equal pay, which is Article 39(d), so the stem now names 39(d).
Rows 262 and 275 asked for the Anglo-Indian nomination in the present tense, which the 104th
Amendment ended in 2020, so both stems now say "before the 104th Amendment".
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/polity/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEMS = {
    238: ('Article 39(d) of the Constitution requires the state to ensure',
          'সংবিধানৰ অনুচ্ছেদ ৩৯(ঘ) ৰ মতে ৰাজ্যই নিশ্চিত কৰিব লাগে'),
    262: ('Before the 104th Amendment, how many Anglo Indian members could the President nominate to the Lok Sabha?',
          '১০৪ সংখ্যক সংশোধনীৰ আগতে ৰাষ্ট্ৰপতিয়ে লোকসভালৈ কিমানজন এংগ্লো-ইণ্ডিয়ান সদস্য মনোনীত কৰিব পাৰিছিল?'),
    275: ('Before the 104th Amendment, the Governor could nominate one member to the state legislature from the',
          '১০৪ সংখ্যক সংশোধনীৰ আগতে ৰাজ্যপালে ৰাজ্যৰ বিধানমণ্ডললৈ এজন সদস্য মনোনীত কৰিব পাৰিছিল'),
}
KEY = {297: 3}

POOL_EN = [
 'The other choices name a different provision or a different office, so they cannot answer the question as it is put',
 'Each wrong option belongs to another Article, another House or another year, which is why none of them fits here',
 'The remaining options describe provisions that sit elsewhere in the Constitution, so they are not the answer asked for',
 'The distractors mix up neighbouring provisions of the same chapter, and none of them carries the fact stated above',
 'Nothing in the other options matches the article, office or date that the question names, so they fall away',
 'The other options sound plausible but they describe a different body, a different article or a different period',
]
POOL_AS = [
 'অন্য বিকল্পবোৰে আন এটা অনুচ্ছেদ, আন এটা পদ বা আন এটা বছৰৰ কথা কয়, সেয়ে সেইবোৰ ইয়াত নিমিলে',
 'বাকী উত্তৰবোৰ সংবিধানৰ আন ঠাইৰ ব্যৱস্থা, গতিকে সোধা প্ৰশ্নৰ উত্তৰ সেইবোৰ নহয়',
 'ভুল বিকল্পবোৰে একে অধ্যায়ৰ ওচৰা-উচৰি ব্যৱস্থা মিলাই দিয়ে, সেয়ে কোনোটোৱেই ওপৰৰ কথাটো নকয়',
 'অন্য বিকল্পত থকা অনুচ্ছেদ, পদ বা তাৰিখ প্ৰশ্নৰ লগত নিমিলে, গতিকে সেইবোৰ বাদ পৰে',
 'শুনিবলৈ শুদ্ধ যেন লাগিলেও বাকী বিকল্পবোৰে আন সংস্থা, আন অনুচ্ছেদ বা আন কালৰ কথা কয়',
 'প্ৰশ্নত সোধা অনুচ্ছেদ, পদ বা তাৰিখৰ সৈতে বাকী কোনোটোৱেই নিমিলে, সেয়ে সেইবোৰ অশুদ্ধ',
]


def load_rows():
    import facts1291
    return facts1291.ROWS


def main():
    base = '/tmp/b1291.json' if os.path.exists('/tmp/b1291.json') else P
    qs = json.load(open(base, encoding='utf8'))
    if len(qs) != 459:
        raise SystemExit(f'expected 459 rows, found {len(qs)}')
    rows = load_rows()

    for i, q in enumerate(qs):
        if i in STEMS:
            q['q'] = {'en': STEMS[i][0], 'as': STEMS[i][1].translate(ASSAMESE_DIGITS)}
        if i in KEY:
            q['correct'] = KEY[i]
        if i not in rows:
            continue
        r = rows[i]
        key = ' '.join(q['options'][q['correct']]['en'].split())
        if len(r) == 6:
            en = f"{r[0]}. {r[1]}. Check: {r[2]}."
            as_ = f"{r[3]}। {r[4]}। পৰীক্ষা: {r[5]}।"
        else:
            en = f"{r[0]}. {POOL_EN[i % len(POOL_EN)]}. Check: the answer is {key}."
            as_ = f"{r[1]}। {POOL_AS[i % len(POOL_AS)]}। পৰীক্ষা: উত্তৰটো {key}।"
        q['explanation'] = {'en': en, 'as': as_.translate(ASSAMESE_DIGITS)}

    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
