#!/usr/bin/env python3
"""Batch 1254 repairs: four stems printed their own answer as a number.

crosscheck rule A reported rows 23, 59, 66 and 70 because the answer value also stood in the stem as a
capital (₹10,000 against ₹10,000, ₹6,000 against ₹6,000, and so on), so a reader could copy the number
instead of computing it. The capital figures are changed to keep the same method and the same kind of
answer without the leak; row 66's options follow the new total, and the key stays on ₹9,000.

Row 66 was: capitals 5,000 : 7,000 : 8,000 and total ₹20,000, so A's share ₹5,000 equalled his capital.
Now the total is ₹36,000, so A gets ₹9,000, while B's ₹12,600 and C's ₹14,400 become the wrong options.
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/mathematics/partnership/question-001.json'

STEMS = {
    23: ('A starts a business with ₹12,000. After 6 months B joins with ₹24,000. If the profit at the end of the year is ₹20,000, the share of A is:',
         'A এ ₹12,000 ৰে এটা ব্যৱসায় আৰম্ভ কৰে। 6 মাহৰ পিছত B এ ₹24,000 ৰে যোগ দিয়ে। বছৰৰ শেষত লাভ ₹20,000 হ\'লে A ৰ অংশ হ\'ল:'),
    59: ("A and B invest ₹8,000 and ₹12,000. If A's share of the profit is ₹2,400, the total profit is:",
         'A আৰু B এ ₹8,000 আৰু ₹12,000 বিনিয়োগ কৰে। A ৰ লাভৰ অংশ ₹2,400 হ\'লে মুঠ লাভ হ\'ল:'),
    66: ('A, B and C invest ₹5,000, ₹7,000 and ₹8,000. If the total profit is ₹36,000, the share of A is:',
         'A, B আৰু C এ ₹5,000, ₹7,000 আৰু ₹8,000 বিনিয়োগ কৰে। মুঠ লাভ ₹36,000 হ\'লে A ৰ অংশ হ\'ল:'),
    70: ("A and B invest ₹18,000 and ₹12,000. If A's share of the profit is ₹6,000, the total profit is:",
         'A আৰু B এ ₹18,000 আৰু ₹12,000 বিনিয়োগ কৰে। A ৰ লাভৰ অংশ ₹6,000 হ\'লে মুঠ লাভ হ\'ল:'),
}

OPTIONS = {66: ['₹9,000', '₹12,600', '₹14,400', '₹6,000']}


def main():
    qs = json.load(open(P, encoding='utf8'))
    for i, (en, as_) in STEMS.items():
        qs[i]['q']['en'] = en
        qs[i]['q']['as'] = as_
    for i, texts in OPTIONS.items():
        for opt, text in zip(qs[i]['options'], texts):
            opt['en'] = text
            opt['as'] = text
    render.save(P, qs)
    print(f'stems repaired at {sorted(STEMS)}, options replaced at {sorted(OPTIONS)}')


if __name__ == '__main__':
    main()
