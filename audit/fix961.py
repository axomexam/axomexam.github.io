#!/usr/bin/env python3
"""Batch 961: repair the Assam national parks bank.

Three jobs in one pass: the eleven rows whose wrong options were Arctic or
African animals (Polar bears, Camels, Penguins, Gorillas) get real Assam fauna;
two stems that asked something no page states (Raimona "named after a local
river", "closest to Dispur") are reworded to documented facts with the same
answer in the same slot; and every explanation is written from the park fact.
"""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'yandabo-british-rule/question-001.json')

STEM, OPT, GLOSS, KEY = {}, {}, {}, {}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def main():
    dry = '--dry' in sys.argv
    facts = load('audit/facts961.py', 'facts961')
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
            if w.replace(' ', '').replace('-', '').isdigit():
                return '%s is another year in this list' % w
            return '%s does not fit this fact' % w

        def as_g(w):
            if w in gloss:
                return '%s — %s' % (w, gloss[w][1])
            if w.replace(' ', '').replace('-', '').isdigit():
                return '%s এই তালিকাৰ আন এটা বছৰ' % w
            return '%s এই কথাত নাখাটে' % w

        en_rej = '; '.join(en_g(w) for w in wrong)
        as_rej = '; '.join(as_g(w) for w in wrong)
        q['explanation']['en'] = (en.strip() + ' The other three are not this: ' + en_rej +
                                  ', so none of them answers the question. Check: \'%s\'.' % key['en'])
        q['explanation']['as'] = (asm.strip() + ' বাকী তিনিওটা এই কথা নকয়: ' + as_rej +
                                  ', গতিকে সিহঁতৰ এটাও উত্তৰ নহয়। পৰীক্ষা: \'%s\'।' % key['as'])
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
