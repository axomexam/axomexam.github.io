"""Independent check of batch 859: decide every inequality row from its own text.

The stem is parsed back into a chain, all integer assignments in a small range are enumerated, and the four
options are classified against them. A "definitely true" row must have exactly one entailed option, a
"definitely false" row exactly one contradicted option, and the key must be that option.
"""
import itertools
import json
import re
import sys

P = sys.argv[1] if len(sys.argv) > 1 else (
    'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/inequality/question-001.json')
d = json.load(open(P, encoding='utf8'))

OPS = {'>': lambda a, b: a > b, '≥': lambda a, b: a >= b, '=': lambda a, b: a == b,
       '≤': lambda a, b: a <= b, '<': lambda a, b: a < b}
TOKEN = re.compile(r'([A-Z])\s*([<>=≥≤])\s*([A-Z])')


def parse_chain(text):
    body = text.split(',')[0]
    body = body.replace('If ', '')
    return [(m.group(1), m.group(2), m.group(3)) for m in TOKEN.finditer(body)]


def models(chain):
    vs = sorted({v for x, _r, y in chain for v in (x, y)})
    out = []
    for vals in itertools.product(range(7), repeat=len(vs)):
        env = dict(zip(vs, vals))
        if all(OPS[r](env[x], env[y]) for x, r, y in chain):
            out.append(env)
    return out


problems = []
for i, q in enumerate(d):
    chain = parse_chain(q['q']['en'])
    if len(chain) < 2:
        problems.append((i, 'chain not parsed', q['q']['en']))
        continue
    ms = models(chain)
    if not ms:
        problems.append((i, 'chain has no model', q['q']['en']))
        continue
    stem = q['q']['en']
    asks_false = any(p in stem for p in ('definitely false', 'never be true', 'never hold',
                                         'certainly wrong'))
    asks_true = any(p in stem for p in ('definitely true', 'must be true', 'necessarily holds',
                                        'concluded for certain', 'follows for sure'))
    if asks_true == asks_false:
        problems.append((i, 'question type unclear', q['q']['en']))
        continue

    verdicts = []
    for o in q['options']:
        m = TOKEN.fullmatch(o['en'].strip())
        if not m:
            verdicts.append(None)
            continue
        x, r, y = m.group(1), m.group(2), m.group(3)
        hits = sum(1 for env in ms if OPS[r](env[x], env[y]))
        verdicts.append('entailed' if hits == len(ms) else ('contradicted' if hits == 0 else 'possible'))

    if any(v is None for v in verdicts):
        problems.append((i, 'option not parseable', [o['en'] for o in q['options']]))
        continue
    want = 'entailed' if asks_true else 'contradicted'
    good = [j for j, v in enumerate(verdicts) if v == want]
    if len(good) != 1:
        problems.append((i, f'{len(good)} options are {want}', [o['en'] for o in q['options']], verdicts))
        continue
    if good[0] != q['correct']:
        problems.append((i, 'key is not the decided option',
                         q['options'][q['correct']]['en'], q['options'][good[0]]['en']))

    # a pair stated directly in the chain makes the item trivial
    if (chain[0][0], chain[-1][2]) not in [(x, y) for x, _r, y in chain]:
        pass

print(f'rows: {len(d)}  decided: {len(d) - len(problems)}  problems: {len(problems)}')
for p in problems[:12]:
    print('  ', p)
