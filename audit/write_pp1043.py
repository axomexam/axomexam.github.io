"""Batch 1043: rewrite the books-and-authors explanations and give every Latin-only option Assamese text."""
import glob
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'books-authors/question-001.json')

AS = re.compile('[\u0980-\u09FF]')


def load():
    out = {}
    for p in sorted(glob.glob('audit/pp1043/g0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        out.update(ns['EXPL'])
    ns = {}
    exec(open('audit/pp1043/opt_as.py', encoding='utf8').read(), ns)
    return out, ns['OPT_AS']


def main():
    qs = json.load(open(F, encoding='utf8'))
    expl, opt_as = load()
    assert len(expl) == len(qs), (len(expl), len(qs))
    for i, q in enumerate(qs):
        en, asm = expl[i]
        q['explanation'] = {'en': en, 'as': asm}
        for opt in q['options']:
            if opt['as'] == opt['en'] and not AS.search(opt['as']):
                if opt['en'] not in opt_as:
                    raise SystemExit(f'row {i}: no Assamese text for {opt["en"]!r}')
                opt['as'] = opt_as[opt['en']]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
