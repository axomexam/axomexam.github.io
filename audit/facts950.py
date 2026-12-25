"""Batch 950 facts: the passive voice bank, 70 rows.

Each part module supplies R (row -> (en, as, kind, (article, quote))), X
(row -> (en, as) rejection override) and C (row -> (en, as) check override).
"""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-english/vocabulary/fill-in-the-blanks/'
     'question-001.json')

ROWS = {}
X = {}
C = {}


def _merge_parts():
    for path in sorted(glob.glob('audit/f950_*.py')):
        spec = importlib.util.spec_from_file_location('p950_' + path.split('_')[-1][:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        ROWS.update(getattr(mod, 'R', {}))
        X.update(getattr(mod, 'X', {}))
        C.update(getattr(mod, 'C', {}))


_merge_parts()
