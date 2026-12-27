"""Batch 1074: blood-relation chains — build the little family from the statements and name the relation."""
import itertools
import re

STMT = re.compile(r'(\w+) is the (father|mother|son|daughter|sister|brother|husband|wife) of (\w+)')
ASK = re.compile(r'How is (\w+) related to (\w+)\?')
FEM = {'mother', 'daughter', 'sister', 'wife'}
MALE = {'father', 'son', 'brother', 'husband'}
NAMES = {
    'P': ('father', 'mother'), 'PP': ('grandfather', 'grandmother'),
    'C': ('son', 'daughter'), 'CC': ('grandson', 'granddaughter'),
    'S': ('brother', 'sister'), 'PC': ('brother', 'sister'),
    'PS': ('uncle', 'aunt'), 'SC': ('nephew', 'niece'),
    'PSC': ('cousin', 'cousin'), 'PSS': ('cousin', 'cousin'),
    'Sp': ('husband', 'wife'), 'SpP': ('father-in-law', 'mother-in-law'),
    'CSp': ('son-in-law', 'daughter-in-law'), 'SSp': ('brother-in-law', 'sister-in-law'),
    'PSp': ('father', 'mother'), 'SP': ('father', 'mother'),
}


def build(stem):
    gender, parent, spouse, sibs = {}, {}, set(), set()
    for who, rel, of in STMT.findall(stem):
        gender[who] = 'f' if rel in FEM else 'm'
        if rel in ('father', 'mother'):
            parent.setdefault(of, set()).add(who)
        elif rel in ('son', 'daughter'):
            parent.setdefault(who, set()).add(of)
        elif rel in ('sister', 'brother'):
            sibs.add(frozenset((who, of)))
        else:
            spouse.add(frozenset((who, of)))
            gender[of] = 'm' if rel == 'wife' else 'f'
    for _ in range(3):
        for pair in spouse:
            a, b = tuple(pair)
            for kid in list(parent):
                ps = parent.get(kid, set())
                if a in ps and b not in ps:
                    ps.add(b)
                if b in ps and a not in ps:
                    ps.add(a)
        for pair in sibs:
            a, b = tuple(pair)
            if parent.get(a):
                parent.setdefault(b, set()).update(parent[a])
            if parent.get(b):
                parent.setdefault(a, set()).update(parent[b])
    kids = {}
    for c, ps in parent.items():
        for p in ps:
            kids.setdefault(p, set()).add(c)
    for p in list(kids):
        kids[p] |= {q for pair in sibs for x in pair if x in kids[p]
                    for q in ([y for y in pair if y != x])}
    return {'gender': gender, 'parent': parent, 'kids': kids, 'spouse': spouse, 'sibs': sibs}


def step(fam, person, move):
    if move == 'P':
        return set(fam['parent'].get(person, set()))
    if move == 'C':
        return set(fam['kids'].get(person, set()))
    if move == 'S':
        out = set()
        for pair in fam['sibs']:
            if person in pair:
                out |= set(pair) - {person}
        for ps in [fam['parent'].get(person, set())]:
            for p in ps:
                out |= fam['kids'].get(p, set()) - {person}
        return out
    out = set()
    for pair in fam['spouse']:
        if person in pair:
            out |= set(pair) - {person}
    return out


def names_for(fam, target, start, gender=None):
    """Every name this family supports for 'target is start's ___'."""
    found = set()
    for length in (1, 2, 3):
        for combo in itertools.product('PCS', ['P', 'C', 'S', 'Sp'], repeat=0) or []:
            pass
        for combo in itertools.product('PCSSp' if False else ['P', 'C', 'S', 'Sp'], repeat=1):
            pass
        for combo in itertools.product(['P', 'C', 'S', 'Sp'], repeat=length):
            here = {start}
            for move in combo:
                nxt = set()
                for p in here:
                    nxt |= step(fam, p, move)
                here = nxt
                if not here:
                    break
            if target in here:
                key = ''.join(combo)
                pair = NAMES.get(key)
                if pair:
                    if gender == 'm':
                        found.add(pair[0])
                    elif gender == 'f':
                        found.add(pair[1])
                    else:
                        found.update(pair)
    return found


def solve(q):
    f = ASK.search(q['q']['en'])
    if not f:
        return None, None
    a, b = f.groups()
    fam = build(q['q']['en'])
    names = names_for(fam, a, b, fam['gender'].get(a))
    if not names:
        return None, None
    hits = [j for j, o in enumerate(q['options']) if o['en'] in names]
    return sorted(names), hits
