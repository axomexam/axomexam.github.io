#!/usr/bin/env python3
"""Write the hand written explanations for the Indian history bank."""
import importlib.util as u
import json

FILES = ('audit/hist1-1373.py', 'audit/hist2-1373.py', 'audit/hist3-1373.py',
         'audit/hist4-1373.py', 'audit/hist5-1373.py', 'audit/hist6-1373.py', 'audit/hist7-1373.py', 'audit/hist8-1373.py',
         'audit/hist9-1373.py', 'audit/hist10-1373.py', 'audit/hist11-1373.py',
         'audit/hist12-1373.py', 'audit/hist13-1373.py', 'audit/hist14-1373.py',
         'audit/hist15-1373.py', 'audit/hist16-1373.py',
         'audit/hist17-1373.py', 'audit/hist18-1373.py', 'audit/hist19-1373.py', 'audit/hist20-1373.py')
P = 'data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-history/question-001.json'


def load(path):
    s = u.spec_from_file_location('m' + path[-8:-3].replace('-', '_'), path)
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
    short = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35
             or len(q['explanation']['as'].split()) < 35]
    print('thin rows', len(short), short[:8])
