"""Batch 953: merge the target tables and the distractor pool."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-english/vocabulary/synonyms-antonyms/'
     'question-001.json')

T = {}
POOL = {}


def _load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def _merge():
    POOL.update(_load('audit/pool953.py', 'pool953').POOL)
    for path in sorted(glob.glob('audit/f953_*.py')):
        T.update(_load(path, 'f953_' + path.split('_')[-1][:-3]).T)


_merge()

if __name__ == '__main__':
    print('targets', len(T), 'pool', len(POOL))
