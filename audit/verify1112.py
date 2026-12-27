"""Batch 1112: prove every preposition key, and that no second option is acceptable in the same slot.

Two families are computed from the sentence:

  time     the word after the blank decides it: a clock time takes at, a weekday on, a month in, a length of time with
           the perfect continuous for, a point of time with the perfect since;

  pair     the word before the blank names a collocation. ACCEPTED holds, for each of those heads, every preposition that
           is standard with it - including the alternates that are heard in ordinary English (good in, different than,
           different to, expert at, busy in, disappointed at, taste in, ask after, blind in, died from). A row passes only
           when exactly one of its four options is in that set, and it is the key.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/grammar/prepositions/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1112/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

WEEKDAYS = {'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'}
MONTHS = {'january', 'february', 'march', 'april', 'may', 'june', 'july', 'august', 'september', 'october',
          'november', 'december'}
NUMBERS = {'two', 'three', 'four', 'five', 'six', 'seven', 'eight', 'nine', 'ten', 'an', 'a', 'one', 'few', 'many'}

ACCEPTED = {
    'good': {'at', 'in'}, 'afraid': {'of'}, 'fond': {'of'}, 'absent': {'from'}, 'married': {'to'},
    'angry-me': {'with', 'at'}, 'angry-behaviour': {'at'}, 'congratulated': {'on'}, 'apologised': {'for'},
    'suffering': {'from'}, 'prefer': {'to', 'over'}, 'accused': {'of'}, 'consists': {'of'}, 'insisted': {'on'},
    'interested': {'in'}, 'died-of': {'of', 'from'}, 'died-from': {'from', 'of'}, 'hiding': {'under'},
    'hanging': {'on'}, 'lives': {'in'}, 'standing': {'at'}, 'jumped': {'into', 'in'}, 'flew': {'above', 'over'},
    'walked': {'along'}, 'swam': {'across'}, 'drove': {'through'}, 'written': {'by'}, 'cut': {'with'},
    'gift': {'for'}, 'gave': {'to'}, 'proud': {'of'}, 'ashamed': {'of'}, 'jealous': {'of'}, 'famous': {'for'},
    'blind': {'of', 'in'}, 'deaf': {'in'}, 'known-me': {'to'}, 'known-tea': {'for'}, 'addicted': {'to'},
    'capable': {'of'}, 'confident': {'of'}, 'different': {'from', 'than', 'to'}, 'satisfied': {'with'},
    'pride': {'in'}, 'taste': {'for', 'in'}, 'talent': {'for'}, 'expert': {'in', 'at'}, 'busy': {'with', 'in'},
    'disappointed': {'with', 'at'}, 'engaged': {'to'}, 'objection': {'to'}, 'deprived': {'of'},
    'abide': {'by'}, 'asked': {'about', 'after'}, 'listen': {'to'}, 'looking': {'for'}, 'looks': {'after'},
}
HEAD = {1: 'afraid', 2: 'fond', 3: 'absent', 4: 'married', 5: 'angry-me', 6: 'angry-behaviour', 7: 'congratulated',
        8: 'apologised', 9: 'suffering', 10: 'prefer', 11: 'accused', 12: 'consists', 13: 'insisted', 14: 'interested',
        15: 'died-of', 16: 'died-from', 23: 'hiding', 24: 'hanging', 25: 'lives', 26: 'standing', 27: 'jumped',
        28: 'flew', 29: 'walked', 30: 'swam', 31: 'drove', 32: 'written', 33: 'cut', 34: 'gift', 35: 'gave',
        36: 'proud', 37: 'ashamed', 38: 'jealous', 39: 'famous', 40: 'blind', 41: 'deaf', 42: 'known-me',
        43: 'known-tea', 44: 'addicted', 45: 'capable', 46: 'confident', 47: 'different', 48: 'satisfied',
        49: 'pride', 50: 'taste', 51: 'talent', 52: 'expert', 53: 'busy', 54: 'disappointed', 55: 'engaged',
        57: 'objection', 58: 'deprived', 59: 'suffering', 60: 'abide', 61: 'asked', 62: 'listen', 63: 'looking',
        64: 'looks', 0: 'good'}
TIME_ROWS = {17, 18, 19, 20, 21, 22}
SUFFIX = {56: 'confident'}


def body(q):
    s = q['q']['en']
    return s.split(':', 1)[1].strip() if ':' in s else s


def after(stem):
    return stem.split('___')[1].strip().split()


def want_time(stem):
    words = [w.strip('.,?') for w in after(stem)]
    low = [w.lower() for w in words]
    if not low:
        return '?'
    if 'o\'clock' in stem.lower() or re.match(r'^\d', low[0]):
        return 'at'
    if low[0] in WEEKDAYS:
        return 'on'
    if low[0] in MONTHS:
        return 'in'
    if low[0] == 'last' and len(low) > 1 and low[1] in WEEKDAYS:
        return 'since'
    if low[0] in NUMBERS and len(low) > 1:
        return 'for'
    return '?'


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        stem = body(q)
        key = q['options'][q['correct']]['en']
        if i in TIME_ROWS:
            want = want_time(stem)
            if want != key:
                print('row %2d time: the phrase after the blank wants %r, key %r' % (i, want, key))
                bad += 1
            continue
        head = HEAD.get(i) or SUFFIX.get(i)
        if head is None:
            print('row %2d has no head' % i)
            bad += 1
            continue
        ok = ACCEPTED[head]
        hits = [o['en'] for o in q['options'] if o['en'] in ok]
        if len(hits) != 1 or hits[0] != key:
            print('row %2d head %r accepts %r; options in the set %r; key %r' % (i, head, sorted(ok), hits, key))
            bad += 1
        if len(q['options']) != 4:
            print('row %2d has %d options' % (i, len(q['options'])))
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
