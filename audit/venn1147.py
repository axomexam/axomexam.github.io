"""Batch 1147: recount every two-set and three-set row from its own numbers."""
import json
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/venn-diagrams/question-001.json'


def numbers(stem):
    body = stem.split('How many')[0]
    return [int(x) for x in re.findall(r'\d+', body)]


def which_set(stem, label):
    """index in the number list of the count that names this label"""
    m = re.search(r'\b%s\b' % re.escape(label), stem)
    if not m:
        return None
    before = re.findall(r'\d+', stem[:m.start()])
    return len(before) - 1 if before else None


def solve(i, stem, opts, key):
    nums = numbers(stem)
    q = stem.split('How many')[1].lower() if 'How many' in stem else stem.lower()
    if len(nums) == 4:
        N, a, b, x = nums
        union = a + b - x
        table = {'union': union, 'neither': N - union, 'onlya': a - x, 'onlyb': b - x,
                 'one': a + b - 2 * x}
        if 'neither' in q or 'none' in q:
            kind = 'neither'
        elif 'at least one' in q:
            kind = 'union'
        elif 'exactly one' in q or 'only one' in q:
            kind = 'one'
        elif 'only' in q:
            lab = re.search(r'only\s+([A-Za-z]+)', stem.split('How many')[1]).group(1)
            idx = which_set(stem, lab)
            kind = 'onlya' if idx == 1 else ('onlyb' if idx == 2 else None)
        else:
            kind = None
        if kind is None:
            return None
        return (str(table[kind]), 'two', dict(N=N, a=a, b=b, x=x, union=union, kind=kind, table=table))
    if len(nums) == 8:
        N, a, b, c, ab, bc, ac, abc = nums
        S = ab + bc + ac
        union = a + b + c - S + abc
        only = {k: v for k, v in (('a', a - ab - ac + abc), ('b', b - ab - bc + abc), ('c', c - ac - bc + abc))}
        table = {'union': union, 'neither': N - union, 'one': sum(only.values()),
                 'two': S - 3 * abc, 'atleasttwo': S - 2 * abc, 'all': abc}
        if 'none' in q or 'neither' in q:
            kind = 'neither'
        elif 'at least two' in q:
            kind = 'atleasttwo'
        elif 'exactly two' in q:
            kind = 'two'
        elif 'at least one' in q:
            kind = 'union'
        elif 'exactly one' in q or 'only one' in q:
            kind = 'one'
        elif 'all three' in q:
            kind = 'all'
        elif 'only' in q:
            lab = re.search(r'only\s+([A-Za-z]+)', stem.split('How many')[1]).group(1)
            idx = which_set(stem, lab)
            kind = {1: 'onlya', 2: 'onlyb', 3: 'onlyc'}.get(idx)
            if kind:
                table[kind] = only[kind[-1]]
        else:
            kind = None
        if kind is None:
            return None
        return (str(table[kind]), 'three',
                dict(N=N, a=a, b=b, c=c, ab=ab, bc=bc, ac=ac, abc=abc, S=S, union=union, only=only,
                     kind=kind, table=table))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got = solve(i, q['q']['en'], q['options'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
        elif got[0] != key:
            bad.append((i, q['q']['en'], key, got[0], got[2]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b[0], 'key', b[2], 'got', b[3], '|', b[1][:90])
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
