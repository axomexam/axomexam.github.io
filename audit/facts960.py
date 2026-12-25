"""Batch 960: merge the facts, the option repair table, the key fixes and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assam-freedom-struggle/question-001.json')
R, OPT, STEM, GLOSS, KEY = {}, {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


for _p in sorted(glob.glob('audit/f960_*.py')):
    R.update(_load(_p, 'f960_' + _p.split('_')[-1][:-3]).R)
_o = _load('audit/opt960.py', 'opt960')
OPT.update(_o.OPT)
STEM.update(_o.STEM)
KEY.update(_o.KEY)
GLOSS.update(_load('audit/gloss960.py', 'gloss960').GLOSS)

if __name__ == '__main__':
    import json as _j
    _n = len(_j.load(open(P, encoding='utf8')))
    print('rows', len(R), 'missing', sorted(set(range(_n)) - set(R)),
          'opt', len(OPT), 'stems', len(STEM), 'keys', len(KEY), 'glosses', len(GLOSS))
