"""Batch 970: the fact table the close script reads.

An odd-one-out item has no prose fact, so each entry is the geometric rule that decides the row: the number
of strokes in the drawing, the key outline, and the fact that the three other outlines are not in it.
The text comes from the verified file, which is written by audit/mkverified970.py.
"""
import json

P = ('data/exams/adre-grade-4/logical-reasoning/non-verbal-reasoning/figure-classification/'
     'question-001.json')
VER = ('audit/verified-adre-grade-4-logical-reasoning-non-verbal-reasoning-figure-classification-'
       'question-001.json')

_rows = json.load(open(VER, encoding='utf8'))['rows']
R = {i: (r['rule'], r['rule']) for i, r in enumerate(_rows)}
STEM = {}
OPT = {}
KEY = {}
GLOSS = {}

if __name__ == '__main__':
    print('rows', len(R), 'glosses', len(GLOSS))
