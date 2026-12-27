"""Batch 1114: write the 65 tense explanations and glosses from the signal the sentence carries."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1114  # noqa: E402

F = verify1114.F

TENSE_EN = {'pres-s': 'present simple', 'pres-base': 'present simple', 'pres-cont': 'present continuous',
            'pres': 'present', 'perf': 'present perfect', 'past': 'simple past', 'past-cont': 'past continuous',
            'past-perf': 'past perfect', 'past-perf-cont': 'past perfect continuous', 'fut': 'future',
            'fut-perf': 'future perfect', 'pp': 'past participle', 'aux-has': 'auxiliary has',
            'aux-have': 'auxiliary have', 'neutral': '-ing form without an auxiliary',
            'arr': 'present continuous for a plan', 'perf-cont': 'present perfect continuous',
            'fut-perf-cont': 'future perfect continuous'}
TENSE_AS = {'pres-s': 'সাধাৰণ বৰ্তমান', 'pres-base': 'সাধাৰণ বৰ্তমান', 'pres-cont': 'ঘটনমান বৰ্তমান',
            'pres': 'বৰ্তমান', 'perf': 'পূৰ্ণ বৰ্তমান', 'past': 'সাধাৰণ অতীত', 'past-cont': 'ঘটনমান অতীত',
            'past-perf': 'পূৰ্ণ অতীত', 'past-perf-cont': 'পূৰ্ণ ঘটনমান অতীত', 'fut': 'সাধাৰণ ভৱিষ্যৎ',
            'fut-perf': 'পূৰ্ণ ভৱিষ্যৎ', 'pp': 'past participle', 'aux-has': 'সহায়ক ক্ৰিয়া has',
            'aux-have': 'সহায়ক ক্ৰিয়া have', 'neutral': '-ing ৰূপ (সহায়ক ক্ৰিয়াবিহীন)',
            'arr': 'ঘটনমান বৰ্তমান (ভৱিষ্যৎৰ পৰিকল্পনা)', 'perf-cont': 'পূৰ্ণ ঘটনমান বৰ্তমান',
            'fut-perf-cont': 'পূৰ্ণ ঘটনমান ভৱিষ্যৎ'}
SIGNAL = [(r'has never ___', 'has never'), (r'___ never been', 'never been'), (r'___ never seen', 'never seen'),
          (r'by now', 'by now'), (r'look at', 'Look at the clouds'),
          (r'by next \w+|by 5 p\.m\. tomorrow', None), (r'by the time', 'By the time'),
          (r'before (?:the|we|he|she|they|i)\b', 'before'), (r'for (?:an hour|two hours) when', 'for two hours when'),
          (r'when|while', 'when'), (r'said that', 'said that'), (r'already', 'already'), (r'since \w+', 'since'),
          (r'this morning', 'this morning'), (r'cannot find', 'cannot find'),
          (r'for (?:ten years|a week|five years|three years)', 'for'),
          (r'yesterday', 'yesterday'), (r'last night', 'last night'), (r'last Sunday', 'last Sunday'),
          (r'last week', 'last week'), (r'last month', 'last month'), (r'at that time', 'at that time'),
          (r'tomorrow', 'tomorrow'), (r'next week', 'next week'), (r'next Sunday', 'next Sunday'),
          (r'next month', 'next month'), (r'\bnow\b', 'now'), (r'Look!', 'Look!'),
          (r'every day', 'every day'), (r'every morning', 'every morning'), (r'every evening', 'every evening'),
          (r'usually', 'usually'), (r'at 100 degrees', 'at 100 degrees Celsius'), (r'in the east', 'in the east')]
VERB_AS = {'go': 'যোৱা', 'meet': 'লগ পোৱা', 'leave': 'যোৱা', 'come': 'অহা', 'play': 'খেলা', 'cook': 'ৰন্ধা',
           'listen': 'শুনা', 'watch': 'চোৱা', 'sleep': 'শোৱা', 'write': 'লিখা', 'do': 'কৰা', 'see': 'দেখা',
           'know': 'জনা', 'drink': 'খোৱা', 'win': 'জিকা', 'finish': 'শেষ কৰা', 'complete': 'সম্পূৰ্ণ কৰা',
           'prepare': 'প্ৰস্তুতি লোৱা', 'teach': 'পঢ়োৱা', 'work': 'কাম কৰা', 'live': 'বাস কৰা', 'stay': 'থকা',
           'rain': 'বৰষুণ দিয়া', 'rise': 'উঠা', 'boil': 'উতলি যোৱা', 'apply': 'আবেদন কৰা', 'arrive': 'আহি পোৱা',
           'learn': 'শিকা', 'read': 'পঢ়া', 'ring': 'বজা', 'walk': 'খোজ কঢ়া', 'get': 'উঠা', 'have': 'থকা',
           'be': 'থকা', 'find': 'পোৱা', 'lose': 'হেৰুওৱা', 'speak': 'কোৱা', 'take': 'লোৱা',
           'start': 'আৰম্ভ হোৱা', 'hear': 'শুনা', 'part': 'আঁতৰি যোৱা', 'fall': 'পৰা', 'call': 'মতা',
           'enter': 'সোমোৱা', 'reach': 'পাই যোৱা', 'spill': 'সৰি পৰা', 'go': 'যোৱা'}
PAST_BASE = {'went': 'go', 'met': 'meet', 'saw': 'see', 'won': 'win', 'heard': 'hear', 'rang': 'ring',
             'slept': 'sleep', 'wrote': 'write', 'did': 'do', 'came': 'come', 'left': 'leave', 'got': 'get',
             'knew': 'know', 'learnt': 'learn', 'taught': 'teach', 'rose': 'rise', 'drank': 'drink',
             'made': 'make', 'took': 'take', 'gave': 'give', 'began': 'begin', 'fell': 'fall', 'bought': 'buy',
             'been': 'be', 'had': 'have', 'was': 'be', 'were': 'be', 'gone': 'go', 'found': 'find', 'lost': 'lose',
             'spoken': 'speak', 'seen': 'see', 'known': 'know', 'read': 'read', 'rung': 'ring'}


def base_of(word):
    w = word.lower()
    if w in PAST_BASE:
        return PAST_BASE[w]
    for suf in ('ing', 'ed', 'es', 's'):
        if w.endswith(suf) and len(w) > len(suf) + 1:
            stem = w[:-len(suf)]
            if suf == 'ing' and len(stem) > 2 and stem[-1] == stem[-2]:
                stem = stem[:-1]
            if stem in VERB_AS:
                return stem
            if stem + 'e' in VERB_AS:
                return stem + 'e'
            return stem
    return w


def gloss(opt):
    words = opt.split()
    main = words[-1]
    verb = VERB_AS.get(base_of(main), 'কৰা')
    return '%s — %s (%s)' % (opt, verb, TENSE_AS[refine(verify1114.label(opt), opt)])


def refine(want, key):
    k = key.lower()
    if want in ('perf', 'fut-perf') and 'been' in k and k.endswith('ing'):
        return want + '-cont'
    return want


def signal_of(stem):
    for pat, name in SIGNAL:
        m = re.search(pat, stem)
        if m:
            return name or m.group(0)
    return 'the time phrase'


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        stem = verify1114.body(q)
        want = verify1114.demand(stem)
        key = q['options'][q['correct']]['en']
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        other = others[i % len(others)]
        filled = stem.replace('___', key)
        wrong = stem.replace('___', other)
        sig = signal_of(stem)
        want = refine(want, key)
        en = ('In %r the signal %r calls for the %s. So the gap takes %r, and %r would give %r, which the same signal '
              'rules out. Check: %r.' % (stem, sig, TENSE_EN[want], key, other, wrong, filled))
        as_ = ('%r ত %r সংকেতে %s লাগে। সেয়ে খালী ঠাইত %r, আৰু %r দিলে %r হয়, যিটো একেই সংকেতে অগ্ৰাহ্য। '
               'পৰীক্ষা: %r।' % (stem, sig, TENSE_AS[want], key, other, wrong, filled))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o['as'] = gloss(o['en'])
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
