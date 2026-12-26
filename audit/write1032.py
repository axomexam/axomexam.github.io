"""Batch 1032: rewrite every biology explanation from its own stem and key."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/general-science/'
     'biology-human-body-nutrition/question-001.json')


def load():
    facts = {}
    for p in sorted(glob.glob('audit/bio1032/g0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        facts.update(ns['FACTS'])
    return facts


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = load()
    assert len(facts) == len(qs), (len(facts), len(qs))
    spelled = {'HIV': 'এইচ আই ভি', 'DNA': 'ডি এন এ', 'RNA': 'আৰ এন এ'}
    for i, q in enumerate(qs):
        en, asm = facts[i]
        q['explanation'] = {'en': en, 'as': asm}
        for o in q['options']:
            if o['as'].strip() == o['en'].strip() and o['en'].strip() in spelled:
                o['as'] = spelled[o['en'].strip()]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
