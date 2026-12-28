"""Batch 1146: decide every syllogism by enumerating the regions of a Venn diagram."""
import itertools
import json
import re
import sys

F = 'data/exams/assam-police/logical-reasoning/verbal-reasoning/syllogism/question-001.json'

ALIAS = {                      # the same idea written two ways in one stem
    'have wing': 'wing', 'winged': 'wing', 'flowing': 'flow',
}


def norm(term):
    t = term.strip().lower().rstrip('.')
    t = re.sub(r'^(a|an|the)\s+', '', t)
    t = re.sub(r'^who\s+', '', t)
    t = re.sub(r'\s+(thing|things|person|persons|creature|creatures|one|ones|being|beings)$',
               lambda m: '' if len(t.split()) > 1 else ' ' + m.group(1), t).strip()
    words = t.split()
    def sing(w):
        if w.endswith(('ous', 'us', 'is', 'ss', 'as', 'ness')):
            return w
        if w.endswith('ies') and len(w) > 4:
            return w[:-3] + 'y'
        if w.endswith(('xes', 'zes', 'ches', 'shes')):
            return w[:-2]
        if w.endswith('ses'):
            return w[:-1]
        if w.endswith('s') and len(w) > 3:
            return w[:-1]
        return w
    if words:
        words[-1] = sing(words[-1])
    if len(words) > 1:
        words[0] = sing(words[0])
    t = ' '.join(words)
    return ALIAS.get(t, t)


VERBS = {'have', 'has', 'need', 'needs', 'conduct', 'conducts', 'live', 'lives', 'flow', 'flows', 'revolve',
         'revolves', 'reflect', 'reflects', 'play', 'plays', 'eat', 'eats', 'fly', 'flies', 'run', 'runs', 'grow',
         'grows', 'make', 'makes', 'carry', 'carries', 'drink', 'drinks', 'produce', 'produces', 'use', 'uses',
         'like', 'likes', 'read', 'reads', 'write', 'writes', 'build', 'builds', 'kill', 'kills', 'bark', 'barks'}


def parse_sentence(s):
    s = s.strip().rstrip('.')
    m = re.match(r'^All (.+?) (?:are|is) (?:a |an )?(.+)$', s)
    if m:
        return ('all', norm(m.group(1)), norm(m.group(2)))
    m = re.match(r'^No (.+?) (?:is|are) (?:a |an )?(.+)$', s)
    if m:
        return ('no', norm(m.group(1)), norm(m.group(2)))
    m = re.match(r'^Some (.+?) (?:are|is) not (?:a |an )?(.+)$', s)
    if m:
        return ('somenot', norm(m.group(1)), norm(m.group(2)))
    m = re.match(r'^Some (.+?) (?:are|is) (?:a |an )?(.+)$', s)
    if m:
        return ('some', norm(m.group(1)), norm(m.group(2)))
    m = re.match(r'^(.+?) (?:is|are) (?:a |an )?(.+)$', s)
    if m:
        return ('all', norm(m.group(1)), norm(m.group(2)))     # a singular fact, with the subject existing
    # "All metals conduct electricity", "No bird lives in water", "Some students play cricket", "Earth revolves"
    words = s.split()
    quant = {'All': 'all', 'No': 'no', 'Some': 'some'}.get(words[0]) if words else None
    start_i = 1 if quant else 0
    for j in range(start_i + 1, len(words)):
        if words[j] in VERBS:
            subj = ' '.join(words[start_i:j])
            pred = ' '.join(words[j:])
            if subj:
                return (quant or 'all', norm(subj), norm(pred))
    return None


def split_stem(stem):
    m = re.match(r'^Statements:\s*(.+?)\.?\s*Conclusion:\s*(.+?)\.?\s*Is the conclusion valid\?', stem)
    if not m:
        return None, None
    st = [x.strip() for x in re.split(r'(?<=[a-z])\.\s+', m.group(1)) if x.strip()]
    return st, m.group(2).strip()


def holds(kind, x, y, regions, nonempty):
    """does this statement hold in the model"""
    if kind == 'all':
        return all(not (x in r and y not in r) for r in nonempty) and any(x in r for r in nonempty)
    if kind == 'no':
        return all(not (x in r and y in r) for r in nonempty)
    if kind == 'some':
        return any(x in r and y in r for r in nonempty)
    if kind == 'somenot':
        return any(x in r and y not in r for r in nonempty)
    return False


def decide(premises, conclusion):
    terms = sorted({t for p in premises for t in (p[1], p[2])} | {conclusion[1], conclusion[2]})
    idx = {t: i for i, t in enumerate(terms)}
    regions = []
    for mask in range(1 << len(terms)):
        regions.append(frozenset(t for t in terms if mask >> idx[t] & 1))
    models = 0
    for bits in itertools.product([False, True], repeat=len(regions)):
        nonempty = [r for r, b in zip(regions, bits) if b]
        if not nonempty:
            continue
        if all(holds(p[0], p[1], p[2], regions, nonempty) for p in premises):
            models += 1
            if not holds(conclusion[0], conclusion[1], conclusion[2], regions, nonempty):
                return False, terms, models, nonempty
    return models > 0, terms, models, []


def solve(i, stem, opts, key):
    st, con = split_stem(stem)
    if st is None:
        return None
    premises = [parse_sentence(x) for x in st]
    conclusion = parse_sentence(con)
    if any(p is None for p in premises) or conclusion is None:
        return None
    ok, terms, models, witness = decide(premises, conclusion)
    ans = 'Yes, it logically follows' if ok else 'No, it does not follow'
    return (ans, 'syllogism',
            dict(premises=premises, conclusion=conclusion, terms=terms, models=models, ok=ok, witness=witness))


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
        print('  MISMATCH', b[0], b[2], '->', b[3], '|', b[1][:90])
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
