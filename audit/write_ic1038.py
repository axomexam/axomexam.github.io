"""Batch 1038: rewrite every explanation in the Indian Constitution bank from its stem."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'indian-constitution/question-001.json')

STEM_FIX = {
    0: ('Which of the following correctly completes the statement: "The right to move courts for '
        'enforcement of Articles 20 and 21 cannot be suspended ___"?'),
    45: ('Which Article itself says that the right to constitutional remedies shall not be suspended '
         'except as otherwise provided for by this Constitution?'),
}

OPTS_ALL = {
    0: [('except during a financial emergency', 'বিত্তীয় জৰুৰীকালীনৰ সময়ত বাহিৰে'),
        ("except during President's rule", 'ৰাষ্ট্ৰপতি শাসনৰ সময়ত বাহিৰে'),
        ('except during an election', 'নিৰ্বাচনৰ সময়ত বাহিৰে'),
        ('even during a national emergency', 'ৰাষ্ট্ৰীয় জৰুৰীকালীন অৱস্থাতো')],
}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/ai1038/g*.py')):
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
        if i in STEM_FIX:
            q['q']['en'] = STEM_FIX[i]
        if i in OPTS_ALL:
            q['options'] = [{'en': e, 'as': a} for e, a in OPTS_ALL[i]]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
