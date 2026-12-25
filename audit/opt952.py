"""Batch 952: merge the option gloss tables."""
import glob
import importlib.util

MAP = {}


def _merge():
    for path in sorted(glob.glob('audit/o952_*.py')):
        spec = importlib.util.spec_from_file_location('o952_' + path.split('_')[-1][:-3], path)
        mod = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(mod)
        MAP.update(mod.MAP)


_merge()

if __name__ == '__main__':
    import json
    P = ('data/exams/adre-grade-4/general-english/vocabulary/one-word-substitution/'
         'question-001.json')
    qs = json.load(open(P, encoding='utf8'))
    words = {o['en'] for q in qs for o in q['options']}
    print('glossed', len(MAP), 'of', len(words))
    print('missing:', sorted(words - set(MAP)))
