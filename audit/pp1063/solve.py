"""Batch 1063: decide which option of a syllogism row really follows from its two statements."""
import re
import sys

sys.path.insert(0, 'audit/pp1062')
from syl import parse, closure

SUB = re.compile(r'(All|Some|No)\s+([a-z][a-z ]*?)\s+(are|is)\s+(not\s+)?([a-z][a-z ]*?)(?:\.|$)')


def premises(s):
    body = s.split('Statements:', 1)[-1].split('Which conclusion', 1)[0]
    return parse(body)


def option(s):
    st = parse(s)
    return st[0] if len(st) == 1 else None


def entailed(prem, conc):
    if conc is None:
        return False
    cl = closure(prem)
    if conc in cl:
        return True
    kind, a, b = conc
    if kind == 'somenot' and ('no', a, b) in cl:
        return False
    return False


def decide(stem, options):
    prem = premises(stem)
    cl = closure(prem)
    hits = [i for i, o in enumerate(options) if entailed(prem, option(o))]
    if len(hits) == 1:
        return hits[0], cl
    # a conclusion that contradicts the premises can never be the answer
    return (hits[0] if hits else None), cl


def why(prem, conc_key_option):
    """Short reason, by the shape of the two premises."""
    kinds = [(k, a, b) for k, a, b in prem]
    if len(kinds) < 2:
        return None
    (k1, a1, b1), (k2, a2, b2) = kinds[0], kinds[1]
    if k1 == 'all' and k2 == 'all':
        return ('all_all', a1, b1, b2)
    if k1 == 'all' and k2 == 'no':
        return ('all_no', a1, b1, b2)
    if k1 == 'no' and k2 == 'all':
        return ('no_all', a1, a2, b1)
    if k1 == 'some' and k2 == 'all':
        return ('some_all', a1, b1, b2)
    if k1 == 'all' and k2 == 'some':
        return ('all_some', a1, b1, b2)
    if k1 == 'some' and k2 == 'no':
        return ('some_no', a1, b1, b2)
    return None
