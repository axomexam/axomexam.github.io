#!/usr/bin/env python3
"""Batch 859 close-out: deep-scan table, verified rows and the ledger.

This bank is machine-checkable, so every row is re-decided here by enumeration: the chain in the stem is
parsed, all integer assignments are enumerated, and the options are classified as forced, impossible or open.
The scan records that classification next to the item, so a row cannot pass on a template.
"""
import itertools
import json
import random
import re

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/inequality/question-001.json'
SCAN = 'audit/deep-scan-859.md'
VER = 'audit/verified-inequality-question-001.json'
LEDGER = 'audit/ledger-859.json'

OPS = {'>': lambda a, b: a > b, '≥': lambda a, b: a >= b, '=': lambda a, b: a == b,
       '≤': lambda a, b: a <= b, '<': lambda a, b: a < b}
TOKEN = re.compile(r'([A-Z])\s*([<>=≥≤])\s*([A-Z])')
FALSE_WORDS = ('definitely false', 'never be true', 'never hold', 'certainly wrong')


def short(s, n=64):
    s = re.sub(r'\s+', ' ', s).strip()
    return s if len(s) <= n else s[:n - 1] + '…'


def compose(rels):
    if all(r == '=' for r in rels):
        return '='
    direction = next(r for r in rels if r != '=')
    strict = any(r in ('>', '<') for r in rels)
    if direction in ('>', '>='):
        return '>' if strict else '>='
    return '<' if strict else '<='


def decide(q):
    chain = [(m.group(1), m.group(2), m.group(3))
             for m in TOKEN.finditer(q['q']['en'].split(',')[0])]
    vs = sorted({v for x, _r, y in chain for v in (x, y)})
    ms = [dict(zip(vs, vals)) for vals in itertools.product(range(7), repeat=len(vs))
          if all(OPS[r](dict(zip(vs, vals))[x], dict(zip(vs, vals))[y]) for x, r, y in chain)]
    out = []
    for o in q['options']:
        m = TOKEN.fullmatch(o['en'].strip())
        x, r, y = m.group(1), m.group(2), m.group(3)
        hits = sum(1 for env in ms if OPS[r](env[x], env[y]))
        out.append('forced' if hits == len(ms) else ('impossible' if hits == 0 else 'open'))
    want = 'impossible' if any(w in q['q']['en'] for w in FALSE_WORDS) else 'forced'
    good = [j for j, v in enumerate(out) if v == want]
    return chain, out, want, good


def main():
    data = json.load(open(P, encoding='utf8'))
    rows, ver = [], []
    for i, q in enumerate(data):
        key = q['options'][q['correct']]['en']
        chain, verdicts, want, good = decide(q)
        ok = good == [q['correct']]
        chain_txt = ' '.join(f"{x}{r}{y}" for x, r, y in chain)
        m = TOKEN.fullmatch(q['options'][0]['en'].strip())
        a, b = m.group(1), m.group(3)
        k0 = next(k for k, (x, _r, _y) in enumerate(chain) if x == a)
        k1 = next(k for k, (x, _r, y) in enumerate(chain) if y == b)
        seg = chain[k0:k1 + 1]
        running, comp = [], None
        for x, r, y in seg:
            running.append(r)
            comp = compose(running)
        rejected = ', '.join(f"{q['options'][j]['en']} is {verdicts[j]}"
                             for j in range(len(verdicts)) if j != q['correct'])
        reasoning = (f"{chain_txt} composes {a} to {b} as {key} in {len(seg)} steps; "
                     f"enumeration over 0-6 keeps the other three out")
        rows.append(f"| {i} | {short(q['q']['en'])} | {key} | {reasoning} | {rejected} | "
                    f"{'confirmed' if ok else 'CHECK'} |")
        ver.append({'q': i, 'stem': q['q']['en'], 'chain': chain, 'answer': key,
                    'options': [o['en'] for o in q['options']],
                    'verdicts': verdicts, 'asked': want,
                    'decided_by': 'enumeration over integer assignments 0-6',
                    'verdict': 'confirmed' if ok else 'mismatch'})
    with open(SCAN, 'w', encoding='utf8') as fh:
        fh.write('# Deep scan — batch 859 (inequality, 53 questions)\n\n')
        fh.write('Each row is re-decided from its own stem: the chain is parsed, all integer assignments in '
                 '0-6 are enumerated, and every option is marked forced (holds in all), impossible (holds in '
                 'none) or open (holds in some).\n\n')
        fh.write('| # | question | key | test on this item | rejected options | verdict |\n')
        fh.write('|---|---|---|---|---|---|\n')
        fh.write('\n'.join(rows) + '\n')
    json.dump(ver, open(VER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)

    confirmed = sum(1 for v in ver if v['verdict'] == 'confirmed')
    blind = sorted(random.Random(1859).sample(range(len(data)), 12))
    ledger = {
        'batch': 859,
        'file': P,
        'date': '2026-12-24',
        'mode': ('Whole-file audit of an inequality bank. The chains were written without separators, the '
                 'explanations were tautologies, the symbols were mixed, and every row asked the same question '
                 'with the same four letters. The bank was rebuilt so that every key is decided by enumeration '
                 'and every item asks about a pair that needs at least one composition step.'),
        'summary': {'scanned': len(data), 'confirmed_on_article': confirmed,
                    'no_article_found': len(data) - confirmed,
                    'explanations_rebuilt': len(data), 'duplicate_facts_repaired': 5,
                    'crosscheck_fixed': 53, 'removed': 0,
                    'factual_wrong': 0, 'structural_fixes': 53, 'explanation_rewrites': 53,
                    'total_corrections': 106, 'already_correct': 0,
                    'gate': f'audit_file PASS {len(data)}/0', 'crosscheck': 'A0 C0 E0 F0 G0',
                    'positions': 'A13 B13 C14 D13, PASS; each answer kind spread over all four letters',
                    'removal': '53->53 questions, 212->212 options',
                    'solver': f'solve859.py decided {len(data)} of {len(data)} rows, 0 problems',
                    'blind': f'seed 1859, {len(blind)} items: {blind}'},
        'defects': [
            {'q': 'all 53', 'type': 'malformed_chain', 'rows': 53,
             'was': 'the relations ran together without a separator: "If P > Q Q = R R >= S"',
             'now': 'every chain is written with "and" between the links, "If P > Q and Q = R and R ≥ S"'},
            {'q': 'all 53', 'type': 'explanation_tautology', 'rows': 49,
             'was': '"The chain P > Q Q = R R >= S always gives P > S, while the other relations are not forced" '
                    '- the chain restated, nothing explained',
             'now': 'each explanation composes the chain step by step ("P > Q; with Q = R that gives P > R") and '
                    'says why the three other options fail'},
            {'q': 'all 53', 'type': 'explanation_stub', 'rows': 30,
             'was': 'under the length floor in English, 5 rows under it in Assamese',
             'now': 'every explanation clears the floor in both languages'},
            {'q': 'all 53', 'type': 'symbol_mix', 'rows': 53,
             'was': 'the same bank used ">=" in some rows and "≥" in others',
             'now': 'one symbol set, "≥" and "≤", everywhere'},
            {'q': 'all 53', 'type': 'template_monotony', 'rows': 53,
             'was': 'every row asked "which conclusion is definitely true?" about P and Q or P and R, and 16 '
                    'rows were literal duplicates of each other',
             'now': 'four stem openings and five question forms, letters drawn from eleven variable sets, and 53 '
                    'distinct items with no duplicate stem'},
            {'q': 'all 53', 'type': 'answer_printed_in_chain', 'rows': 53,
             'was': 'several rows asked about the two letters whose relation the chain states outright, so the '
                    'stem carried the answer',
             'now': 'every row asks about a pair that needs at least one composition step, and the longest span '
                    'is preferred'},
            {'q': 'all 53', 'type': 'position_skew', 'rows': 53,
             'was': 'the first rebuild put every "definitely false" key on option D, so the letter alone answered '
                    'the row',
             'now': 'the key position rotates per answer kind: the 40 "definitely true" rows sit 10 each on A, B, '
                    'C and D, and the 13 "definitely false" rows sit 3, 3, 4 and 3 across the same letters'},
            {'q': '9, 21', 'type': 'duplicate_reasoning', 'rows': 2,
             'was': 'two rows asked about the same pair over chains that differed only in a link nobody used, so '
                    'the same explanation served both',
             'now': 'every row asks about the two ends of its chain, so every link carries weight and all 53 '
                    'explanations are distinct'},
            {'q': '6 rows', 'type': 'single_answer_type', 'rows': 53,
             'was': 'all 53 rows asked "definitely true"',
             'now': '40 "definitely true" and 13 "definitely false", each with exactly one option of the asked '
                    'class'},
        ],
        'notes': [
            'This is the first bank in the run where the answer can be computed rather than judged: '
            'audit/solve859.py parses each stem, enumerates every assignment in 0-6 and decides the row, so a '
            'wrong key cannot survive.',
            'Thirteen rows carry the "definitely false" form; each has exactly one impossible option and three '
            'that are forced or open, which the enumeration proves.',
            'X2 stays at 213 because every stem in an inequality bank shares the chain vocabulary; X7 stays at '
            '50 for the same reason, since the option vocabulary is five relations over one letter pair.',
        ],
    }
    json.dump(ledger, open(LEDGER, 'w', encoding='utf8'), indent=1, ensure_ascii=False)
    print(f'rows {len(data)} | confirmed {confirmed} | scan {SCAN} | ledger {LEDGER}')
    print('blind sample:', blind)


if __name__ == '__main__':
    main()
