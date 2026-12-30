#!/usr/bin/env python3
"""Merge the hand written facts for the Indian governance bank and write them into the file."""
import importlib.util as u
import json
import sys


def load(path, name):
    s = u.spec_from_file_location(name, path)
    m = u.module_from_spec(s)
    s.loader.exec_module(m)
    return m.R


E = {}
for f in ('audit/gkdata-1372.py', 'audit/gk2-1372.py', 'audit/gk3-1372.py', 'audit/gk4-1372.py', 'audit/gk5-1372.py', 'audit/gk6-1372.py'):
    E.update(load(f, f.replace('/', '_').replace('.py', '')))

if __name__ == '__main__':
    P = 'data/exams/dhs-dme-technical/general-knowledge/india-gk/indian-governance/question-001.json'
    qs = json.load(open(P, encoding='utf8'))
    D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
    for i, q in enumerate(qs):
        if i in E:
            en, as_ = E[i]
            q['explanation'] = {'en': en, 'as': as_.translate(D)}
    import render
    render.save(P, qs)
    print('written', len(E), 'of', len(qs))
    short = [i for i, q in enumerate(qs)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print('short now', len(short), short[:10])
