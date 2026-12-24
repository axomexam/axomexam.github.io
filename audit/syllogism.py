#!/usr/bin/env python3
"""Verify a syllogism row by checking entailment on small models.

Each statement is read as a set relation: "all A are B" is A ⊆ B, "some A are B" is A ∩ B ≠ ∅, "no A is B" is A ∩ B = ∅,
"some A are not B" is A \\ B ≠ ∅, and "X is a Y" puts the named thing inside Y. A conclusion follows only if it holds in
every model of the premises, so the row is checked by looking for a countermodel: three elements are enough for the
figures this bank uses, and an individual, when a row names one, is the first element.

The predicate of a statement written with a verb — "all birds can fly", "all dogs bark" — is the verb phrase itself, and
the phrases that name the same property in different words are folded together in NORM, so "can fly" in a statement and
"flying things" in a conclusion are the same predicate.
"""
import itertools
import re

NORM = {
    'can fly': 'fly', 'flying': 'fly', 'fly': 'fly', 'flying things': 'fly', 'cannot fly': 'not-fly',
    'flow': 'flow', 'flows': 'flow', 'flowing': 'flow', 'flowing things': 'flow',
    'conduct electricity': 'conduct', 'conducts electricity': 'conduct', 'conductors': 'conduct',
    'bark': 'bark', 'barks': 'bark', 'barking': 'bark', 'barking animals': 'bark',
    'study': 'study', 'studies': 'study', 'studying': 'study', 'studying people': 'study',
    'sail': 'sail', 'sails': 'sail', 'sailing': 'sail', 'sailing things': 'sail',
    'twinkle': 'twinkle', 'twinkles': 'twinkle', 'twinkling': 'twinkle', 'twinkling things': 'twinkle',
    'smell': 'smell', 'smells': 'smell', 'smelly': 'smell', 'smelly things': 'smell',
    'have pages': 'pages', 'has pages': 'pages', 'with pages': 'pages', 'objects with pages': 'pages',
    'read': 'read', 'reads': 'read', 'readers': 'read',
    'have rhythm': 'rhythm', 'has rhythm': 'rhythm', 'rhythmic': 'rhythm', 'rhythmic things': 'rhythm',
    'have legs': 'legs', 'has legs': 'legs', 'with legs': 'legs', 'objects with legs': 'legs',
    'sing': 'sing', 'sings': 'sing', 'singing': 'sing', 'singing things': 'sing',
    'write': 'write', 'writes': 'write', 'writers': 'write',
    'eat meat': 'meat', 'eats meat': 'meat', 'meat eaters': 'meat',
    'reflect light': 'reflect', 'reflects light': 'reflect', 'reflecting': 'reflect',
    'reflecting things': 'reflect',
    'make mistakes': 'mistakes', 'makes mistakes': 'mistakes', 'who make mistakes': 'mistakes',
    'reach the sea': 'reach', 'reaches the sea': 'reach',
    'receive rivers': 'receive', 'receive rivers from them': 'receive',
    'are mortal': 'mortal', 'mortal': 'mortal', 'mortals': 'mortal', 'may not fly': 'not-fly',
    'expand on heating': 'expand', 'expands on heating': 'expand',
    'need food': 'food', 'needs food': 'food', 'reach deep sea': 'reach deep', 'reaches deep sea': 'reach deep',
}
ARTICLES = re.compile(r'^(?:a|an|the)\s+', re.I)
ARE = re.compile(r'^(.+?)\s+(are not|is not|are|is)\s+(.+)$')
VERB = re.compile(r'^(.*?)\s+(' + '|'.join([
    r'can fly', r'cannot fly', r'may not fly', r'fly',
    r'flows?', r'barks?', r'stud(?:y|ies)', r'sails?', r'twinkles?', r'smells?', r'reads?', r'sings?', r'writes?',
    r'eats? meat', r'needs? food', r'ha(?:s|ve) pages', r'ha(?:s|ve) legs', r'ha(?:s|ve) rhythm', r'ha(?:s|ve) wings',
    r'conducts? electricity', r'reach(?:es)? the sea', r'reach(?:es)? deep seas?', r'receives? rivers',
    r'makes? mistakes',
    r'reflects? light', r'expands? on heating',
]) + r')$')


IRREGULAR = {'men': 'man', 'women': 'woman', 'children': 'child', 'people': 'person', 'feet': 'foot',
             'teeth': 'tooth', 'mice': 'mouse'}


def singular(word):
    if word in IRREGULAR:
        return IRREGULAR[word]
    if word.endswith('ies') and len(word) > 4:
        return word[:-3] + 'y'
    if word.endswith('sses'):
        return word[:-2]
    if word.endswith('s') and not word.endswith('ss'):
        return word[:-1]
    return word


def normalise(pred):
    p = pred.strip().rstrip('.').lower()
    p = ARTICLES.sub('', p)
    p = re.sub(r'\b(things|people|objects|ones)\b', '', p).strip()
    p = re.sub(r'\s+', ' ', p)
    p = NORM.get(p, p)
    return ' '.join(singular(w) for w in p.split())


def parse_clause(clause):
    """One statement or conclusion, as (quantifier, subject, predicate)."""
    c = clause.strip().rstrip('.').strip()
    quant = 'is'
    if c.lower().startswith('all '):
        quant, c = 'all', c[4:]
    elif c.lower().startswith('some '):
        quant, c = 'some', c[5:]
    elif c.lower().startswith('no '):
        quant, c = 'no', c[3:]
    m = ARE.match(c)
    if m:
        subject, verb, pred = m.group(1), m.group(2), m.group(3)
        q = 'some-not' if verb.endswith('not') else quant
        return q, normalise(subject), normalise(pred)
    m = VERB.match(c)
    if m:
        return quant, normalise(m.group(1)), normalise(m.group(2))
    raise ValueError(f'cannot read clause: {clause!r}')


def split_parts(text):
    """The two statements and the two conclusions of a row."""
    body = re.sub(r'^Statements:\s*', '', text.strip())
    body = re.split(r'Conclusions:\s*', body)[0]
    premises = [p.strip() for p in re.split(r'(?<=\.)\s+', body) if p.strip()]
    concl = re.split(r'Conclusions:\s*', text)[1]
    concl = re.split(r'Which conclusion', concl)[0]
    concl = re.sub(r'\bI\.\s*', '|', concl)
    concl = re.sub(r'\bII\.\s*', '|', concl)
    conclusions = [c.strip() for c in concl.split('|') if c.strip()]
    return premises, conclusions


def holds(model, clause, individual):
    quant, subj, pred = clause
    ext = model
    if quant == 'is':
        return individual in ext.get(pred, set())
    a, b = ext.get(subj, set()), ext.get(pred, set())
    if quant == 'all':
        return a <= b
    if quant == 'some':
        return bool(a & b)
    if quant == 'no':
        return not (a & b)
    if quant == 'some-not':
        return bool(a - b)
    raise ValueError(quant)


def follows(premises, conclusion, domain=3):
    """True when every model of the premises satisfies the conclusion."""
    terms = {p[1] for p in premises} | {p[2] for p in premises} | {conclusion[1], conclusion[2]}
    individual = any(p[0] == 'is' for p in premises) or conclusion[0] == 'is'
    names = [t for t in terms if t]
    for bits in itertools.product(range(1 << domain), repeat=len(names)):
        model = {n: {e for e in range(domain) if bits[i] >> e & 1} for i, n in enumerate(names)}
        if not all(holds(model, p, 0) for p in premises):
            continue
        # School syllogisms read "all A are B" as saying that A is not empty, so a model with no A at all is not one
        # the row allows.
        if any(p[0] == 'all' and not model.get(p[1]) for p in premises):
            continue
        if not holds(model, conclusion, 0):
            return False
    return True


def check(i, q):
    s = q['q']['en']
    said = q['options'][q['correct']]['en']
    try:
        premises, conclusions = split_parts(s)
        pre = [parse_clause(p) for p in premises]
        con = [parse_clause(c) for c in conclusions]
    except Exception as exc:  # noqa: BLE001 - the message is the report
        return None, f'could not read the row: {exc}'
    one, two = follows(pre, con[0]), follows(pre, con[1])
    label = {(True, True): 'Both I and II follow', (True, False): 'Only I follows',
             (False, True): 'Only II follows', (False, False): 'Neither I nor II follows'}[(one, two)]
    return said == label, (f'I ({conclusions[0].rstrip(".")[:34]}) holds {one}, II '
                           f'({conclusions[1].rstrip(".")[:34]}) holds {two}, so {label}, answer says {said}')


def main():
    import json
    import sys
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is None:
            bad += 1
            print(f'[{i}] UNRECOGNISED: {why}')
        elif ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
