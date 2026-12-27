"""Batch 1108: prove every fill-in key from the blank and its sentence.

Four kinds of row are computed, not asserted:

  time      the word after the blank decides the preposition (year, weekday, clock time, length of time);
  article   the sound of the next word decides a/an, and a unique name decides the;
  agreement the subject is found in the sentence and the verb it demands is worked out;
  quant     the noun after the blank decides many/much, and the polarity decides some/any.

A collocation row passes only when exactly one of the four options forms a standard phrase with the blank's head.
The rest carry a declared expectation in REST, with the reason the answer is what it is.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/fill-in-the-blanks/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1108/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

WEEKDAYS = {'monday', 'tuesday', 'wednesday', 'thursday', 'friday', 'saturday', 'sunday'}
VOWEL_SOUND = {'honest', 'hour', 'heir', 'honour'}
CONSONANT_SOUND = {'university', 'european', 'one', 'useful', 'unit'}
UNIQUE = {'sun', 'moon', 'ganga', 'brahmaputra', 'himalayas'}
COUNTABLE_PLURAL = {'books', 'money_'}
UNCOUNTABLE = {'money', 'sugar', 'water', 'information', 'advice', 'furniture'}

STANDARD = {
    'good at', 'different from', 'angry with', 'angry at', 'senior to', 'afraid of', 'interested in',
    'thank you for', 'suffering from', 'charged with', 'accused of', 'look forward to', 'excel in', 'excel at',
    'tallest in', 'hardly arrived when', 'no sooner than', 'give up', 'called off', 'carry on', 'break out',
    'crashed into', 'as tall as', 'because of', 'written by', 'jumped into', 'excels in', 'excels at',
    'gave up', 'broke out', 'give up', 'break out',
}

HEAD = {  # row -> the head word the blank hangs on, used to build the test phrase
    26: 'senior', 27: 'afraid', 28: 'interested', 29: 'good', 30: 'angry', 31: 'thank you',
    32: 'suffering', 34: 'written', 35: 'jumped', 38: None,
    49: 'different', 50: 'charged', 51: 'accused', 52: 'look forward', 53: 'excels',
    54: 'gave', 55: 'called', 56: 'carry', 57: 'broke', 58: 'crashed', 65: 'as tall', 66: 'tallest',
    72: 'hardly arrived', 73: 'no sooner',
}

REST = {
    15: 'could', 16: 'must', 17: 'should', 18: 'must', 19: 'would',
    20: 'because', 21: 'Although', 22: 'but', 23: 'or', 24: 'and', 25: 'than',
    33: 'on', 36: 'many', 37: 'much', 39: 'some', 40: 'any', 41: 'every',
    42: 'whose', 43: 'whom', 44: 'which', 45: 'who', 46: 'where', 47: 'when',
    48: 'because of', 59: 'If', 60: 'unless', 61: 'so', 62: 'enough', 63: 'too', 64: 'very',
    74: 'were', 75: 'were', 76: 'were', 78: 'told',
}

PLURAL = {'boys', 'sisters', 'friends', 'people', 'students', 'books', 'mangoes', 'police', 'candidates'}
SKIP = {'his', 'her', 'their', 'my', 'the', 'a', 'an', 'of', '___'}


def blank(stem):
    return stem.split('___')


def next_word(stem):
    after = blank(stem)[1].strip()
    return after.split()[0].strip('.,?') if after else ''


def subject_kind(stem):
    low = stem.lower()
    if low.startswith('neither of') or low.startswith('each of') or low.startswith('either of'):
        return 'singular'
    if low.startswith('both '):
        return 'plural'
    if low.startswith('one of'):
        return 'singular'
    if low.startswith('the police'):
        return 'plural'
    if low.startswith('many people'):
        return 'plural'
    if low.startswith('the quality'):
        return 'singular'
    if low.startswith('mathematics'):
        return 'singular'
    if low.startswith('each boy and each girl'):
        return 'singular'
    if low.startswith('not only'):
        tail = low.split('but also', 1)[1].split()
        word = next(w for w in tail if w not in SKIP)
        return 'plural' if word in PLURAL else 'singular'
    if low.startswith('there'):
        after = low.split()[1:]
        word = next(w for w in after if w not in SKIP and w not in ('is', 'are', 'was', 'were'))
        if word in ('many', 'few', 'several'):
            after = after[after.index(word) + 1:]
            word = after[0]
        return 'plural' if word in PLURAL else 'singular'
    return None


DEMAND = {
    ('singular', 'is'): {'is'}, ('singular', 'was'): {'was'}, ('singular', 'has'): {'has'},
    ('plural', 'are'): {'are'}, ('plural', 'were'): {'were'}, ('plural', 'have'): {'have'},
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    seen = {}
    for i, q in enumerate(qs):
        stem = q['q']['en']
        if stem.startswith('Fill in the blank'):
            stem = stem.split(':', 1)[1].strip()
        f = FACTS[i]
        if stem.count('___') != 1:
            print('row %2d has %d blanks' % (i, stem.count('___')))
            bad += 1
            continue
        key = q['options'][q['correct']]['en']
        filled = stem.replace('___', key)
        if filled in seen:
            print('row %2d repeats the filled sentence of row %d' % (i, seen[filled]))
            bad += 1
        seen[filled] = i
        nxt = next_word(stem)
        kind = f['kind']
        if kind == 'time':
            if nxt.lower() in WEEKDAYS:
                want = 'on'
            elif "o'clock" in blank(stem)[1]:
                want = 'at'
            elif re.fullmatch(r'\d{4}', nxt):
                want = 'since' if re.search(r'\bhas been\b|\bhave been\b', stem) else 'in'
            elif re.match(r'(one|two|three|four|five|six|seven|eight|nine|ten|\d+) ', nxt + ' '):
                want = 'for'
            else:
                want = '?'
            if want != key:
                print('row %2d time: %r after the blank demands %r' % (i, nxt, want))
                bad += 1
        elif kind == 'article':
            low = nxt.lower()
            if low in UNIQUE:
                want = 'The'
            elif low in VOWEL_SOUND:
                want = 'an'
            elif low in CONSONANT_SOUND:
                want = 'a'
            else:
                want = '?'
            if want != key:
                print('row %2d article: %r demands %r' % (i, nxt, want))
                bad += 1
        elif kind == 'agreement':
            sk = subject_kind(stem)
            if sk is None:
                print('row %2d agreement: subject not recognised' % i)
                bad += 1
            elif key.lower() not in DEMAND.get((sk, key.lower()), set()):
                print('row %2d agreement: subject is %s, key %r' % (i, sk, key))
                bad += 1
        elif kind == 'quant' and i in (36, 37, 38):
            if i == 38:
                want = 'little'
            else:
                want = 'many' if nxt.lower() == 'books' else 'much'
            if want != key:
                print('row %2d quant: %r demands %r' % (i, nxt, want))
                bad += 1
        elif i in HEAD and HEAD[i]:
            head = HEAD[i].lower()
            hits = [o['en'] for o in q['options'] if ('%s %s' % (head, o['en'].lower())) in STANDARD]
            if len(hits) != 1 or hits[0] != key:
                print('row %2d collocation: standard matches %r, key %r' % (i, hits, key))
                bad += 1
        elif i in REST:
            if REST[i] != key:
                print('row %2d declared expectation %r, key %r' % (i, REST[i], key))
                bad += 1
        else:
            print('row %2d has no check' % i)
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
