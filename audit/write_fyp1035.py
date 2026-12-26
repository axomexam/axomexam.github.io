"""Batch 1035: rewrite every explanation in the five-year-plans bank from its own stem."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-geography-economy/'
     'five-year-plans-niti-aayog/question-001.json')


SPELL = {
    'MGNREGA': 'মহাত্মা গান্ধী ৰাষ্ট্ৰীয় গ্ৰাম্য নিয়োগ নিশ্চয়তা আইন (MGNREGA)',
    'GST': 'সামগ্ৰী আৰু সেৱা কৰ (GST)',
    'PMJDY': 'প্ৰধানমন্ত্ৰী জন ধন যোজনা (PMJDY)',
}


OPT_FIX = {
    28: (0, 'secondary sector', 'দ্বিতীয় ক্ষেত্ৰ'),
    34: (2, 'Blue Revolution', 'নীলা বিপ্লৱ'),
    36: (0, 'Golden Revolution', 'সোণালী বিপ্লৱ'),
    136: (0, 'increases', 'বাঢ়ে'),
}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/fyp1035/f0*.py')):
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
        for o in q['options']:
            if o['en'].strip() in SPELL:
                o['as'] = SPELL[o['en'].strip()]
        if i in OPT_FIX:
            j, en2, as2 = OPT_FIX[i]
            q['options'][j] = {'en': en2, 'as': as2}
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
