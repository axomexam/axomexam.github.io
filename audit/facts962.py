"""Batch 962: merge the facts, the repair table and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/current-affairs/'
     'assam-india-current-affairs/question-001.json')
R, OPT, STEM, GLOSS, KEY = {}, {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


for _p in sorted(glob.glob('audit/f962_*.py')):
    R.update(_load(_p, 'f962_' + _p.split('_')[-1][:-3]).R)
_o = _load('audit/opt962.py', 'opt962')
OPT.update(_o.OPT)
STEM.update(_o.STEM)
KEY.update(_o.KEY)
for _g in ('audit/gloss961c.py', 'audit/gloss962a.py', 'audit/gloss962b.py', 'audit/gloss962c.py', 'audit/gloss962d.py'):
    GLOSS.update(_load(_g, _g.split('/')[-1][:-3]).GLOSS)

if __name__ == '__main__':
    import json as _j
    _n = len(_j.load(open(P, encoding='utf8')))
    _miss = sorted(set(range(_n)) - set(R))
    print('rows', len(R), 'missing', _miss[:20], 'opt', len(OPT), 'stems', len(STEM),
          'keys', len(KEY), 'glosses', len(GLOSS))
    _qs = _j.load(open(P, encoding='utf8'))
    _g = 0
    for _i, _q in enumerate(_qs):
        for _j2, _o2 in enumerate(_q['options']):
            if _j2 != _q['correct'] and _o2['en'] not in GLOSS:
                _g += 1
    print('distractors without a gloss:', _g)
