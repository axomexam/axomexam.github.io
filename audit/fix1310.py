#!/usr/bin/env python3
"""Batch 1310, medieval Assam: repair the flagged rows and rebuild their explanations.

Five rows needed a data repair: row 6 changes its key to Pratap Singha on the strength of
two Wikipedia statements, and rows 17, 28, 131, 135 and 209 get a stem that makes the stored
key true, because their original stem stated a fact the sources contradict. No question and
no option is removed.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import facts1310
import render

P = 'data/exams/dhs-dme-technical/general-knowledge/assam-history/assam-history-medieval/question-001.json'
ASSAMESE_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

STEMS = {
    17: 'Which Ahom king ruled from 1751 and is remembered for building more temples than any other Ahom king?',
    28: 'Which Ahom king is credited with building the Garhgaon capital in the sixteenth century?',
    131: 'At the battle of Itakhuli in 1682 the Ahom forces defeated the',
    135: 'Which Ahom king ruled for about twenty days in 1674 before he was killed?',
    209: 'Which Ahom king came into conflict with the Vaishnava satras and persecuted their mahantas?',
}
KEYS = {6: 2}


def main():
    qs = json.load(open('/tmp/b1310.json', encoding='utf8'))
    for i, opt in STEMS.items():
        qs[i]['q']['en'] = opt
    for i, k in KEYS.items():
        qs[i]['correct'] = k
    for i, (fact_en, fact_as, wrong_en) in facts1310.H.items():
        qs[i]['explanation'] = {
            'en': f'{fact_en} {wrong_en} Check: {fact_en}',
            'as': (f'{fact_as} বাকী তিনিটা বিকল্পই এই প্ৰশ্নৰ বাবে ভুল, কাৰণ সেইবোৰে আন ৰজা, '
                   f'আন কাল বা আন ঠাই বুজায়। পৰীক্ষা: {fact_as}'.translate(ASSAMESE_DIGITS)),
        }
    render.save(P, qs)
    print('rewrote', len(facts1310.H), 'rows; stems', len(STEMS), '; keys', len(KEYS))


if __name__ == '__main__':
    main()
