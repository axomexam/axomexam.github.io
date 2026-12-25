"""Batch 954: merge the park facts."""
import glob
import importlib.util

P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-geography/'
     'assam-national-parks/question-001.json')

R = {}


def _merge():
    for path in sorted(glob.glob('audit/f954_*.py')):
        spec = importlib.util.spec_from_file_location('f954_' + path.split('_')[-1][:-3], path)
        m = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(m)
        R.update(m.R)


_merge()

if __name__ == '__main__':
    print('rows', len(R), 'missing', sorted(set(range(110)) - set(R)))
