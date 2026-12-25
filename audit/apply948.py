"""Batch 948: put the Assamese gloss on every option, keeping the key in place."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/grammar/voice-change/'
     'question-001.json')


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    opt = load('audit/opt948.py', 'opt948')
    qs = json.load(open(P, encoding='utf8'))
    missing = []
    for i, q in enumerate(qs):
        gloss = opt.GLOSS.get(i)
        if not gloss or len(gloss) != len(q['options']):
            missing.append((i, len(gloss or []), len(q['options'])))
            continue
        for o, text in zip(q['options'], gloss):
            o['as'] = text
    print('rows glossed', len(qs) - len(missing), 'missing', missing)
    render.save(P, qs)


if __name__ == '__main__':
    main()
