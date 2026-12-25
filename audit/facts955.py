"""Batch 955: merge the facts, the option repair table and the glosses."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/'
     'assam-natural-resources/question-001.json')
R, OPT, STEM, GLOSS = {}, {}, {}, {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _merge():
    for path in sorted(glob.glob('audit/f955_*.py')):
        R.update(_load(path, 'f955_' + path.split('_')[-1][:-3]).R)
    o = _load('audit/opt955.py', 'opt955')
    OPT.update(o.OPT)
    STEM.update(o.STEM)
    GLOSS.update(_load('audit/gloss955.py', 'gloss955').GLOSS)


_merge()

if __name__ == '__main__':
    print('rows', len(R), 'missing', sorted(set(range(110)) - set(R)),
          'opt rows', len(OPT), 'stems', len(STEM), 'glosses', len(GLOSS))
