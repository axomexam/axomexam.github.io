#!/usr/bin/env python3
"""Every mechanical check for a vocabulary file, in one command.

Reading a vocabulary file carefully is necessary but not sufficient: the wrong
answer in a synonym/antonym item is a *distractor that is itself correct*, and a
reader who already knows the key tends to skim the distractors. So the tests
below ask the same questions the reader forgets to ask.

  python3 audit/vocab_check.py <file.json> [--verbose]

Exit code 1 when a test fires, so it can gate a batch.
"""
import argparse
import json
import re
import sys
from collections import defaultdict

from nltk.corpus import wordnet as wn


def synsets(w):
    return {s.name() for s in wn.synsets(w.strip().lower().replace(' ', '_'))}


def lemmas(w):
    out = set()
    for s in wn.synsets(w.strip().lower().replace(' ', '_')):
        for l in s.lemmas():
            out.add(l.name().replace('_', ' ').lower())
    return out


def is_antonym(a, b):
    A, B = synsets(a), synsets(b)
    for word, other in ((a, B), (b, A)):
        for s in wn.synsets(word.strip().lower().replace(' ', '_')):
            for l in s.lemmas():
                for x in l.antonyms():
                    if x.synset().name() in other:
                        return True
    return False


def headword(stem):
    """The phrase between the outer quotes - idioms carry apostrophes
    ('at one's wit's end'), so the first quote pair is the wrong cut."""
    q = [i for i, ch in enumerate(stem) if ch in "'\u2018\u2019\u201c\u201d\"`"]
    if len(q) < 2:
        return None
    return stem[q[0] + 1:q[-1]].strip().lower() or None


def direction(stem):
    s = stem.lower()
    if 'antonym' in s or 'opposite' in s:
        return 'antonym'
    if 'synonym' in s or 'meaning' in s or 'means' in s:
        return 'synonym'
    return 'other'


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('file')
    ap.add_argument('--verbose', action='store_true')
    a = ap.parse_args()
    data = json.load(open(a.file, encoding='utf8'))
    qs = data if isinstance(data, list) else data.get('questions', [])

    hits = defaultdict(list)

    # T1 a distractor that means the same as the KEY
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        K, KL = synsets(key), lemmas(key)
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            if (synsets(o['en']) & K) or o['en'].lower() in KL:
                hits['T1 distractor equals the key'].append((i, key, o['en']))

    # T2 same headword, same direction, two different keys
    keys = defaultdict(set)
    for q in qs:
        hw = headword(q['q']['en'])
        if hw:
            keys[(hw, direction(q['q']['en']))].add(q['options'][q['correct']]['en'])
    for k, v in keys.items():
        if len(v) > 1:
            hits['T2 one headword, two keys'].append((k, sorted(v)))

    # T3 two items with the same option set
    seen = defaultdict(list)
    for i, q in enumerate(qs):
        seen[tuple(sorted(o['en'].lower() for o in q['options']))].append(i)
    for v in seen.values():
        if len(v) > 1:
            hits['T3 option set reused'].append(tuple(v))

    # T5 a distractor that contains the headword
    for i, q in enumerate(qs):
        hw = headword(q['q']['en'])
        if not hw:
            continue
        for j, o in enumerate(q['options']):
            if j != q['correct'] and hw in o['en'].lower() and hw != o['en'].lower():
                hits['T5 distractor contains the headword'].append((i, hw, o['en']))

    # T6 two options that mean the same as each other
    for i, q in enumerate(qs):
        for x in range(4):
            for y in range(x + 1, 4):
                if synsets(q['options'][x]['en']) & synsets(q['options'][y]['en']):
                    hits['T6 two options share a synset'].append(
                        (i, q['options'][x]['en'], q['options'][y]['en']))

    # T10 an antonym item whose distractor is also an antonym of the headword
    for i, q in enumerate(qs):
        hw = headword(q['q']['en'])
        if not hw or direction(q['q']['en']) != 'antonym':
            continue
        for j, o in enumerate(q['options']):
            if j != q['correct'] and is_antonym(hw, o['en']):
                hits['T10 second antonym in an antonym item'].append((i, hw, o['en']))

    # T7 a distractor that shares a WordNet lemma holder with the headword.
    # Two-hop synonymy is how 'break' hides beside 'demolish' (both hold 'ruin'),
    # but the same test also bridges unrelated senses, so these are for review.
    # BRIDGE lists lemmas whose overlap was adjudicated as carrying no meaning.
    BRIDGE = {'go', 'die', 'former', 'previous', 'light', 'bore', 'heady',
              'involve', 'sorrow', 'clear', 'pass', 'weak'}
    for i, q in enumerate(qs):
        hw = headword(q['q']['en'])
        if not hw or direction(q['q']['en']) == 'antonym':
            continue
        H = lemmas(hw)
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            shared = (H & lemmas(o['en'])) - BRIDGE
            if shared and not is_antonym(hw, o['en']):
                hits['T7 distractor shares a lemma with the headword'].append(
                    (i, hw, o['en'], sorted(shared)[:3]))

    # T8 antonym key with no WordNet antonym link (must be settled by reading)
    no_link = []
    for i, q in enumerate(qs):
        hw = headword(q['q']['en'])
        if hw and direction(q['q']['en']) == 'antonym':
            if not is_antonym(hw, q['options'][q['correct']]['en']):
                no_link.append((i, hw, q['options'][q['correct']]['en']))
    if no_link:
        hits['T8 antonym key with no WordNet antonym link (read these)'] = no_link

    # T11 the same idiom asked twice, once bare and once with 'to'
    def norm_phrase(ph):
        if not ph:
            return None
        ph = ph.lower()
        ph = re.sub(r"^(to|the|a|an)\s+", '', ph)
        ph = re.sub(r"[^a-z ]", ' ', ph)
        return re.sub(r"\s+", ' ', ph).strip()
    groups = defaultdict(list)
    for i, q in enumerate(qs):
        n = norm_phrase(headword(q['q']['en']))
        if n:
            # direction matters: a synonym item and an antonym item on the same
            # word are a legitimate pair, not a duplicate
            groups[(n, direction(q['q']['en']))].append(i)
    for k, v in groups.items():
        if len(v) > 1:
            hits['T11 same idiom asked twice'].append((k, tuple(v)))

    # T12 two options that say the same thing (Jaccard on content words).
    # Long meaning-phrases cannot be compared by synset, so compare their words.
    STOP = {'to', 'a', 'an', 'the', 'of', 'in', 'on', 'one', 'ones', 'with', 'for',
            'and', 'be', 'is', 'at', 'by', 'it', 'that', 'this', 'your', 'his', 'her',
            'their', 'not', 'something', 'someone', 'situation', 'person'}
    def toks(t):
        return {w for w in re.findall(r'[a-z]+', t.lower()) if w not in STOP and len(w) > 2}
    for i, q in enumerate(qs):
        for x in range(4):
            for y in range(x + 1, 4):
                A, B = toks(q['options'][x]['en']), toks(q['options'][y]['en'])
                if A and B and len(A & B) / len(A | B) >= 0.5:
                    tag = 'KEY' if q['correct'] in (x, y) else ''
                    hits['T12 two options say the same thing'].append(
                        (i, q['options'][x]['en'], q['options'][y]['en'], tag))

    # T9 the answer text printed inside the stem
    for i, q in enumerate(qs):
        ans = q['options'][q['correct']]['en'].lower()
        if len(ans) > 2 and ans in q['q']['en'].lower():
            hits['T9 answer printed in the stem'].append((i, ans))

    total = len(qs)
    print(f'file: {a.file}  ({total} questions)')
    hard = 0
    for k in sorted(hits):
        rows = hits[k]
        soft = k.startswith(('T6', 'T7', 'T8'))
        if not soft:
            hard += len(rows)
        print(f'  {k}: {len(rows)}' + ('   [review, not automatically wrong]' if soft else ''))
        for r in rows[:6 if not a.verbose else 10 ** 6]:
            print('     ', r)
        if not a.verbose and len(rows) > 6:
            print(f'      ... {len(rows) - 6} more')
    print(f'hard flags: {hard}')
    return 1 if hard else 0


if __name__ == '__main__':
    sys.exit(main())
