"""Batch 947 facts: subject-verb agreement, 50 rows.

Each part module supplies R (row -> (en, as, kind, (article, quote))), X
(row -> (en, as) rejection override) and C (row -> (en, as) check override).
"""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-english/grammar/tenses-rules/'
     'question-001.json')

ROWS = {}
X = {}
C = {}


def _merge_parts():
    for path in sorted(glob.glob('audit/f947_*.py')):
        spec = importlib.util.spec_from_file_location('p947_' + path.split('_')[-1][:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        ROWS.update(getattr(mod, 'R', {}))
        X.update(getattr(mod, 'X', {}))
        C.update(getattr(mod, 'C', {}))


_merge_parts()
