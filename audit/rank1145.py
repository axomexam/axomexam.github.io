"""Batch 1145: recompute every rank, queue and comparison row from its stem."""
import json
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/ranking-order/question-001.json'


def rank_row(stem):
    """the three counting formulas; returns (answer, kind, numbers)"""
    t = re.search(r'(\d+)(?:st|nd|rd|th) from the top', stem)
    b = re.search(r'(\d+)(?:st|nd|rd|th) from the bottom', stem)
    f = re.search(r'(\d+)(?:st|nd|rd|th) from the front', stem)
    k = re.search(r'(\d+)(?:st|nd|rd|th) from the back', stem)
    l = re.search(r'(\d+)(?:st|nd|rd|th) from the left', stem)
    r = re.search(r'(\d+)(?:st|nd|rd|th) from the right', stem)
    n = re.search(r'(?:row|class|queue|list) of (\d+)', stem)
    if 'How many students are there' in stem or 'How many persons are there' in stem:
        if t and b:
            return (t.group(1) and str(int(t.group(1)) + int(b.group(1)) - 1), 'total', dict(a=int(t.group(1)), b=int(b.group(1))))
        if f and k:
            return (str(int(f.group(1)) + int(k.group(1)) - 1), 'total', dict(a=int(f.group(1)), b=int(k.group(1))))
        if l and r:
            return (str(int(l.group(1)) + int(r.group(1)) - 1), 'total', dict(a=int(l.group(1)), b=int(r.group(1))))
        return None
    if 'between' in stem and n:
        N = int(n.group(1))
        for a, b in ((t, b), (l, r), (f, k)):
            if a and b:
                return (str(N - int(a.group(1)) - int(b.group(1))), 'between',
                        dict(N=N, l=int(a.group(1)), r=int(b.group(1))))
        return None
    if n and ('position from the right' in stem or 'rank from the bottom' in stem
              or 'position from the back' in stem or 'position from the left' in stem):
        N = int(n.group(1))
        if l:
            return (str(N - int(l.group(1)) + 1), 'mirror', dict(N=N, r=int(l.group(1)), side='left'))
        if t:
            return (str(N - int(t.group(1)) + 1), 'mirror', dict(N=N, r=int(t.group(1)), side='top'))
        if f:
            return (str(N - int(f.group(1)) + 1), 'mirror', dict(N=N, r=int(f.group(1)), side='front'))
        if r:
            return (str(N - int(r.group(1)) + 1), 'mirror', dict(N=N, r=int(r.group(1)), side='right'))
    return None


HIGH = ['taller', 'older', 'more', 'before', 'right of']
LOW = ['shorter', 'younger', 'less', 'after', 'left of']


def clauses(stem):
    body = stem.split(':')[0] if ':' in stem and 'Among' not in stem.split(':')[0] else stem
    return body


def clauses_of(sent):
    """split a sentence into simple statements, and expand a 'but' half onto the same subject"""
    out = []
    for p in re.split(r'[,;]|,?\s+and\s+', sent):
        p = p.strip()
        if not p:
            continue
        if ' but ' in p:
            a, b = [x.strip() for x in p.split(' but ', 1)]
            out.append(a)
            m = re.match(r'^([A-Z])\b', a)
            out.append('%s is %s' % (m.group(1), b) if m else b)
        else:
            out.append(p)
    return out


def relations(stem):
    """> and < pairs from the statements"""
    body = re.sub(r'^(In a race|In an exam|Among [^:]*|In a row)[:\s,]*', '', stem)
    body = re.sub(r'(Who|How|What)[^.]*$', '', body).strip()
    out, fixed = [], []
    for sent in re.split(r'\.\s|\.$', body):
        for cl in clauses_of(sent):
            m = re.match(r'^([A-Z]) is the (tallest|shortest|oldest|youngest)$', cl)
            if m:
                fixed.append((m.group(1), m.group(2)))
                continue
            m = re.match(r'^([A-Z]) (?:is|got|scored) (\w[\w ]*?) than ([A-Z])$', cl)
            if m:
                x, rel, y = m.group(1), m.group(2), m.group(3)
                if any(w in rel for w in HIGH):
                    out.append((x, y))
                elif any(w in rel for w in LOW):
                    out.append((y, x))
                continue
            m = re.match(r'^([A-Z]) (?:is to the )?(right|left) of ([A-Z])$', cl)
            if m:
                x, side, y = m.group(1), m.group(2), m.group(3)
                out.append((x, y) if side == 'right' else (y, x))
                continue
            m = re.match(r'^([A-Z]) (?:finished )?(before|after) ([A-Z])$', cl)
            if m:
                x, side, y = m.group(1), m.group(2), m.group(3)
                out.append((x, y) if side == 'before' else (y, x))
                continue
    return out, fixed


def order(stem):
    rel, fixed = relations(stem)
    names = sorted({x for p in rel for x in p} | {x for x, _ in fixed})
    better = {n: set() for n in names}
    for x, y in rel:
        better[x].add(y)
    for n, kind in fixed:
        for m in names:
            if m != n:
                better[n].add(m) if kind in ('tallest', 'oldest') else better[m].add(n)
    changed = True
    while changed:                       # transitive closure, so A > B > C also records A > C
        changed = False
        for a in names:
            add = set()
            for b in better[a]:
                add |= better[b]
            if add - better[a]:
                better[a] |= add
                changed = True
    above = {n: set() for n in names}
    for a in names:
        for b in better[a]:
            above[b].add(a)
    return (names, better, above), rel, fixed


def solve(i, stem, opts, key):
    got = rank_row(stem)
    if got:
        return got
    (names, better, above), rel, fixed = order(stem)
    order_seq = sorted(names, key=lambda n: -len(better[n]))

    def one(cands, ask):
        cands = list(cands)
        if len(cands) != 1:
            return None
        return (cands[0], 'order', dict(seq=order_seq, rel=rel, fixed=fixed, above=above, better=better, ask=ask))

    if 'second tallest' in stem:
        return one([n for n in names if len(above[n]) == 1], 'second tallest')
    if 'shortest' in stem:
        return one([n for n in names if not better[n]], 'shortest')
    if 'youngest' in stem:
        return one([n for n in names if not better[n]], 'youngest')
    if 'tallest' in stem:
        return one([n for n in names if not above[n]], 'tallest')
    if 'oldest' in stem:
        return one([n for n in names if not above[n]], 'oldest')
    if 'won the race' in stem:
        return one([n for n in names if not above[n]], 'first')
    if 'highest marks' in stem or 'scored the highest' in stem:
        return one([n for n in names if not above[n]], 'highest')
    if 'in the middle' in stem:
        return one([n for n in names if len(above[n]) == len(better[n])], 'middle')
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
            bad.append((i, q['q']['en'], key, got[0], got[1], got[2]))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b)
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
