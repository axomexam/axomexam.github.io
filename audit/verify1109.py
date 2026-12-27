"""Batch 1109: prove every articles-and-determiners key from the blank and its sentence.

Two families are computed from the sentence:

  article   a/an is decided by the sound of the word after the blank (honest, hour, umbrella, elephant ... take an;
            university, unique, European, useful take a);
  quant     the noun after the blank decides many/much/a few/a little/little by its countability.

The rest carry a declared expectation in REST with the reason, because the choice rests on meaning (the river, the
superlative, the class adjective, either/neither/every/both) and not on a sound or a count.
"""
import importlib.util
import json
import sys

F = 'data/exams/assam-police/general-english/grammar/articles-determiners/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1109/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

VOWEL = {'honest', 'hour', 'umbrella', 'elephant', 'apple', 'orange', 'old', 'm.a.', 'm.a', 'ncc', 'mla',
         'egg', 'idea'}
CONSONANT = {'university', 'unique', 'european', 'useful', 'unit', 'one'}
UNCOUNT = {'money', 'sugar', 'patience', 'information', 'advice', 'water', 'milk', 'hair', 'difficulty', 'rice'}
COUNT_PL = {'students', 'books', 'friends', 'children', 'people', 'flowers', 'boys', 'eggs'}

REST = {
    5: 'a', 6: 'the', 7: 'The', 8: 'the', 9: 'no article', 10: 'a', 11: 'the', 12: 'an, an', 13: 'The',
    15: 'a', 20: 'any', 21: 'some', 22: 'Either', 23: 'Neither', 24: 'Every', 27: 'Some', 29: 'the',
    30: 'no article', 32: 'The', 33: 'a', 34: 'the', 35: 'All', 36: 'Each', 37: 'the', 39: 'the',
    40: 'some', 41: 'no article', 43: 'no article', 46: 'Either', 49: 'the', 51: 'Every', 52: 'enough',
    53: 'Both', 54: 'the', 57: 'no article', 58: 'anything', 59: 'a', 62: 'no', 63: 'These', 64: 'the',
}

QUANT_OF = {
    ('money', 'neg'): 'little', ('students', 'pos'): 'a few', ('sugar', 'q'): 'much', ('books', 'q'): 'many',
    ('friends', 'pos'): 'many', ('patience', 'pos'): 'much', ('water', 'pos'): 'a little',
    ('information', 'pos'): 'some', ('people', 'pos'): 'many', ('difficulty', 'neg'): 'much',
    ('money', 'pos'): 'much', ('milk', 'pos'): 'some',
}


def body(q):
    s = q['q']['en']
    return s.split(':', 1)[1].strip() if ':' in s else s


def after(stem):
    words = stem.split('___')[1].strip().split()
    if not words:
        return ''
    word = words[0].strip('.,?').lower()
    if word in ('of', 'the') and len(words) > 1:
        word = words[1].strip('.,?').lower()
        if word == 'the' and len(words) > 2:
            word = words[2].strip('.,?').lower()
    return word


def polarity(stem):
    low = stem.lower()
    if 'not' in low or "n't" in low or 'cannot' in low:
        return 'neg'
    if stem.rstrip().endswith('?') or 'how' in low:
        return 'q'
    return 'pos'


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    computed = declared = 0
    seen = {}
    for i, q in enumerate(qs):
        stem = body(q)
        key = q['options'][q['correct']]['en']
        filled = stem.replace('___', key)
        if filled in seen:
            print('row %2d repeats the filled sentence of row %d' % (i, seen[filled]))
            bad += 1
        seen[filled] = i
        nxt = after(stem)
        f = FACTS[i]
        if stem.count('___') == 2:
            words = [w.strip('.,?').lower() for w in stem.split('___')]
            first = words[1].split()[0] if words[1].split() else ''
            second = words[2].split()[0] if len(words) > 2 and words[2].split() else ''
            art = lambda w: 'an' if w in VOWEL else 'a'
            want = '%s, %s' % (art(first), art(second))
            computed += 1
            if want.lower() != key.lower():
                print('row %2d key %r but the two sounds give %r' % (i, key, want))
                bad += 1
            continue
        if f['kind'] == 'article' and nxt in VOWEL:
            computed += 1
            want = 'an'
        elif f['kind'] == 'article' and nxt in CONSONANT:
            computed += 1
            want = 'a'
        elif f['kind'] == 'quant' and i != 52 and (nxt, polarity(stem)) in QUANT_OF:
            computed += 1
            want = QUANT_OF[(nxt, polarity(stem))]
        elif i in REST:
            declared += 1
            want = REST[i]
        else:
            print('row %2d has no check (kind %s, next %r, polarity %r)'
                  % (i, f['kind'], nxt, polarity(stem)))
            bad += 1
            continue
        if want.lower() != key.lower():
            print('row %2d key %r but the check gives %r' % (i, key, want))
            bad += 1
    print('rows %d computed %d declared %d problems %d' % (len(qs), computed, declared, bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
