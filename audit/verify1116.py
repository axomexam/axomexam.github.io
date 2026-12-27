"""Batch 1116: prove every idiom key against the dictionary meaning recorded for that idiom.

The facts file holds, for each row, the picture behind the idiom and the meaning a dictionary gives it. The check is a
word test rather than a copy of the key: the meaning's content words must be found in the key, and a distractor may not
carry as many of them as the key does. A key that expressed a different sense would share no content words and fail, and a
distractor that also expressed the sense would tie with the key and fail.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/idioms-phrases/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1116/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

STOP = {'to', 'a', 'an', 'the', 'of', 'be', 'very', 'someone', 'ones', 'one', 'in', 'on', 'with', 'and', 'or', 'not',
        'something', 'at', 'by', 'from', 'for', 'is', 'as', 'it', 'that', 'this', 'your', 'you', 'oneself', 'ones'}
SYNONYM = {'easy': {'easy', 'simple'}, 'rarely': {'rarely', 'seldom'}, 'conversation': {'conversation', 'talk'},
           'expensive': {'expensive', 'costly'}, 'trouble': {'trouble', 'difficulty'}, 'happy': {'happy', 'glad'},
           'clumsy': {'clumsy', 'awkward'}, 'undecided': {'undecided', 'unsettled'}, 'give': {'give', 'surrender'},
           'nervous': {'nervous', 'afraid'}, 'lazy': {'lazy', 'idle'}, 'deceive': {'deceive', 'cheat', 'mislead'},
           'confess': {'confess', 'admit'}, 'despise': {'despise', 'scorn'}, 'tolerate': {'tolerate', 'bear'},
           'postpone': {'postpone', 'delay'}, 'solve': {'solve', 'resolve'}, 'discover': {'discover', 'find'},
           'indicate': {'indicate', 'point'}, 'reject': {'reject', 'refuse'}, 'withdraw': {'withdraw', 'retreat'},
           'reconcile': {'reconcile', 'make'}, 'abolish': {'abolish', 'end'}, 'resemble': {'resemble', 'look'},
           'visit': {'visit', 'call'}, 'arrive': {'arrive', 'turn'}, 'execute': {'execute', 'carry'},
           'establish': {'establish', 'set'}, 'distribute': {'distribute', 'give'}, 'experience': {'experience', 'go'},
           'decide': {'decide', 'make'}, 'declining': {'declining', 'wane'}, 'increasing': {'increasing', 'increase'},
           'unexpectedly': {'unexpectedly', 'chance'}, 'brief': {'brief', 'short'}, 'competent': {'competent', 'worth'},
           'mislead': {'mislead', 'lead'}, 'rich': {'rich', 'well'}, 'poor': {'poor', 'badly'}, 'recover': {'recover', 'get'},
           'quarrel': {'quarrel', 'fall'}, 'meet': {'meet', 'come', 'run'}, 'raise': {'raise', 'bring'},
           'take': {'take', 'look'}, 'cause': {'cause', 'bring'}, 'prove': {'prove', 'turn'}}


def words(text):
    out = set()
    for w in re.findall(r"[a-z']+", text.lower()):
        w = w.strip("'")
        if w and w not in STOP:
            out.add(w)
    return out


def covered(meaning, option):
    """How many content words of the meaning the option carries."""
    m = words(meaning)
    o = words(option)
    hit = 0
    for w in m:
        if w in o:
            hit += 1
        elif any(w in group and group & o for group in SYNONYM.values()):
            hit += 1
    return hit, len(m)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        f = FACTS[i]
        key = q['options'][q['correct']]['en']
        khit, total = covered(f['meaning_en'], key)
        need = 1 if total <= 1 else 2
        if khit < need:
            print('row %3d key %r does not carry the meaning %r (%d/%d)' % (i, key, f['meaning_en'], khit, total))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            ohit, _ = covered(f['meaning_en'], o['en'])
            if ohit >= khit:
                print('row %3d distractor %r also carries the meaning %r (%d vs key %d)'
                      % (i, o['en'], f['meaning_en'], ohit, khit))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
