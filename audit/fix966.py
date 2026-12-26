#!/usr/bin/env python3
"""Batch 966: the important days and dates bank.

Three jobs in one pass: the eleven rows whose wrong options were Arctic or
African animals (Polar bears, Camels, Penguins, Gorillas) get real Assam fauna;
two stems that asked something no page states (Raimona "named after a local
river", "closest to Dispur") are reworded to documented facts with the same
answer in the same slot; and every explanation is written from the park fact.
"""
import re
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/'
     'india-general-knowledge/india-rivers-mountains-states/question-001.json')

STEM, OPT, GLOSS, KEY = {}, {}, {}, {}

_DATE = re.compile(r'^\d{1,2} (January|February|March|April|May|June|July|August|September|'
                   r'October|November|December)( \d{4})?$')
_MONTHS = {'January', 'February', 'March', 'April', 'May', 'June', 'July', 'August',
           'September', 'October', 'November', 'December'}



_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def _ascii(text):
    return text.translate(_DIGITS)

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    dry = '--dry' in sys.argv
    facts = load('audit/facts966.py', 'facts966')
    STEM.update(facts.STEM)
    OPT.update(facts.OPT)
    KEY.update(facts.KEY)
    gloss = facts.GLOSS
    qs = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(qs):
        en, asm = facts.R[i]
        if i in STEM:
            q['q']['en'], q['q']['as'] = STEM[i]
        for idx, oen, oas in OPT.get(i, []):
            q['options'][idx]['en'] = oen
            q['options'][idx]['as'] = oas
        if i in KEY:
            q['correct'] = KEY[i]
        key = q['options'][q['correct']]
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        def en_g(w):
            if w in gloss:
                return '%s is %s' % (w, gloss[w][0])
            if w.replace(' ', '').replace('-', '').isdigit() and len(w) == 4:
                return '%s is another year in this list' % w
            if w.replace(' ', '').replace('-', '').isdigit():
                return '%s is another figure in this list' % w
            if _DATE.match(w):
                return '%s is another date in the calendar' % w
            if w.startswith('Last '):
                return '%s is another moving date' % w
            if w in _MONTHS:
                return '%s is another month of the year' % w
            return '%s does not fit this fact' % w

        def as_g(w):
            if w in gloss:
                return '%s — %s' % (w, gloss[w][1])
            if w.replace(' ', '').replace('-', '').isdigit() and len(w) == 4:
                return '%s এই তালিকাৰ আন এটা বছৰ' % w
            if w.replace(' ', '').replace('-', '').isdigit():
                return '%s এই তালিকাৰ আন এটা সংখ্যা' % w
            if _DATE.match(w):
                return '%s আন এটা তাৰিখ' % w
            if w.startswith('Last '):
                return '%s আন এটা সলনি হোৱা তাৰিখ' % w
            if w in _MONTHS:
                return '%s বছৰৰ আন এটা মাহ' % w
            return '%s এই কথাত নাখাটে' % w

        en_rej = '; '.join(en_g(w) for w in wrong)
        as_rej = '; '.join(as_g(w) for w in wrong)
        q['explanation']['en'] = (en.strip() + ' The other three are not this: ' + en_rej +
                                  ', so none of them answers the question. Check: \'%s\'.' % key['en'])
        q['explanation']['as'] = (asm.strip() + ' বাকী তিনিওটা এই কথা নকয়, আৰু সিহঁতৰ এটাও এই প্ৰশ্নৰ শুদ্ধ উত্তৰ নহয়: ' + as_rej +
                                  ', গতিকে এই তিনিওটা বাদ পৰে। পৰীক্ষা: \'%s\'।' % key['as'])
    for q in qs:
        q['q']['as'] = _ascii(q['q']['as'])
        q['explanation']['as'] = _ascii(q['explanation']['as'])
        for o in q['options']:
            o['as'] = _ascii(o['as'])
    print('rows written:', len(qs))
    if dry:
        for i in (1, 6, 78, 99, 104):
            print('\n[%d] %s' % (i, qs[i]['q']['en']))
            print('OPTS:', ' | '.join(o['en'] for o in qs[i]['options']))
            print('EN:', qs[i]['explanation']['en'])
            print('AS:', qs[i]['explanation']['as'])
    else:
        render.save(P, qs)
        print('written to', P)


if __name__ == '__main__':
    main()
