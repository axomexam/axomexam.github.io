"""Batch 957: merge the facts, the option repair table, the key fixes and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'ahom-koch-kingdoms/question-001.json')
R, OPT, STEM, GLOSS, KEY = {}, {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


for _p in sorted(glob.glob('audit/f957_*.py')):
    R.update(_load(_p, 'f957_' + _p.split('_')[-1][:-3]).R)
_o = _load('audit/opt957.py', 'opt957')
OPT.update(_o.OPT)
STEM.update(_o.STEM)
KEY.update(_o.KEY)
GLOSS.update(_load('audit/gloss957.py', 'gloss957').GLOSS)

if __name__ == '__main__':
    print('rows', len(R), 'missing', sorted(set(range(150)) - set(R)),
          'opt', len(OPT), 'stems', len(STEM), 'keys', len(KEY), 'glosses', len(GLOSS))
