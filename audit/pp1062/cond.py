"""Batch 1062: decide conditional and instantiation rows, where the categorical engine does not apply."""
import re


def neg(p):
    p = p.strip().rstrip('.')
    if p.lower().startswith('it is not true that '):
        return p[len('It is not true that '):]
    return 'not ' + p


def lit(t):
    t = t.strip().rstrip('.')
    t = re.sub(r'^(I|II)\.\s*', '', t)
    low = t.lower()
    if low.startswith('it is not true that '):
        return neg(t[len('It is not true that '):])
    return t


def conditional(text):
    """Return (facts, concl1, concl2) for a "If P then Q" row, or None."""
    body = text.split('Statements:', 1)[-1]
    m = re.search(r'If (.+?), then (.+?)\.', body)
    if not m:
        return None
    p, q = m.group(1).strip(), m.group(2).strip().rstrip('.')
    rest = body[m.end():].split('Conclusions:')[0].replace('Statements:', '').strip()
    concl = body.split('Conclusions:', 1)[1] if 'Conclusions:' in body else ''
    parts = re.split(r'\bII\.\s*', re.sub(r'^\s*I\.\s*', '', concl))
    if len(parts) != 2:
        return None
    c1, c2 = lit(parts[0]), lit(parts[1])
    return (p, q), rest, c1, c2


def norm(t):
    return re.sub(r'\s+', ' ', t.strip().rstrip('.')).lower()


def entailed(p, q, rest, c):
    """Unit propagation on one implication: P -> Q with the given extra premise."""
    r = lit(rest)
    p, q, r, c = norm(p), norm(q), norm(r), norm(c)
    known = set()
    if r == p:
        known.add('P')
    elif r == q:
        known.add('Q')
    elif r == neg(p):
        known.add('NP')
    elif r == neg(q):
        known.add('NQ')
    if 'P' in known:
        known.add('Q')
    if 'NQ' in known:
        known.add('NP')
    mapc = {p: 'P', q: 'Q', norm(neg(p)): 'NP', norm(neg(q)): 'NQ'}
    return mapc.get(c) in known


def verdict(text):
    got = conditional(text)
    if not got:
        return None
    (p, q), rest, c1, c2 = got
    f1, f2 = entailed(p, q, rest, c1), entailed(p, q, rest, c2)
    return 'both' if f1 and f2 else 'one' if f1 else 'two' if f2 else 'neither'


def instantiation(text):
    """'All X are Y. Ravi is in the group of X.' rows."""
    m = re.search(r'All ([a-z ]+?) are ([a-z ]+?)\. (\w+) is in the group of ([a-z ]+?)\.', text)
    if not m:
        return None
    x, y, who, grp = m.groups()
    concl = text.split('Conclusions:', 1)[1]
    parts = re.split(r'\bII\.\s*', re.sub(r'^\s*I\.\s*', '', concl))
    f1 = grp == x and parts[0].strip().startswith(who + ' is in the group of ' + y)
    f2 = grp == x and parts[1].strip().startswith(who + ' is in the group of ' + y)
    return 'both' if f1 and f2 else 'one' if f1 else 'two' if f2 else 'neither'
