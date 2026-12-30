#!/usr/bin/env python3
"""Write the rebuilt explanations for the world geography bank (batch 1377)."""
import importlib.util as u
import json

FILES = ('audit/geo1-1377.py', 'audit/geo2-1377.py', 'audit/geo3-1377.py', 'audit/geo4-1377.py', 'audit/geo5-1377.py', 'audit/geo6-1377.py', 'audit/geo7-1377.py', 'audit/geo8-1377.py')
P = 'data/exams/dhs-dme-technical/general-knowledge/world-gk/world-geography/question-001.json'


def load(path):
    s = u.spec_from_file_location('m' + path[8:-3].replace('-', '_'), path)
    m = u.module_from_spec(s)
    s.loader.exec_module(m)
    return m


E, T, S, N, X = {}, {}, {}, {}, {}
for f in FILES:
    m = load(f)
    E.update(getattr(m, 'R', {}))
    T.update(getattr(m, 'T', {}))
    S.update(getattr(m, 'S', {}))
    N.update(getattr(m, 'N', {}))
    X.update(getattr(m, 'X', {}))

if __name__ == '__main__':
    qs = json.load(open(P, encoding='utf8'))
    D = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')
    for i, q in enumerate(qs):
        if i in S:
            en, as_, opts, correct = S[i]
            q['q'] = {'en': en, 'as': as_.translate(D)}
            q['options'] = [{'en': a, 'as': b.translate(D)} for a, b in opts]
            q['correct'] = correct
        if i in N:
            q['q'] = {'en': N[i][0], 'as': N[i][1].translate(D)}
        if i in E:
            en, as_ = E[i]
            if i in X:
                en = en + ' ' + X[i]
            if i in T:
                as_ = as_ + ' ' + T[i]
            q['explanation'] = {'en': en, 'as': as_.translate(D)}
    import render
    render.save(P, qs)
    print('written', len(E), 'of', len(qs), 'repairs', len(S))
