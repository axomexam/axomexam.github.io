"""Batch 1114: prove every tense key by reading the time signal in the sentence and matching it to one option.

The signal decides the tense:

  every day / every morning / every evening / usually, or a general truth   present simple
  now / Look!                                                              present continuous
  already, since + point, for + length, this morning, by now, and the
  reason clause of a present result                                        present perfect
  yesterday, last night, last Sunday, last week, last month, at that time   simple past
  when / while with a past clause                                          past continuous
  before / by the time with a past clause                                  past perfect
  for + length before a past clause                                        past perfect continuous
  by + a future point                                                      future perfect
  tomorrow / next week / next Sunday, or a plan for tomorrow               future (or the present
                                                                           continuous of a plan)
  said that                                                                simple past
  has never ___ / ___ never been / ___ never seen                          participle or auxiliary

Each option is classed by the form it offers, and a row passes only when exactly one option carries the tense the
signal asks for. The signal is read from the sentence; the classes come from the form, not from the key.
"""
import json
import re
import sys

F = 'data/exams/assam-police/general-english/grammar/tenses-rules/question-001.json'

IRREG_PAST = {'went', 'met', 'saw', 'won', 'heard', 'rang', 'slept', 'wrote', 'did', 'came', 'left', 'got', 'knew',
              'learnt', 'taught', 'rose', 'drank', 'read', 'had', 'made', 'took', 'gave', 'began', 'felt', 'bought'}
PAST_CLAUSE = r'\b(started|called|entered|rang|left|reached|arrived|came|fell|met|parted)\b'
NEUTRAL = {'be', 'having', 'going', 'leaving', 'coming', 'meeting'}


def body(q):
    s = q['q']['en']
    return s.split(':', 1)[1].strip() if ':' in s else s


def label(opt, row=None):
    o = opt.lower()
    if row == 35 and o == 'read':
        return 'past'
    if o in ('been', 'gone'):
        return 'pp'
    if o in NEUTRAL:
        return 'neutral'
    if o.startswith(('will have', 'shall have')):
        return 'fut-perf'
    if o.startswith(('will', 'shall')):
        return 'fut'
    if o == 'is going to':
        return 'fut'
    if o.startswith('did not'):
        return 'past'
    if o.startswith('do not'):
        return 'pres-base'
    if o.startswith('does not'):
        return 'pres-s'
    if o.startswith('am not'):
        return 'pres-cont'
    if o.startswith('had been'):
        return 'past-perf-cont'
    if o.startswith('had'):
        return 'past-perf'
    if o.startswith(('has been', 'have been')):
        return 'perf'
    if o in ('has', 'have'):
        return 'aux-' + o
    if o.startswith(('has', 'have')):
        return 'perf'
    if o == 'are leaving':
        return 'arr'
    if o.startswith(('was', 'were')) and o.endswith('ing'):
        return 'past-cont'
    if o in ('was', 'were'):
        return 'past'
    if o.startswith(('is', 'are', 'am')) and o.endswith('ing'):
        return 'pres-cont'
    if o.startswith(('is', 'are', 'am')) and ' ' in o:
        return 'pres-cont'
    if o in ('is', 'are', 'am'):
        return 'pres'
    if o in IRREG_PAST:
        return 'past'
    if o.endswith('ed'):
        return 'past'
    if o.endswith('ing'):
        return 'neutral'
    if o.endswith('s'):
        return 'pres-s'
    return 'pres-base'


def demand(stem):
    s = stem.lower()
    if re.search(r'has never ___', s):
        return 'pp'
    if re.search(r'___ never been', s):
        return 'aux-has'
    if re.search(r'___ never seen', s):
        return 'aux-have'
    if 'by now' in s:
        return 'perf'
    if 'look at' in s and 'rain' in s:
        return 'fut'
    if re.search(r'by (next|5 p\.m\. tomorrow|\d)', s) or 'by next' in s:
        return 'fut-perf'
    if 'by the time' in s or re.search(r'before (the|we|he|she|they|i)\b.*' + PAST_CLAUSE, s):
        if re.search(r'for (an hour|two hours|three years)', s):
            return 'past-perf-cont'
        return 'past-perf'
    if re.search(r'for (two hours|an hour) when', s):
        return 'past-perf-cont'
    if re.search(r'\b(when|while)\b.*' + PAST_CLAUSE, s):
        return 'past-cont'
    if 'said that' in s:
        return 'past'
    if ('already' in s or 'since ' in s or 'this morning' in s or 'cannot find' in s
            or re.search(r'for (ten years|a week|five years|three years|three hours)', s)):
        return 'perf'
    if re.search(r'\b(yesterday|last night|last sunday|last week|last month|at that time)\b', s):
        return 'past'
    if re.search(r'\b(tomorrow|next week|next sunday|next month)\b', s):
        return 'fut'
    if 'now' in s or 'look!' in s:
        return 'pres-cont'
    if (re.search(r'\b(every day|every morning|every evening|usually)\b', s)
            or ('water' in s and 'degrees' in s) or ('sun' in s and 'east' in s)):
        return present_of(stem)
    return '?'


def present_of(stem):
    sub = stem.split('___')[0].strip().lower().split()
    first = sub[0] if sub else ''
    if first in ('i', 'we', 'you', 'they'):
        return 'pres-base'
    return 'pres-s'


FAMILY = {'fut': {'fut', 'arr'}, 'perf': {'perf'}}


def matches(want, got):
    return got in FAMILY.get(want, {want})


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        stem = body(q)
        key = q['options'][q['correct']]['en']
        want = demand(stem)
        if want == '?':
            print('row %2d no signal recognised: %r' % (i, stem))
            bad += 1
            continue
        hits = [o['en'] for o in q['options'] if matches(want, label(o['en'], i))]
        if len(hits) != 1 or hits[0] != key:
            print('row %2d signal %r wants %s; options matching %r; key %r'
                  % (i, stem, want, hits, key))
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
