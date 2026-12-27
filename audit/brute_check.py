"""Independent re-check: no closure rules, no topological sort - enumerate every model and see if the key holds."""
import itertools
import json
import re
import sys


def terms_of(text):
    return sorted({t.strip().lower() for k, a, b in st_of(text) for t in (a, b)})


KW = re.compile(r'(All|Some|No)\s+([a-z][a-z ]*?)\s+(are|is)\s+(not\s+)?([a-z][a-z ]*?)(?:\.|,|$)')


def st_of(text):
    out = []
    for m in KW.finditer(text):
        k = m.group(1).lower()
        k = 'somenot' if (k == 'some' and m.group(4)) else k
        out.append((k, m.group(2).strip().lower(), m.group(5).strip().lower()))
    return out


def holds(kind, a, b, model):
    A, B = model[a], model[b]
    if kind == 'all':
        return A <= B
    if kind == 'no':
        return not (A & B)
    if kind == 'some':
        return bool(A & B)
    return bool(A - B)


def models(terms, n=3):
    subs = [frozenset(c) for r in range(n + 1) for c in itertools.combinations(range(n), r)]
    for combo in itertools.product(subs, repeat=len(terms)):
        yield dict(zip(terms, combo))


def syllogism_verdict(prem, concl):
    """Return set of conclusions that hold in every model of the premises."""
    terms = sorted({t for _, a, b in prem + concl for t in (a, b)})
    if len(terms) > 5:
        return None
    good = []
    for model in models(terms):
        if all(holds(k, a, b, model) for k, a, b in prem):
            good.append(model)
    if not good:
        return None
    return [c for c in concl if all(holds(*c, model=m) for m in good)]


def check_syllogism_file(path, two_conclusions):
    qs = json.load(open(path, encoding='utf8'))
    bad, undet = [], []
    for i, q in enumerate(qs):
        text = q['q']['en']
        body = text.split('Statements:', 1)[-1]
        prem_txt = body.split('Conclusions:', 1)[0] if 'Conclusions:' in body else body.split('Which', 1)[0]
        prem = st_of(prem_txt)
        if two_conclusions:
            cc = body.split('Conclusions:', 1)[-1]
            parts = re.split(r'\bI\.\s*|\bII\.\s*', cc)
            opts = [st_of(parts[1]), st_of(parts[2])]
            if any(len(o) != 1 for o in opts):
                undet.append(i)
                continue
            good = syllogism_verdict(prem, [opts[0][0], opts[1][0]])
            key = q['options'][q['correct']]['en'].lower()
            if good is None:
                undet.append(i)
                continue
            f1, f2 = opts[0][0] in good, opts[1][0] in good
            want = ('both' if f1 and f2 else 'one' if f1 else 'two' if f2 else 'neither')
            got = ('one' if 'only conclusion i follows' in key else 'two' if 'only conclusion ii follows' in key
                   else 'both' if 'both' in key else 'neither')
            if want != got:
                bad.append((i, want, got))
        else:
            opts = [o['en'] for o in q['options']]
            parsed = [st_of(o) for o in opts]
            if any(len(p) != 1 for p in parsed):
                undet.append(i)
                continue
            good = syllogism_verdict(prem, [p[0] for p in parsed])
            if good is None:
                undet.append(i)
                continue
            hits = [j for j, p in enumerate(parsed) if p[0] in good]
            if len(hits) != 1 or hits[0] != q['correct']:
                bad.append((i, hits, q['correct']))
    return len(qs), bad, undet


def check_conditional_file(path):
    qs = json.load(open(path, encoding='utf8'))
    bad, undet = [], []
    for i, q in enumerate(qs):
        text = q['q']['en']
        m = re.search(r'If (.+?), then (.+?)\.', text)
        if not m:
            undet.append(i)
            continue
        p, r = m.group(1).strip().rstrip('.'), m.group(2).strip().rstrip('.')
        rest = text.split(m.group(0), 1)[1].split('Conclusions:')[0].strip().rstrip('.')
        cc = text.split('Conclusions:', 1)[-1].split('Which conclusion')[0]
        parts = re.split(r'\bI\.\s*|\bII\.\s*', re.sub(r'^\s*I\.\s*', '', cc))
        if len(parts) != 2:
            undet.append(i)
            continue
        atoms = [p, r]
        concl = [re.sub(r'^(It is not true that )', '', x.strip().rstrip('.')).lower() for x in parts]
        negs = [x.strip().lower().startswith('it is not true that') for x in parts]
        names = [a.strip().lower() for a in atoms]
        good = []
        for P in (0, 1):
            for R in (0, 1):
                if P and not R:
                    continue  # P -> R violated
                m2 = {names[0]: bool(P), names[1]: bool(R)}
                restv = rest.strip().rstrip('.').lower()
                if restv == names[0]:
                    ok = bool(P)
                elif restv == names[1]:
                    ok = bool(R)
                elif restv == 'it is not true that ' + names[0]:
                    ok = not P
                elif restv == 'it is not true that ' + names[1]:
                    ok = not R
                else:
                    return len(qs), [], list(range(len(qs)))
                if ok:
                    good.append(m2)
        truth = []
        for c, ng in zip(concl, negs):
            val = all((m2.get(c, False) != ng) for m2 in good)
            truth.append(val)
        f1, f2 = truth
        want = 'both' if f1 and f2 else 'one' if f1 else 'two' if f2 else 'neither'
        key = q['options'][q['correct']]['en'].lower()
        got = ('one' if 'only conclusion i follows' in key else 'two' if 'only conclusion ii follows' in key
               else 'both' if 'both' in key else 'neither')
        if want != got:
            bad.append((i, want, got))
    return len(qs), bad, undet


def check_chain_file(path, ring):
    qs = json.load(open(path, encoding='utf8'))
    bad, undet = [], []
    for i, q in enumerate(qs):
        s = q['q']['en']
        names = sorted(set(re.findall(r'\b([A-F])\b', s)))
        pairs = [m for m in re.findall(
            r'([A-F]) (?:is (?:shorter|lighter|younger|less)\w* than|scored less than|lives on a lower floor than|'
            r'finished before|is ahead of) ([A-F])', s)]
        pairs += re.findall(r"([A-F])'s birthday is before ([A-F])'s", s)
        pairs += re.findall(r"([A-F])'s book is above ([A-F])'s book", s)
        pairs += re.findall(r'([A-F]) sits (?:somewhere|immediately) to the left of ([A-F])', s)
        pairs += re.findall(r'([A-F]) sits immediately to the left of ([A-F])', s)
        answer_set = set()
        any_ok = False
        for perm in itertools.permutations(names):
            pos = {n: j for j, n in enumerate(perm)}
            ok = True
            for a, b in pairs:
                if ring:
                    if (pos[b] - 1) % len(names) != pos[a]:
                        ok = False
                        break
                elif pos[a] >= pos[b]:
                    ok = False
                    break
            if not ok:
                continue
            any_ok = True
            answer_set.add(answer_of(s, perm, ring))
        if not any_ok or len(answer_set) != 1:
            undet.append((i, len(answer_set), any_ok))
            continue
        if str(list(answer_set)[0]) != q['options'][q['correct']]['en']:
            bad.append((i, list(answer_set)[0], q['options'][q['correct']]['en']))
    return len(qs), bad, undet


def answer_of(s, perm, ring):
    n = len(perm)
    seq = list(perm)
    tail = s.split('. ')[-1]
    m = re.search(r'exactly between ([A-F]) and ([A-F])', tail)
    if m:
        a, b = sorted((seq.index(m.group(1)), seq.index(m.group(2))))
        return seq[(a + b) // 2]
    m = re.search(r'between ([A-F]) and ([A-F])', tail)
    if m:
        if ring:
            d = abs(seq.index(m.group(1)) - seq.index(m.group(2)))
            return min(d, n - d) - 1
        return abs(seq.index(m.group(1)) - seq.index(m.group(2))) - 1
    m = re.search(r'exactly between ([A-F]) and ([A-F])', tail)
    if m:
        a, b = sorted((seq.index(m.group(1)), seq.index(m.group(2))))
        return seq[(a + b) // 2]
    m = re.search(r'opposite ([A-F])', tail)
    if m:
        return seq[(seq.index(m.group(1)) + n // 2) % n]
    m = re.search(r'(immediately|second) to the (left|right) of ([A-F])', tail)
    if m:
        step = 1 if m.group(1) == 'immediately' else 2
        i = seq.index(m.group(3))
        j = (i - step) % n if m.group(2) == 'left' else (i + step) % n
        return seq[j]
    m = re.search(r'(third|second) from the (left|right)', tail)
    if m:
        step = 3 if m.group(1) == 'third' else 2
        return seq[step - 1] if m.group(2) == 'left' else seq[n - step]
    if 'extreme left' in tail:
        return seq[0]
    if 'extreme right' in tail:
        return seq[-1]
    for w, j in [('tallest', n - 1), ('heaviest', n - 1), ('oldest', n - 1), ('highest', n - 1),
                 ('top floor', n - 1), ('top shelf', n - 1), ('latest', n - 1), ('last birthday', n - 1),
                 ('last month', n - 1)]:
        if w in tail:
            return seq[j]
    for w, j in [('shortest', 0), ('lightest', 0), ('youngest', 0), ('lowest', 0), ('bottom floor', 0),
                 ('bottom shelf', 0), ('first in the queue', 0), ('earliest', 0), ('first', 0)]:
        if w in tail:
            return seq[j]
    for w, j in [('third', 2), ('second', 1), ('fourth', 3)]:
        if w in tail:
            return seq[j]
    m = re.search(r'floor (\d)', tail) or re.search(r'shelf (\d)', tail)
    if m:
        return seq[int(m.group(1)) - 1]
    return None


if __name__ == '__main__':
    base = 'data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/'
    for name, fn in [
        ('1063 syllogism', lambda: check_syllogism_file(base + 'syllogism/question-001.json', False)),
        ('1062 statement-conclusion (categorical)', lambda: check_syllogism_file(base + 'statement-conclusion/question-001.json', True)),
        ('1062 statement-conclusion (conditional)', lambda: check_conditional_file(base + 'statement-conclusion/question-001.json')),
        ('1060 puzzles', lambda: check_chain_file(base + 'puzzles/question-001.json', False)),
        ('1061 seating', lambda: check_chain_file(base + 'seating-arrangement/question-001.json', None)),
    ]:
        if name.startswith('1061'):
            row = check_chain_file(base + 'seating-arrangement/question-001.json', False)
            row2 = None
            print(name, 'row-form', row[0], 'contradicted', row[1][:5], 'undetermined', len(row[2]))
            continue
        n, bad, undet = fn()
        print(name, 'rows', n, 'contradicted', bad[:5], 'undetermined', len(undet))
