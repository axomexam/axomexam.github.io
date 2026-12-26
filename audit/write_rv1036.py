"""Batch 1036: rewrite every explanation in the rivers, mountains and crops bank from its stem."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-geography-economy/'
     'rivers-mountains-crops/question-001.json')

OPT_FIX = {
    180: (0, 'Coffee', 'কফি'),
    183: (3, 'Wheat', 'ঘেঁহু'),
    186: (2, 'Tea', 'চাহ'),
    187: (3, 'Black pepper', 'ক’লা মৰিচ'),
    190: (2, 'Rice', 'ধান'),
    202: (2, 'Pulses', 'দাইল'),
    204: (0, 'Mustard', 'সৰিয়হ'),
}

OPTS_ALL = {
    148: [('Gangotri', 'গংগোত্ৰী'), ('Yamunotri', 'যমুনোত্ৰী'), ('Zemu', 'জেমু'), ('Pindari', 'পিণ্ডাৰী')],
    189: [('Cotton', 'কপাহ'), ('Jute', 'পাট'), ('Silk', 'ৰেচম'), ('Wool', 'ঊণ')],
}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/rv1036/g0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        facts.update(ns['FACTS'])
    return facts


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = load()
    assert len(facts) == len(qs), (len(facts), len(qs))
    for i, q in enumerate(qs):
        en, asm = facts[i]
        q['explanation'] = {'en': en, 'as': asm}
        if i in OPT_FIX:
            j, en2, as2 = OPT_FIX[i]
            q['options'][j] = {'en': en2, 'as': as2}
        if i in OPTS_ALL:
            q['options'] = [{'en': e, 'as': a} for e, a in OPTS_ALL[i]]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
