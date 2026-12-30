#!/usr/bin/env python3
"""Build inequality explanations from the chain each row states."""
import json
import re

sys_path = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/inequality/question-001.json'
qs = json.load(open('/tmp/b1350.json', encoding='utf8'))
S = json.load(open('/tmp/ineq_solved.json', encoding='utf8'))


def norm(s):
    return s.replace('≤', '<=').replace('≥', '>=').replace('–', '-')


def parse(stmt):
    toks = re.findall(r'[A-Z]|<=|>=|<|>|=', norm(stmt))
    return [(toks[i], toks[i + 1], toks[i + 2]) for i in range(0, len(toks) - 2, 2)]


def solve(edges):
    par = {}

    def find(x):
        par.setdefault(x, x)
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for a, op, b in edges:
        if op == '=':
            ra, rb = find(a), find(b)
            if ra != rb:
                par[ra] = rb
    less, leq = set(), set()
    for a, op, b in edges:
        ra, rb = find(a), find(b)
        if op == '<':
            less.add((ra, rb))
        elif op == '<=':
            leq.add((ra, rb))
        elif op == '>':
            less.add((rb, ra))
        elif op == '>=':
            leq.add((rb, ra))
    changed = True
    while changed:
        changed = False
        for (a, b) in list(less | leq):
            for (c, d) in list(less | leq):
                if b != c:
                    continue
                strict = (a, b) in less or (c, d) in less
                if strict and (a, d) not in less:
                    less.add((a, d)); leq.add((a, d)); changed = True
                elif not strict and (a, d) not in leq and (a, d) not in less:
                    leq.add((a, d)); changed = True
    return find, less, leq


def rel(find, less, leq, x, y):
    rx, ry = find(x), find(y)
    if rx == ry:
        return '=', f'{x} = {y}', f'{x} = {y}'
    if (rx, ry) in less:
        return '<', f'{x} < {y}', f'{x} < {y}'
    if (rx, ry) in leq:
        return '<=', f'{x} <= {y}', f'{x} <= {y}'
    return None, f'nothing in the chain links {x} and {y}', f'{x} আৰু {y} ৰ মাজত শৃংখলাত একো সম্পৰ্ক নাই'


ANS_AS = {'Only conclusion I follows': 'কেৱল সিদ্ধান্ত I অনুসৰণ কৰে',
          'Only conclusion II follows': 'কেৱল সিদ্ধান্ত II অনুসৰণ কৰে',
          'Both conclusions follow': 'দুয়োটা সিদ্ধান্ত অনুসৰণ কৰে',
          'Neither conclusion follows': 'কোনো সিদ্ধান্তই অনুসৰণ নকৰে'}
LBL_AS = dict(ANS_AS)
NEED_AS = {'Only conclusion I follows': 'I অনুসৰণ কৰি II নকৰা',
           'Only conclusion II follows': 'II অনুসৰণ কৰি I নকৰা',
           'Both conclusions follow': 'দুয়োটাই অনুসৰণ কৰা',
           'Neither conclusion follows': 'দুয়োটাই অনুসৰণ নকৰা'}

out = {}
for i, q in enumerate(qs):
    en = q['q']['en']
    m = re.search(r'Statements?:\s*(.+?)\.\s*Conclusions?:\s*(.+)$', en)
    stmt, concl_part = m.group(1), norm(m.group(2))
    edges = parse(stmt)
    find, less, leq = solve(edges)
    cons = re.findall(r'(I{1,2})\.\s*([A-Z])\s*(<=|>=|<|>|=)\s*([A-Z])', concl_part)
    stat = {}
    for lab, a, op, b in cons:
        kind, _e, _a = rel(find, less, leq, a, b)
        ok = {'=': kind == '=', '<': kind == '<', '<=': kind in ('<', '<=', '='),
              '>': rel(find, less, leq, b, a)[0] == '<',
              '>=': rel(find, less, leq, b, a)[0] in ('<', '<=', '=')}[op]
        stat[lab] = (ok, f'{a} {op} {b}', kind)
    key = q['options'][q['correct']]['en']
    wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    fI, cI, kI = stat['I']
    fII, cII, kII = stat['II']
    def phrase(lab, a, op, b):
        if op in ('>', '>='):
            a, b, op = b, a, ('<' if op == '>' else '<=')
        kind, _e, _a = rel(find, less, leq, a, b)
        if kind is None:
            return None, f'no link between {a} and {b}', f'{a} আৰু {b} ৰ মাজত কোনো সম্পৰ্ক নাই'
        sym = {'=': '=', '<': '<', '<=': '≤'}[kind]
        return kind, f'{a} {sym} {b}', f'{a} {sym} {b}'
    kI, eI, eIa = phrase('I', cons[0][1], cons[0][2], cons[0][3])
    kII, eII, eIIa = phrase('II', cons[1][1], cons[1][2], cons[1][3])
    def side(ok, e, c, kind):
        if ok:
            return e
        if kind is None:
            return f'{e}, so {c} does not follow'
        return f'only {e}, which does not give {c}'
    fact = (f'The chain {stmt} gives {side(fI, eI, cI, kI)} for conclusion I and {side(fII, eII, cII, kII)} '
            f'for conclusion II, so {key[0].lower() + key[1:]}.')
    why = []
    for w in wrongs:
        need = {'Only conclusion I follows': 'I to hold while II fails',
                'Only conclusion II follows': 'II to hold while I fails',
                'Both conclusions follow': 'both conclusions to hold',
                'Neither conclusion follows': 'both conclusions to fail'}[w]
        bad = []
        if w in ('Only conclusion I follows', 'Both conclusions follow') and not fI:
            bad.append('I does not follow')
        if w in ('Only conclusion II follows', 'Both conclusions follow') and not fII:
            bad.append('II does not follow')
        if w == 'Only conclusion I follows' and fII:
            bad.append('II does follow')
        if w == 'Only conclusion II follows' and fI:
            bad.append('I does follow')
        if w == 'Neither conclusion follows' and (fI or fII):
            bad.append('at least one of them follows')
        why.append(f'{w} would need {need}, but ' + ' and '.join(bad))
    clause = f'With conclusion I reading {cI} and conclusion II reading {cII}, ' + '; '.join(why) + '.'
    def sidea(ok, e, c, kind):
        if ok:
            return e
        if kind is None:
            return f'{e}, গতিকে {c} নহয়'
        return f'কেৱল {e}, যিয়ে {c} নিদিয়ে'
    fact_as = (f'শৃংখলা {stmt} ৰ পৰা I ৰ বাবে {sidea(fI, eIa, cI, kI)} আৰু II ৰ বাবে {sidea(fII, eIIa, cII, kII)} '
               f'পোৱা যায়, গতিকে {ANS_AS[key]}।')
    why_as = []
    for w in wrongs:
        bad = []
        if w in ('Only conclusion I follows', 'Both conclusions follow') and not fI:
            bad.append('I অনুসৰণ নকৰে')
        if w in ('Only conclusion II follows', 'Both conclusions follow') and not fII:
            bad.append('II অনুসৰণ নকৰে')
        if w == 'Only conclusion I follows' and fII:
            bad.append('II অনুসৰণ কৰে')
        if w == 'Only conclusion II follows' and fI:
            bad.append('I অনুসৰণ কৰে')
        if w == 'Neither conclusion follows' and (fI or fII):
            bad.append('এটাতো অনুসৰণ কৰে')
        why_as.append(f'{LBL_AS[w]} বুলি ক\'বলৈ {NEED_AS[w]} লাগে, কিন্তু ' + ' আৰু '.join(bad))
    clause_as = f'সিদ্ধান্ত I {cI} আৰু সিদ্ধান্ত II {cII} হোৱাৰ বাবে, ' + ', '.join(why_as) + '।'
    out[str(i)] = (fact, clause, fact_as, clause_as)

json.dump(out, open('audit/expl-ineq-1350.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
