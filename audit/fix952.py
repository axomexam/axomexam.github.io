#!/usr/bin/env python3
"""Batch 952: write the one-word-substitution explanations and option glosses."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/vocabulary/one-word-substitution/'
     'question-001.json')
FACTS = 'audit/facts952.py'

REJECT_EN = [
    '{a}, {b} and {c} mean {ga}, {gb} and {gc}, so none of the three names this.',
    'The other three name something else: {a} is {ga}, {b} is {gb} and {c} is {gc}.',
    'None of the three fits: {a} means {ga}, {b} means {gb}, and {c} means {gc}.',
]
REJECT_AS = [
    '{a}, {b} আৰু {c} ৰ অৰ্থ {ga}, {gb} আৰু {gc}, গতিকে তিনিওটাৰ এটাও এইটো নহয়।',
    'বাকী তিনিটাই বেলেগ কথা কয়: {a} — {ga}, {b} — {gb} আৰু {c} — {gc}।',
    'তিনিওটাৰ এটাও নিমিলে: {a} মানে {ga}, {b} মানে {gb}, {c} মানে {gc}।',
]


def load(path, name='m'):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def build_glosses(qs):
    """English gloss of any option: its own row's definition if it is a key
    somewhere in the bank, otherwise the supplied table."""
    from_def = {}
    for q in qs:
        stem = q['q']['en']
        if stem.endswith('is called —'):
            stem = stem[:-len('is called —')].strip()
        from_def[q['options'][q['correct']]['en']] = stem[0].lower() + stem[1:]
    extra = load('audit/en952.py', 'en').EN
    asmap = load('audit/opt952.py', 'opt').MAP

    def en(word):
        return from_def.get(word) or extra[word]

    def asm(word):
        return asmap[word]

    return en, asm


def compose(i, q, row, en_gloss, as_gloss):
    f_en, f_as = row[0], row[1]
    key = q['options'][q['correct']]
    wrong = [q['options'][j]['en'] for j in range(len(q['options'])) if j != q['correct']]
    rej_en = REJECT_EN[i % 3].format(a=wrong[0], b=wrong[1], c=wrong[2],
                                     ga=en_gloss(wrong[0]), gb=en_gloss(wrong[1]),
                                     gc=en_gloss(wrong[2]))
    rej_as = REJECT_AS[i % 3].format(a=wrong[0], b=wrong[1], c=wrong[2],
                                     ga=as_gloss(wrong[0]), gb=as_gloss(wrong[1]),
                                     gc=as_gloss(wrong[2]))
    en = ' '.join([f_en.strip(), rej_en, "Check: '%s = %s'." % (key['en'], en_gloss(key['en']))])
    # The Assamese side carries the same three parts as the English: the root,
    # the three rejections, and the sense the definition is asking for.
    ask_as = 'সংজ্ঞাটোৱে বিচৰা লোক বা বস্তুটো হ\'ল %s।' % key['as']
    asm = ' '.join([f_as.strip(), rej_as, ask_as,
                    "পৰীক্ষা: '%s = %s'।" % (key['en'], key['as'])])
    return en, asm


def main():
    dry = '--dry' in sys.argv
    facts = load(FACTS, 'f')
    qs = json.load(open(P, encoding='utf8'))
    en_gloss, as_gloss = build_glosses(qs)
    asmap = load('audit/opt952.py', 'opt').MAP
    for q in qs:
        for o in q['options']:
            o['as'] = asmap[o['en']]
    for i, q in enumerate(qs):
        en, asm = compose(i, q, facts.ROWS[i], en_gloss, as_gloss)
        q['explanation']['en'] = en
        q['explanation']['as'] = asm
    print('rows written:', len(qs))
    if dry:
        for i in (0, 100, 219):
            print('\n[%d]\nEN: %s\nAS: %s' % (i, qs[i]['explanation']['en'], qs[i]['explanation']['as']))
    else:
        render.save(P, qs)
        print('written to', P)


if __name__ == '__main__':
    main()
