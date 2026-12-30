#!/usr/bin/env python3
"""Write the hand written explanations for the international organisations bank."""
import importlib.util as u
import json

FILES = ('audit/io1-1375.py', 'audit/io2-1375.py')
P = 'data/exams/dhs-dme-technical/general-knowledge/world-gk/international-organizations/question-001.json'


def load(path):
    s = u.spec_from_file_location('m' + path[8:-3].replace('-', '_'), path)
    m = u.module_from_spec(s)
    s.loader.exec_module(m)
    return m.R


E = {}
for f in FILES:
    E.update(load(f))

if __name__ == '__main__':
    qs = json.load(open(P, encoding='utf8'))
    D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
    for i, q in enumerate(qs):
        if i in E:
            en, as_ = E[i]
            q['explanation'] = {'en': en, 'as': as_.translate(D)}
    import render
    render.save(P, qs)
    print('written', len(E), 'of', len(qs))
