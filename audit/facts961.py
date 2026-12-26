"""Batch 961: merge the facts, the repair table and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'yandabo-british-rule/question-001.json')
R, OPT, STEM, GLOSS, KEY = {}, {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


for _p in sorted(glob.glob('audit/f961_*.py')):
    R.update(_load(_p, 'f961_' + _p.split('_')[-1][:-3]).R)
_o = _load('audit/opt961.py', 'opt961')
OPT.update(_o.OPT)
STEM.update(_o.STEM)
KEY.update(_o.KEY)
for _g in ('audit/gloss961a.py', 'audit/gloss961b.py', 'audit/gloss961c.py'):
    GLOSS.update(_load(_g, _g.split('/')[-1][:-3]).GLOSS)

if __name__ == '__main__':
    import json as _j
    _n = len(_j.load(open(P, encoding='utf8')))
    _miss = sorted(set(range(_n)) - set(R))
    print('rows', len(R), 'missing', _miss[:20], 'opt', len(OPT), 'stems', len(STEM),
          'keys', len(KEY), 'glosses', len(GLOSS))
