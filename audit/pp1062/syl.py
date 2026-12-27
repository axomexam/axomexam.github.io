"""Batch 1062: decide which of two conclusions really follows from a pair of categorical statements."""
import re

SUB = re.compile(r'\b(All|Some|No)\s+([a-z][a-z \-]*?)\s+(are|is)\s+(not\s+)?([a-z][a-z \-]*?)(?:\.|,|$)')


def parse(text):
    """Return (statements, conclusions) as tuples (kind, sub, pred) with kind in all/some/no/somenot."""
    out = []
    for m in SUB.finditer(text):
        kind = m.group(1).lower()
        if kind == 'no':
            kind = 'no'
        elif m.group(4):
            kind = 'somenot'
        out.append((kind, m.group(2).strip().lower(), m.group(5).strip().lower()))
    return out


def closure(st):
    s = set(st)
    changed = True
    while changed:
        changed = False
        alls = [(a, b) for k, a, b in s if k == 'all']
        for x, y in alls:
            for k, a, b in list(s):
                if k == 'all' and a == y:
                    if ('all', x, b) not in s:
                        s.add(('all', x, b)); changed = True
        for x, y in alls:
            for k, a, b in list(s):
                if k == 'no':
                    for pair in (('no', x, b), ('no', b, x)):
                        if pair not in s:
                            s.add(pair); changed = True
                if k in ('some', 'somenot') and a == x:
                    pair = (k, y, b)
                    if pair not in s:
                        s.add(pair); changed = True
        for a, b in list(alls):
            for k, x, y in list(s):
                if k in ('some', 'somenot') and (y, x) == (b, a):
                    if (k, x, a) not in s:
                        s.add((k, x, a)); changed = True
        for k, x, y in list(s):
            if k == 'some' and ('some', y, x) not in s:
                s.add(('some', y, x)); changed = True
        # some(a, b) with b disjoint from c puts some of a outside c
        for k, a, b in list(s):
            if k == 'some':
                for k2, c, d in list(s):
                    if k2 == 'no':
                        if c == b and ('somenot', a, d) not in s:
                            s.add(('somenot', a, d)); changed = True
                        if d == b and ('somenot', a, c) not in s:
                            s.add(('somenot', a, c)); changed = True
        # "No X are Y" converts: "No Y are X"
        for k, x, y in list(s):
            if k == 'no' and ('no', y, x) not in s:
                s.add(('no', y, x)); changed = True
    return s


def follows(st, conc):
    if conc in closure(st):
        return True
    kind, a, b = conc
    # "Some X are not Y" also follows when something is X and X is disjoint from Y
    if kind == 'somenot' and ('no', a, b) in closure(st):
        return False
    return False


def verdict(st, c1, c2):
    f1, f2 = follows(st, c1), follows(st, c2)
    if f1 and f2:
        return 'both'
    if f1:
        return 'one'
    if f2:
        return 'two'
    return 'neither'


def split(text):
    m = re.search(r'Statements?:\s*(.*?)\s*Conclusions?:\s*(.*)$', text)
    return (m.group(1), m.group(2)) if m else (text, '')
