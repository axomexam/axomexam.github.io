"""Batch 947 repairs: remove the second grammatical completion on 22 rows.

Written as three tables, because each repair is one of three kinds and the
report has to say which:
  STEM   - the sentence gained a time anchor, so only one tense is grammatical;
  OPTION - a distractor that also fitted was replaced by a form that cannot fit;
  KEY    - the keyed option moved to the form the anchored sentence needs.
Nothing is deleted: every row keeps four options and its question.
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/grammar/tenses-rules/'
     'question-001.json')

STEM = {
    20: 'Choose the correct option: The children ___ in the garden at the moment.',
    23: 'Choose the correct option: It ___ raining outside now.',
    24: 'Choose the correct option: We ___ for the bus now.',
    25: 'Choose the correct option: Mother ___ dinner in the kitchen at this moment.',
    34: 'Choose the correct option: She ___ her keys, so she cannot open the door.',
    35: 'Choose the correct option: The train ___ just left, so we must hurry.',
    37: 'Choose the correct option: He ___ completed his homework, so he is free now.',
    69: 'Choose the correct option: She ___ finished her work before going out yesterday.',
    72: 'Choose the correct option: He ___ not eaten anything before the meeting yesterday.',
    77: 'Choose the correct option: They ___ been playing since morning before the rain came.',
    80: 'Choose the correct option: I ___ been reading since 3 o\'clock before he called.',
    87: 'Choose the correct option: He ___ not help you tomorrow.',
    88: 'Choose the correct option: ___ you come with me tomorrow?',
    100: 'Choose the correct option: He said that he ___ ill at that time.',
}

# (row, index) -> new English option. A past form that also completed the sentence
# becomes a non-finite or auxiliary form that cannot stand in the blank.
OPTION = {
    (1, 2): 'raised',      # rose also completed "The sun ___ in the east"
    (2, 2): 'drunk',       # drank read as a habitual past
    (3, 1): 'to boil',
    (4, 2): 'to play',
    (5, 1): 'to work',
    (6, 1): 'done',        # did also completed the sentence
    (9, 2): 'to leave',
    (10, 1): 'to brush',
    (11, 2): 'flown',
    (12, 1): 'gone',
    (13, 1): 'to revise',
    (14, 1): 'to work',
    (20, 1): 'to play',    # play also completed "The children ___ in the garden"
    (29, 1): 'was',        # had just arrived is a full sentence too
    (58, 3): 'be',
    (63, 2): 'have slept',  # while I slept also completed the sentence
    (64, 2): 'be',
    (70, 0): 'were',       # had never seen is a full sentence too
    (82, 0): 'was',        # shall is as correct as will
    (83, 0): 'done',       # emphatic did come is also grammatical
}

AS_STEM = {
    20: 'শুদ্ধ বিকল্পটো বাছনি কৰক: The children ___ in the garden at the moment.',
    23: 'শুদ্ধ বিকল্পটো বাছনি কৰক: It ___ raining outside now.',
    24: 'শুদ্ধ বিকল্পটো বাছনি কৰক: We ___ for the bus now.',
    25: 'শুদ্ধ বিকল্পটো বাছনি কৰক: Mother ___ dinner in the kitchen at this moment.',
    34: 'শুদ্ধ বিকল্পটো বাছনি কৰক: She ___ her keys, so she cannot open the door.',
    35: 'শুদ্ধ বিকল্পটো বাছনি কৰক: The train ___ just left, so we must hurry.',
    37: 'শুদ্ধ বিকল্পটো বাছনি কৰক: He ___ completed his homework, so he is free now.',
    69: 'শুদ্ধ বিকল্পটো বাছনি কৰক: She ___ finished her work before going out yesterday.',
    72: 'শুদ্ধ বিকল্পটো বাছনি কৰক: He ___ not eaten anything before the meeting yesterday.',
    77: 'শুদ্ধ বিকল্পটো বাছনি কৰক: They ___ been playing since morning before the rain came.',
    80: 'শুদ্ধ বিকল্পটো বাছনি কৰক: I ___ been reading since 3 o\'clock before he called.',
    87: 'শুদ্ধ বিকল্পটো বাছনি কৰক: He ___ not help you tomorrow.',
    88: 'শুদ্ধ বিকল্পটো বাছনি কৰক: ___ you come with me tomorrow?',
    100: 'শুদ্ধ বিকল্পটো বাছনি কৰক: He said that he ___ ill at that time.',
}

KEY = {}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def apply():
    opt = load('audit/opt947.py', 'opt947')
    qs = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(qs):
        if i in STEM:
            q['q']['en'] = STEM[i]
            q['q']['as'] = AS_STEM[i]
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
