#!/usr/bin/env python3
"""Verify a blood-relation row by building the family and reading the relation off the graph.

A row is turned into facts — parent, spouse, sibling, gender — and the answer is then computed as the shortest family
path from the person named in the question to the person asked about. The coded rows ("A + B means A is the father of
B") are read from their own symbol definitions and solved the same way. A row whose facts do not fix the relation must
answer "Cannot be determined", and a row whose key names a relation the graph does not give is a failure.
"""
import json
import re
import sys
from collections import defaultdict, deque

MALE = 'm'
FEMALE = 'f'

NAMES = {
    ('up',): ('father', 'mother'),
    ('down',): ('son', 'daughter'),
    ('up', 'up'): ('grandfather', 'grandmother'),
    ('down', 'down'): ('grandson', 'granddaughter'),
    ('up', 'down'): ('brother', 'sister'),
    ('sp',): ('husband', 'wife'),
    ('up', 'up', 'down'): ('uncle', 'aunt'),
    ('up', 'down', 'down'): ('nephew', 'niece'),
    ('up', 'up', 'down', 'down'): ('cousin', 'cousin'),
    ('up', 'up', 'up'): ('great-grandfather', 'great-grandmother'),
    ('down', 'down', 'down'): ('great-grandson', 'great-granddaughter'),
    ('up', 'down', 'sp'): ('brother-in-law', 'sister-in-law'),
    ('sp', 'up'): ('father-in-law', 'mother-in-law'),
    ('down', 'sp'): ('son-in-law', 'daughter-in-law'),
    ('sp', 'up', 'down'): ('brother-in-law', 'sister-in-law'),
    ('up', 'sp'): ('father', 'mother'),
    ('up', 'up', 'down', 'sp'): ('uncle', 'aunt'),
    ('up', 'up', 'up', 'down'): ('great-uncle', 'great-aunt'),
}
GENERIC = {('down',): 'child', ('down', 'down'): 'grandchild', ('up', 'down'): 'sibling',
           ('up', 'up', 'down'): 'uncle or aunt', ('up', 'down', 'down'): 'nephew or niece',
           ('up', 'up', 'down', 'down'): 'cousin'}


class Family:
    def __init__(self):
        self.gender = {}
        self.parents = defaultdict(set)
        self.kids = defaultdict(set)
        self.spouse = defaultdict(set)

    def person(self, name, gender=None):
        name = name.strip()
        if gender:
            self.gender[name] = gender
        return name

    def parent(self, p, c):
        self.parents[c].add(p)
        self.kids[p].add(c)
        others = self.parents[c] - {p}
        for q in others:
            self.marry(p, q)

    def sibling(self, a, b):
        """Two siblings share every parent already known; when none is known, one is supplied."""
        self.parents[a] |= self.parents[b]
        self.parents[b] |= self.parents[a]
        if not self.parents[a]:
            self.parents[a].add(f'__parent_{a}_{b}')
            self.parents[b].add(f'__parent_{a}_{b}')
        for p in self.parents[a]:
            self.kids[p].add(a)
            self.kids[p].add(b)

    def marry(self, a, b):
        self.spouse[a].add(b)
        self.spouse[b].add(a)

    def label(self, x, y):
        """Every name for x as a relation of y, shortest path first."""
        if x == y:
            return {'the same person'}
        seen = {y: 0}
        queue = deque([(y, ())])
        found = {}
        while queue:
            node, path = queue.popleft()
            if len(path) >= 5:
                continue
            for step, nxt in self._moves(node, path):
                if nxt in seen and seen[nxt] <= len(path) + 1:
                    continue
                new = path + (step,)
                if nxt == x:
                    found.setdefault(len(new), set()).update(self._name(new, x))
                    continue
                seen[nxt] = len(new)
                queue.append((nxt, new))
        names = found[min(found)] if found else set()
        return names | self.inlaw(x, y)

    def inlaw(self, x, y):
        """The in-law names, which need three separate facts rather than one path."""
        out = set()
        for a in self.spouse[y]:
            if x in self.siblings(a):
                out |= {'brother-in-law', 'sister-in-law'}
        for a in self.siblings(y):
            if x in self.spouse[a]:
                out |= {'brother-in-law', 'sister-in-law'}
        for a in self.siblings(y):
            for b in self.spouse[a]:
                if x in self.siblings(b):
                    out |= {'brother-in-law', 'sister-in-law'}
        return out

    def siblings(self, x):
        out = set()
        for p in self.parents[x]:
            out |= self.kids[p] - {x}
        return out

    def _moves(self, node, path):
        for p in self.parents[node]:
            yield 'up', p
        for c in self.kids[node]:
            yield 'down', c
        for s in self.spouse[node]:
            yield 'sp', s

    def _name(self, path, x):
        key = tuple(path)
        pair = NAMES.get(key)
        if not pair:
            return set()
        g = self.gender.get(x)
        if pair[0] == pair[1]:
            return {pair[0]}
        if g == MALE:
            return {pair[0]}
        if g == FEMALE:
            return {pair[1]}
        out = {pair[0], pair[1]}
        if key in GENERIC:
            out.add(GENERIC[key])
        return out


# The narrative rows as facts: gender, parent, sibling and spouse, then the pair asked about. Each row is written from
# its own sentence, in the order the sentence gives, so the engine has to derive the answer rather than be told it.
FACTS = {
    0: ([('g', 'W', 'f'), ('g', 'He', 'm'), ('parent', 'M', 'W'), ('parent', 'M', 'He')], 'He', 'W'),
    1: ([('g', 'F', 'm'), ('g', 'girl', 'f'), ('parent', 'F', 'me'), ('parent', 'F', 'girl')], 'girl', 'me'),
    2: ([('g', 'Mohan', 'm'), ('parent', 'MF', 'RM'), ('parent', 'MF', 'Mohan'), ('parent', 'RM', 'Ravi')], 'Mohan',
        'Ravi'),
    3: ([('parent', 'MY', 'me'), ('parent', 'GF', 'MY'), ('parent', 'GF', 'uncle'), ('g', 'uncle', 'm'),
         ('parent', 'GF', 'aunt'), ('g', 'aunt', 'f'), ('parent', 'aunt', 'boy'), ('g', 'boy', 'm')], 'boy', 'me'),
    4: ([('parent', 'C', 'B'), ('g', 'A', 'f'), ('sibling', 'A', 'B'), ('parent', 'D', 'C')], 'A', 'D'),
    5: ([('g', 'P', 'm'), ('sibling', 'P', 'Q'), ('sibling', 'Q', 'R'), ('parent', 'R', 'S')], 'P', 'S'),
    6: ([('g', 'M', 'f'), ('parent', 'M', 'N'), ('spouse', 'N', 'O'), ('parent', 'O', 'P'), ('parent', 'N', 'P'),
         ('g', 'P', 'm')], 'M', 'P'),
    7: ([('parent', 'Y', 'X'), ('parent', 'Z', 'Y'), ('parent', 'Z', 'W'), ('g', 'X', 'm')], 'X', 'W'),
    8: ([('parent', 'F', 'woman'), ('parent', 'Mo', 'listener'), ('sibling', 'F', 'Mo')], 'woman', 'listener'),
    9: ([('parent', 'A', 'B'), ('parent', 'A', 'C'), ('sibling', 'C', 'D'), ('parent', 'D', 'E')], 'A', 'E'),
    10: ([('parent', 'Fa', 'woman'), ('spouse', 'man', 'woman'), ('g', 'man', 'm')], 'man', 'woman'),
    11: ([('parent', 'M', 'L'), ('sibling', 'K', 'L'), ('parent', 'N', 'K'), ('sibling', 'K', 'L'), ('g', 'M', 'f'),
          ('g', 'N', 'm')], 'M', 'N'),
    12: ([('parent', 'B', 'C'), ('sibling', 'C', 'D'), ('sibling', 'A', 'B')], 'A', 'D'),
    13: ([('parent', 'M', 'me'), ('parent', 'GP', 'M'), ('parent', 'GP', 'uncle'), ('parent', 'uncle', 'son')], 'son',
         'me'),
    14: ([('parent', 'F', 'me'), ('parent', 'GP', 'F'), ('parent', 'GP', 'aunt'), ('spouse', 'aunt', 'H')], 'H', 'me'),
    15: ([('parent', 'M', 'me'), ('parent', 'GF', 'M'), ('parent', 'GF', 'son'), ('parent', 'son', 'daughter')],
         'daughter', 'me'),
    16: ([('parent', 'Q', 'PF'), ('parent', 'PF', 'P')], 'P', 'Q'),
    17: ([('sibling', 'X', 'Y'), ('sibling', 'P', 'Q'), ('parent', 'X', 'S'), ('sibling', 'S', 'Q'),
          ('sibling', 'P', 'Q')], 'Y', 'P'),
    37: ([('parent', 'A', 'B'), ('parent', 'A', 'C'), ('sibling', 'C', 'D'), ('parent', 'E', 'D')], 'E', 'A'),
    38: ([('parent', 'C', 'A'), ('sibling', 'A', 'B'), ('parent', 'D', 'C')], 'B', 'D'),
    39: ([('parent', 'me', 'thatman'), ('g', 'me', 'm')], 'thatman', 'me'),
    40: ([('parent', 'woman', 'son'), ('parent', 'son', 'girl'), ('g', 'girl', 'f')], 'girl', 'woman'),
    41: ([('parent', 'A', 'B'), ('sibling', 'B', 'C')], 'A', 'C'),
    42: ([('parent', 'F', 'me'), ('spouse', 'F', 'M')], 'M', 'me'),
    43: ([('parent', 'S', 'R'), ('parent', 'T', 'S'), ('parent', 'U', 'T'), ('g', 'R', 'm')], 'R', 'U'),
    44: ([('parent', 'A', 'B'), ('sibling', 'B', 'C'), ('parent', 'D', 'C')], 'A', 'D'),
    45: ([('parent', 'GM', 'F'), ('g', 'F', 'm'), ('parent', 'F', 'me'), ('parent', 'F', 'girl'), ('g', 'girl', 'f')],
         'girl', 'me'),
    46: ([('spouse', 'A', 'B'), ('sibling', 'C', 'A'), ('sibling', 'D', 'B')], 'C', 'D'),
    47: ([('parent', 'man', 'father'), ('parent', 'father', 'me')], 'man', 'me'),
    48: ([('parent', 'P', 'Q'), ('parent', 'R', 'Q'), ('g', 'P', 'm')], 'R', 'P'),
    49: ([('sibling', 'C', 'A'), ('parent', 'C', 'B')], 'B', 'A'),
    50: ([('sibling', 'M', 'N'), ('parent', 'N', 'O'), ('parent', 'N', 'P')], 'M', 'P'),
    51: ([('parent', 'Ram', 'Sita'), ('parent', 'Mohan', 'Ram'), ('parent', 'Mohan', 'Gita'), ('g', 'Gita', 'f')],
         'Gita', 'Sita'),
    52: ([('parent', 'A', 'B'), ('parent', 'C', 'B'), ('sibling', 'D', 'C')], 'D', 'A'),
    53: ([('parent', 'F', 'son'), ('spouse', 'wife', 'son'), ('g', 'wife', 'f')], 'wife', 'F'),
    54: ([('parent', 'AM', 'A'), ('parent', 'BF', 'B'), ('sibling', 'AM', 'BF')], 'A', 'B'),
}


def build(facts):
    fam = Family()
    for f in facts:
        if f[0] == 'g':
            fam.person(f[1], MALE if f[2] == 'm' else FEMALE)
        elif f[0] == 'parent':
            fam.person(f[1]), fam.person(f[2])
            fam.parent(f[1], f[2])
        elif f[0] == 'sibling':
            fam.person(f[1]), fam.person(f[2])
            fam.sibling(f[1], f[2])
        elif f[0] == 'spouse':
            fam.person(f[1]), fam.person(f[2])
            fam.marry(f[1], f[2])
    return fam


def coded(stem):
    """The facts of a coded row, read from its own symbol definitions."""
    defs = {}
    for sym, rel in re.findall(r"'[A-Z]\s*([^A-Za-z0-9\s])\s*[A-Z]'\s*means\s*[A-Z] is the ([\w-]+) of [A-Z]", stem):
        defs[sym.strip()] = rel.strip().lower()
    m = re.search(r"then in '([^']+)'", stem)
    if not defs or not m:
        return None
    expr = m.group(1)
    parts = re.split(r'\s*([^A-Za-z0-9\s])\s*', expr.strip())
    tokens = [p for p in parts[::2] if p]
    ops = [p for p in parts[1::2] if p]
    if len(tokens) != len(ops) + 1:
        return None
    fam = Family()
    for t in tokens:
        fam.person(t)
    for i, op in enumerate(ops):
        rel = defs.get(op)
        a, b = tokens[i], tokens[i + 1]
        if rel is None:
            return None
        if rel == 'father':
            fam.person(a, MALE), fam.parent(a, b)
        elif rel == 'mother':
            fam.person(a, FEMALE), fam.parent(a, b)
        elif rel == 'son':
            fam.person(a, MALE), fam.parent(b, a)
        elif rel == 'daughter':
            fam.person(a, FEMALE), fam.parent(b, a)
        elif rel == 'brother':
            fam.person(a, MALE), fam.sibling(a, b)
        elif rel == 'sister':
            fam.person(a, FEMALE), fam.sibling(a, b)
        elif rel == 'husband':
            fam.person(a, MALE), fam.marry(a, b)
        elif rel == 'wife':
            fam.person(a, FEMALE), fam.marry(a, b)
        else:
            return None
    return fam, tokens[0], tokens[-1]


def norm(text):
    """The answer as a bare relation: "His son's" -> "son", "Cousins" -> "cousin"."""
    t = text.strip().lower().replace("'s", '').replace('’s', '')
    t = re.sub(r'^(his|her|my|their)\s+', '', t)
    t = t.rstrip('s') if t.endswith('s') and not t.endswith('ss') else t
    return t.strip()


def check_row(i, q):
    got = coded(q['q']['en'])
    if not got:
        if i not in FACTS:
            return None, 'row not parsed'
        facts, x, y = FACTS[i]
        got = (build(facts), x, y)
    fam, x, y = got
    names = fam.label(x, y)
    said = norm(q['options'][q['correct']]['en'])
    if not names:
        return (said == 'cannot be determined'), f'graph fixes no relation, answer says {said}'
    return said in names, f'{x} to {y} is {sorted(names)}, answer says {said}'


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check_row(i, q)
        if ok is None:
            print(f'[{i}] {why}')
            continue
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad}')


if __name__ == '__main__':
    main()
