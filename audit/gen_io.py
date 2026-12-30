#!/usr/bin/env python3
"""Write the hand written explanations for the international organisations bank."""
import importlib.util as u
import json

FILES = ('audit/io1-1375.py', 'audit/io2-1375.py', 'audit/io3-1375.py', 'audit/io4-1375.py', 'audit/io5-1375.py', 'audit/io6-1375.py', 'audit/io7-1375.py', 'audit/io8-1375.py')
P = 'data/exams/dhs-dme-technical/general-knowledge/world-gk/international-organizations/question-001.json'


def load(path):
    s = u.spec_from_file_location('m' + path[8:-3].replace('-', '_'), path)
    m = u.module_from_spec(s)
    s.loader.exec_module(m)
    return m


E, FIX = {}, {}
for f in FILES:
    m = load(f)
    E.update(m.R)
    FIX.update(getattr(m, 'S', {}))

if __name__ == '__main__':
    qs = json.load(open(P, encoding='utf8'))
    D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
    for i, q in enumerate(qs):
        if i in FIX:
            stem_en, stem_as, opts, correct = FIX[i]
            q['q'] = {'en': stem_en, 'as': stem_as}
            q['options'] = [{'en': a, 'as': b} for a, b in opts]
            q['correct'] = correct
        if i in E:
            en, as_ = E[i]
            q['explanation'] = {'en': en, 'as': as_.translate(D)}
    import render
    render.save(P, qs)
    print('written', len(E), 'of', len(qs), 'repairs', len(FIX))
