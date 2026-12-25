"""Batch 959: merge the facts, the option repair table, the key fixes and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assam-folk-culture/question-001.json')
R, OPT, STEM, GLOSS, KEY = {}, {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


for _p in sorted(glob.glob('audit/f959_*.py')):
    R.update(_load(_p, 'f959_' + _p.split('_')[-1][:-3]).R)
_o = _load('audit/opt959.py', 'opt959')
OPT.update(_o.OPT)
STEM.update(_o.STEM)
KEY.update(_o.KEY)
GLOSS.update(_load('audit/gloss959.py', 'gloss959').GLOSS)

if __name__ == '__main__':
    print('rows', len(R), 'missing', sorted(set(range(150)) - set(R)),
          'opt', len(OPT), 'stems', len(STEM), 'keys', len(KEY), 'glosses', len(GLOSS))
