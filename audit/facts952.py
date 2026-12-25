"""Batch 952 facts: the roots behind each one-word substitution, 220 rows."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-english/vocabulary/one-word-substitution/'
     'question-001.json')

ROWS = {}
X = {}
C = {}


def _merge_parts():
    for path in sorted(glob.glob('audit/f952_*.py')):
        spec = importlib.util.spec_from_file_location('p952_' + path.split('_')[-1][:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        ROWS.update(mod.R)


_merge_parts()

if __name__ == '__main__':
    print(len(ROWS), 'rows; missing', sorted(set(range(220)) - set(ROWS)))
