"""Batch 946 repairs: tense ambiguity, a proverb, and the Assamese options.

Five rows could be completed correctly by two options, because a past-tense
distractor also fitted the sentence. Each is repaired in place: the stem pins
the tense, or the stray distractor becomes a form that cannot stand alone.
Nothing is deleted; the option count stays four on every row.
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/grammar/subject-verb-agreement/'
     'question-001.json')

STEM = {
    3: ("Choose the correct option: One of my friends ___ in London now.",
        "শুদ্ধ বিকল্পটো বাছনি কৰক: One of my friends ___ in London now."),
    29: ("Choose the correct option: Neither of them ___ invited to the party yesterday.",
         "শুদ্ধ বিকল্পটো বাছনি কৰক: Neither of them ___ invited to the party yesterday."),
    40: ("Complete the proverb: Slow and steady ___ the race.",
         "প্ৰবচনটো সম্পূৰ্ণ কৰক: Slow and steady ___ the race."),
    48: ("Choose the correct option: A large number of people ___ the meeting yesterday.",
         "শুদ্ধ বিকল্পটো বাছনি কৰক: A large number of people ___ the meeting yesterday."),
}

OPTION = {
    (1, 3): 'been',
}

KEY = {29: 1}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def apply():
    opt = load('audit/opt946.py', 'opt946')
    qs = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(qs):
        if i in STEM:
            q['q']['en'], q['q']['as'] = STEM[i]
        for (row, idx), text in OPTION.items():
            if row == i:
                q['options'][idx]['en'] = text
        for o in q['options']:
            gloss = opt.MAP.get(o['en'])
            if gloss:
                o['as'] = gloss
        if i in KEY:
            q['correct'] = KEY[i]
    return qs


if __name__ == '__main__':
    import sys
    sys.path.insert(0, 'audit')
    import render
    qs = apply()
    render.save(P, qs)
    print('wrote', P, len(qs))
