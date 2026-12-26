"""Batch 966: merge the facts, the repair table and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/india-general-knowledge/'
     'india-rivers-mountains-states/question-001.json')
R, OPT, STEM, GLOSS, KEY = {}, {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


for _p in sorted(glob.glob('audit/f966_*.py')):
    R.update(_load(_p, 'f966' + _p.split('f966_')[-1][:-3]).R)
_o = _load('audit/opt966.py', 'opt966')
OPT.update(_o.OPT)
STEM.update(_o.STEM)
KEY.update(_o.KEY)
for _g in ('audit/gloss961c.py', 'audit/gloss962a.py', 'audit/gloss962b.py',
           'audit/gloss962c.py', 'audit/gloss962d.py', 'audit/gloss963.py',
           'audit/gloss963b.py', 'audit/gloss963c.py', 'audit/gloss964.py', 'audit/opt966.py', 'audit/gloss966a.py', 'audit/gloss966b.py', 'audit/gloss966c.py'):
    try:
        GLOSS.update(_load(_g, _g.split('/')[-1][:-3]).GLOSS)
    except FileNotFoundError:
        pass

if __name__ == '__main__':
    import json as _j
    _n = len(_j.load(open(P, encoding='utf8')))
    print('rows', len(R), 'missing', sorted(set(range(_n)) - set(R))[:20], 'glosses', len(GLOSS))
    _qs = _j.load(open(P, encoding='utf8'))
    _miss = {}
    for _i, _q in enumerate(_qs):
        for _k, _o in enumerate(_q['options']):
            if _k != _q['correct'] and _o['en'] not in GLOSS:
                _miss.setdefault(_o['en'], []).append(_i)
    print('unglossed', len(_miss))
    print(' | '.join(sorted(_miss)))
