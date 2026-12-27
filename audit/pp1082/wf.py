"""Batch 1082: word formation and dictionary order — sorted order, letter bags, and anagram counts on a stated word list."""
import collections
import itertools
import json
import re

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/word-formation-dictionary/'
     'question-001.json')
LISTS = ('/usr/share/dict/words', '/tmp/words_alpha.txt', '/tmp/words_10k.txt')
# Words that the raw lists hold but that the bank does not count as meaningful English words. Every
# entry carries its reason in audit/ledger-1082.json.
EXCLUDE = {
    'ENT': 'an abbreviation and a suffix, not a word on its own',
    'PTA': 'an abbreviation of parent-teacher association',
    'ETA': 'an abbreviation of estimated time of arrival',
    'TAE': 'a Scottish form, not standard English',
    'AET': 'an abbreviation of aetas, not an English word',
    'TRA': 'an abbreviation, not a word',
    'LWO': 'an ISO language code',
    'AER': 'a Latin prefix, not an English word on its own',
    'REA': 'an obsolete variant spelling, not current English',
    'LEVI': 'a proper name, not a common noun',
    'VLEI': 'a South African Dutch loanword, outside standard English',
    'ENAM': 'an obsolete spelling of ename, not current English',
    'NEMA': 'a taxonomic genus name, not an English common word',
    'META': 'a prefix, not a word on its own',
    'TEMA': 'a rare regional form, not standard English',
    'HERAT': 'the name of a city, a proper noun',
    'RATHE': 'archaic English, not current usage',
    'SWA': 'an abbreviation and an ISO code',
    'TPI': 'an abbreviation for teeth per inch',
}
WORDS = None


def words():
    global WORDS
    if WORDS is None:
        WORDS = set()
        for path in LISTS:
            try:
                WORDS |= {w.strip().lower() for w in open(path, encoding='utf8', errors='ignore') if w.strip()}
            except FileNotFoundError:
                pass
        WORDS -= {w.lower() for w in EXCLUDE}
    return WORDS


def bag(w):
    return collections.Counter(re.sub(r'[^A-Za-z]', '', w).lower())


def numbered(stem):
    body = stem.split('dictionary:', 1)[1] if 'dictionary:' in stem else stem.split(':', 1)[1]
    return [(int(n), w.strip().rstrip('.')) for n, w in re.findall(r'(\d)\.\s*([A-Za-z]+)', body)]


def solve(q):
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    if 'order in which they appear' in s:
        pairs = numbered(s)
        order = [n for n, w in sorted(pairs, key=lambda p: p[1].lower())]
        want = ', '.join(str(n) for n in order)
        return 'order4', want, hit(opts, want), {'pairs': pairs, 'order': order}
    if 'comes first in an English dictionary' in s or 'comes last in an English dictionary' in s:
        order = sorted(range(len(opts)), key=lambda j: opts[j].lower())
        j = order[0] if 'first' in s else order[-1]
        return 'first_last', opts[j], [j], {'order': [opts[k] for k in order]}
    m = re.search(r"word '(\w+)' exactly once", s)
    if m:
        src = m.group(1).lower()
        perms = {''.join(p) for p in itertools.permutations(src)}
        found = sorted(w for w in perms if w in words())
        want = str(len(found))
        return 'anagram', want, hit(opts, want), {'src': src, 'found': found}
    m = re.search(r'From the word ([A-Z]+), which', s)
    if m:
        base = bag(m.group(1))
        fits = [j for j, o in enumerate(opts) if not (bag(o) - base)]
        want = opts[fits[0]] if len(fits) == 1 else None
        return 'form', want, fits, {'base': m.group(1), 'fits': fits}
    m = re.search(r'comes first in the dictionary: (.+)\?$', s)
    if m:
        ws = [x.strip() for x in m.group(1).split(',')]
        want = min(ws, key=lambda x: x.lower())
        return 'first_among', want, hit(opts, want), {'ws': ws}
    m = re.search(r'comes first in a dictionary\? (.+)$', s)
    if m:
        ws = [x.strip() for x in m.group(1).split(',')]
        want = min(ws, key=lambda x: x.lower())
        return 'first_among', want, hit(opts, want), {'ws': ws}
    m = re.search(r'Arrange in alphabetical order: (.+?)\. Which word is second\?', s)
    if m:
        ws = [x.strip() for x in m.group(1).split(',')]
        order = sorted(ws, key=lambda x: x.lower())
        want = order[1]
        return 'second', want, hit(opts, want), {'ws': ws, 'order': order}
    m = re.search(r'dictionary order: (.+)$', s)
    if m:
        ws = [x.strip() for x in m.group(1).split(',') if x.strip()]
        order = sorted(ws, key=lambda x: x.lower())
        want = ', '.join(order)
        return 'dict_order', want, hit(opts, want), {'ws': ws, 'order': order}
    return None, None, None, {}


def hit(opts, want):
    return [j for j, o in enumerate(opts) if o.strip() == str(want)]
