#!/usr/bin/env python3
"""Batch 986: word formation and dictionary order. Two of the three families are decidable without a
source: whether a word can be spelled from a bag of letters, and which word sorts first or last."""
import collections
import json
import re

F = 'data/exams/adre-grade-4/logical-reasoning/verbal-reasoning/word-formation-dictionary/question-001.json'


def letters(w):
    return collections.Counter(re.sub(r'[^A-Za-z]', '', w).upper())


def fits(word, base):
    return not (letters(word) - base)


def solve_old(q):
    t = q['q']['en']
    m = re.search(r"word\s*['\"]?([A-Za-z]+)['\"]?\s*\??$", t.strip())
    opts = [o['en'] for o in q['options']]
    if m:
        base = letters(m.group(1))
        ok = [j for j, o in enumerate(opts) if fits(o, base)]
        if re.search(r'cannot', t, re.I):
            no = [j for j in range(len(opts)) if j not in ok]
            return (no[0] if len(no) == 1 else None, 'letters')
        return (ok[0] if len(ok) == 1 else None, 'letters')
    m = re.search(r"word\s*['\"]?([A-Za-z]+)['\"]?\s*,\s*if the letters are arranged", t, re.I)
    if m:
        sortd = ''.join(sorted(m.group(1).upper()))
        rank = None
        mo = re.search(r'(\d+)(?:st|nd|rd|th) position', t, re.I)
        if mo:
            rank = int(mo.group(1)) - 1
        elif re.search(r'third', t, re.I):
            rank = 2
        elif re.search(r'second', t, re.I):
            rank = 1
        elif re.search(r'last', t, re.I):
            rank = -1
        elif re.search(r'first', t, re.I):
            rank = 0
        if rank is None:
            return (None, None)
        want = sortd[rank]
        hit = [j for j, o in enumerate(opts) if o.strip().upper().startswith(want)]
        return (hit[0] if len(hit) == 1 else None, 'rank')
    m = re.search(r"Arrange the letters of the word\s*['\"]?([A-Za-z]+)", t, re.I)
    if m:
        sortd = ''.join(sorted(m.group(1).upper()))
        hit = [j for j, o in enumerate(opts) if re.sub(r'[^A-Za-z]', '', o).upper() == sortd]
        return (hit[0] if len(hit) == 1 else None, 'arrange')
    if re.search(r'comes first|comes last', t, re.I):
        order = sorted(range(len(opts)), key=lambda j: opts[j].lower())
        return ((order[0] if re.search(r'first', t, re.I) else order[-1]), 'order')
    return (None, None)


import itertools
import os

WORDS = None
_LEX = {}

# Not counted as meaningful English words: abbreviations, codes and non-English forms. Each entry is
# written out with its reason in audit/ledger-986.json rather than left as an unexplained filter.
EXCLUDE = {
    'ENT': 'an abbreviation and a suffix, not a word on its own',
    'PTA': 'an abbreviation of parent-teacher association',
    'ETA': 'an abbreviation of estimated time of arrival',
    'TAE': 'a Scottish form, not standard English',
    'AET': 'an abbreviation of aetas, not an English word',
    'TRA': 'an abbreviation, not a word',
    'LWO': 'an ISO language code',
}


def _load(path):
    return {w.strip().upper() for w in open(path, encoding='utf8', errors='ignore') if w.strip()}


def words_set():
    global WORDS
    if WORDS is None:
        WORDS = set()
        for path in ('/usr/share/dict/words', '/tmp/words_common.txt', '/tmp/words_alpha.txt'):
            if os.path.exists(path):
                WORDS |= _load(path)
        WORDS -= set(EXCLUDE)
    return WORDS


def real(word):
    """True when the word is a real English word: the local list is used when present, otherwise the
    Wiktionary article for the word is the evidence and its URL is kept for the verified sheet."""
    w = word.upper()
    if w in _LEX:
        return _LEX[w]
    ws = words_set()
    if ws:
        _LEX[w] = (w in ws, {'title': 'local word list /usr/share/dict/words', 'url': '', 'quote': ''})
        return _LEX[w]
    try:
        import wp
        canon, url, text = wp.article(word.lower(), site='wiktionary')
        _LEX[w] = (True, {'title': 'Wiktionary: %s' % canon, 'url': url,
                          'quote': 'Wiktionary has an entry for "%s".' % word.lower()})
    except Exception:
        _LEX[w] = (False, {'title': 'Wiktionary: no entry', 'url': '', 'quote': ''})
    return _LEX[w]


def solve(q):
    t = q['q']['en']
    opts = [o['en'] for o in q['options']]
    m = re.search(r'dictionary order:\s*(.+)$', t, re.I)
    if m:
        ws = [x.strip() for x in m.group(1).split(',') if x.strip()]
        want = ', '.join(sorted(ws, key=lambda x: x.lower()))
        hit = [j for j, o in enumerate(opts)
               if ', '.join(x.strip() for x in o.split(',')) == want]
        return (hit[0] if len(hit) == 1 else None, 'dict', None)
    m = re.search(r"Rearrange the letters\s*'([A-Z ]+)'", t, re.I)
    if m:
        bag = sorted(m.group(1).replace(' ', '').upper())
        hit = [j for j, o in enumerate(opts)
               if sorted(o.replace(' ', '').upper()) == bag and real(o)[0]]
        return (hit[0] if len(hit) == 1 else None, 'anagram', None)
    if re.search(r'correctly spelt', t, re.I):
        good = [j for j, o in enumerate(opts) if real(o)[0]]
        src = real(opts[good[0]])[1] if len(good) == 1 else None
        return (good[0] if len(good) == 1 else None, 'spell', src)
    m = re.search(r'using the letters\s*([A-Z](?:,\s*[A-Z])+)', t, re.I)
    if m:
        bag = [c.strip().upper() for c in m.group(1).split(',')]
        found = sorted({''.join(p) for p in set(itertools.permutations(bag)) if real(''.join(p))[0]})
        vals = [o for o in opts]
        hit = [j for j, o in enumerate(vals) if o.strip() == str(len(found))]
        return (hit[0] if len(hit) == 1 else None, 'count', None)
    v, fam = solve_old(q)
    return (v, fam, None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    ok = bad = 0
    for i, q in enumerate(qs):
        out = solve(q)
        if len(out) == 3 and out[0] is not None:
            ok += (out[0] == q['correct'])
            bad += (out[0] != q['correct'])
            if out[0] != q['correct']:
                print(i, 'MISMATCH', out[1], 'got', out[0], 'key', q['correct'], '|', q['q']['en'][:55])
            continue
        if len(out) == 3:
            print(i, 'open', q['q']['en'][:70]); continue
        v, fam = solve(q)
        if v is None:
            print(i, 'open', q['q']['en'][:70])
        elif v == q['correct']:
            ok += 1
        else:
            bad += 1
            print(i, 'MISMATCH', fam, 'got', v, 'key', q['correct'], '|', q['q']['en'][:60])
    print('matched', ok, 'mismatched', bad, 'of', len(qs))


if __name__ == '__main__':
    main()
