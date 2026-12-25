"""Batch 949: put the Assamese sense on every option word of the bank."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/vocabulary/error-detection/'
     'question-001.json')


def main():
    spec = importlib.util.spec_from_file_location('o', 'audit/opt949.py')
    om = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(om)
    qs = json.load(open(P, encoding='utf8'))
    missing = {}
    for i, q in enumerate(qs):
        for o in q['options']:
            if o['as'] in om.MAP:
                o['as'] = om.MAP[o['as']]
            elif o['as'] != o['en']:
                continue
            elif o['en'] in om.MAP:
                o['as'] = om.MAP[o['en']]
            else:
                missing.setdefault(o['en'], []).append(i)
    print('unmapped words:', missing)
    render.save(P, qs)
    left = sum(1 for q in qs for o in q['options'] if o['as'] == o['en'])
    print('options still English-only:', left)


if __name__ == '__main__':
    main()
