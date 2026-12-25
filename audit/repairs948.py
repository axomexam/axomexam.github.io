"""Batch 948 repairs: two rows offered a second grammatical passive.

Row 21 "Please help me" also had "Let me be helped", which is the imperative
passive of "Help me" and drops the please the stem asks for; row 30 "She told me
a story" also had "A story was told me by her", which British usage allows. Both
distractors become forms that cannot stand, so each row has one answer.
"""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/grammar/voice-change/'
     'question-001.json')

OPTION = {
    (21, 0): ('Let me be help.', 'মোক সহায় কৰা হওক (help ভুল ৰূপ)'),
    (30, 1): ('A story is told me by her.', 'তাইৰ দ্বাৰা এটা কাহিনী মোক কোৱা হয় (কাল ভুল)'),
}


def main():
    qs = json.load(open(P, encoding='utf8'))
    for (row, idx), (en, asm) in OPTION.items():
        qs[row]['options'][idx]['en'] = en
        qs[row]['options'][idx]['as'] = asm
    render.save(P, qs)
    print('repaired', len(OPTION), 'options')


if __name__ == '__main__':
    main()
