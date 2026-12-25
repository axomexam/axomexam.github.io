"""Batch 951 facts: idiom meanings, 155 rows.

Each part module supplies R (row -> (en, as, kind, (article, quote))).
"""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-english/vocabulary/idioms-phrases/'
     'question-001.json')

ROWS = {}
X = {}
C = {}


def _merge_parts():
    for path in sorted(glob.glob('audit/f951_*.py')):
        spec = importlib.util.spec_from_file_location('p951_' + path.split('_')[-1][:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        for row, val in mod.R.items():
            ROWS[row] = val
        X.update(getattr(mod, 'X', {}))
        C.update(getattr(mod, 'C', {}))


_merge_parts()

if __name__ == '__main__':
    print(len(ROWS), 'rows', sorted(set(range(155)) - set(ROWS)))
