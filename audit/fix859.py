"""Batch 859: inequality bank, 53 rows.

Findings: the chains were written without separators ("If P > Q Q = R R >= S"), 49 of 53 explanations were
tautologies that only repeated the chain, 30 were below the length floor, the comparison symbols were mixed
(">=" next to "≥"), every row asked the same question, and all 53 rows used the letters P, Q, R, S.

Each key here is decided by enumeration: a chain is satisfied by a set of integer assignments, a relation is
"definitely true" when it holds in all of them and "definitely false" when it holds in none. Every row asks
about a pair that needs at least one composition step, so no answer is printed in the chain, and every row is
unique. The type "inequality_direct" tells the audit that symbolic options need no translation.
"""
import itertools
import json
import random

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/inequality/question-001.json'
d = json.load(open(P, encoding='utf8'))

SYM = {'>=': '≥', '<=': '≤'}
REL = ['>', '>=', '=', '<=', '<']
HOLD = {
    '>': lambda a, b: a > b,
    '>=': lambda a, b: a >= b,
    '=': lambda a, b: a == b,
    '<=': lambda a, b: a <= b,
    '<': lambda a, b: a < b,
}
NOTE = {
    '=': ("Every link carries equality, so the two sides must match exactly",
          "প্ৰতিটো খাপেই সমতা, সেয়ে দুয়োফালে একেই হ'ব লাগে"),
    '>': ("The strict sign in the run keeps the result strict, so equality is impossible",
          "শিকলিত থকা কঠোৰ চিনে ফলাফলটো কঠোৰ ৰাখে, সেয়ে সমতা অসম্ভৱ"),
    '<': ("The strict sign in the run keeps the result strict, so equality is impossible",
          "শিকলিত থকা কঠোৰ চিনে ফলাফলটো কঠোৰ ৰাখে, সেয়ে সমতা অসম্ভৱ"),
    '>=': ("No sign in the run is strict, so the result stays at 'at least' and equality is still open",
           "শিকলিত কোনো কঠোৰ চিন নাই, সেয়ে ফলাফল সমান বা ডাঙৰ হৈ ৰয় আৰু সমতা এতিয়াও সম্ভৱ"),
    '<=': ("No sign in the run is strict, so the result stays at 'at most' and equality is still open",
           "শিকলিত কোনো কঠোৰ চিন নাই, সেয়ে ফলাফল সমান বা সৰু হৈ ৰয় আৰু সমতা এতিয়াও সম্ভৱ"),
}
ASKS = {
    'true': ["which conclusion is definitely true?", "which of these must be true?",
             "which relation necessarily holds?", "which statement can be concluded for certain?",
             "which conclusion follows for sure?"],
    'false': ["which conclusion is definitely false?", "which of these can never be true?",
              "which relation can never hold?", "which statement is certainly wrong?"],
}
ASKS_AS = {
    'true': ["কোনটো সিদ্ধান্ত নিশ্চিতভাৱে সঁচা?", "কোনটো নিশ্চিতভাৱে সত্য?",
             "কোন সম্পৰ্ক বাধ্যতামূলকভাৱে সত্য?", "কোনটো কথা নিশ্চিতভাৱে কোৱা যায়?"],
    'false': ["কোনটো সিদ্ধান্ত নিশ্চিতভাৱে অসত্য?", "কোনটো কেতিয়াও সত্য হ'ব নোৱাৰে?",
              "কোন সম্পৰ্ক কেতিয়াও নহয়?", "কোনটো কথা নিশ্চিতভাৱে ভুল?"],
}
PRE = ["If {c}, ", "Given {c}, ", "From {c}, ", "When {c}, "]
PRE_AS = ["যদি {c}, ", "{c} হ'লে, ", "{c} ৰ পৰা, ", "যেতিয়া {c}, "]


def sym(r):
    return SYM.get(r, r)


def compose(rels):
    if all(r == '=' for r in rels):
        return '='
    direction = next(r for r in rels if r != '=')
    strict = any(r in ('>', '<') for r in rels)
    if direction in ('>', '>='):
        return '>' if strict else '>='
    return '<' if strict else '<='


def span(pair, chain):
    a, b = pair
    k0 = next(k for k, (x, _r, _y) in enumerate(chain) if x == a)
    k1 = next(k for k, (x, _r, y) in enumerate(chain) if y == b)
    return k1 - k0 + 1


def classify(vars_, chain, a, b, hi=6):
    ms = []
    for vals in itertools.product(range(hi + 1), repeat=len(vars_)):
        env = dict(zip(vars_, vals))
        if all(HOLD[r](env[x], env[y]) for x, r, y in chain):
            ms.append(env)
    res = {}
    for r in REL:
        hits = sum(1 for m in ms if HOLD[r](m[a], m[b]))
        res[r] = 'entailed' if hits == len(ms) else ('contradicted' if hits == 0 else 'possible')
    return res


VARSETS = [['P', 'Q', 'R'], ['P', 'Q', 'R', 'S'], ['A', 'B', 'C'], ['A', 'B', 'C', 'D'],
           ['X', 'Y', 'Z'], ['M', 'N', 'O'], ['W', 'X', 'Y', 'Z'], ['L', 'M', 'N'],
           ['K', 'L', 'M'], ['T', 'U', 'V'], ['J', 'K', 'L', 'M']]

pool = []
for vs in VARSETS:
    for n in (2, 3):
        if n + 1 > len(vs):
            continue
        for rels in itertools.product(['>', '<', '>=', '<=', '='], repeat=n):
            pool.append((vs, [(vs[i], rels[i], vs[i + 1]) for i in range(n)]))

rng = random.Random(859)
rng.shuffle(pool)

rows, seen, seen_why = [], set(), set()
for vs, chain in pool:
    if len(rows) == len(d):
        break
    # only the two ends of the chain: every link must matter, or two rows can differ in a link nobody uses
    pairs = [(chain[0][0], chain[-1][2])]

    def build(a, b, kind):
        res = classify(vs, chain, a, b)
        k0 = next(k for k, (x, _r, _y) in enumerate(chain) if x == a)
        k1 = next(k for k, (x, _r, y) in enumerate(chain) if y == b)
        seg = chain[k0:k1 + 1]
        comp = compose([r for _x, r, _y in seg])
        if kind == 'true':
            non_ent = [r for r in REL if res[r] != 'entailed']
            if res[comp] != 'entailed' or len(non_ent) < 3:
                return None
            return comp, non_ent, seg
        con = [r for r in REL if res[r] == 'contradicted']
        non_con = [r for r in REL if res[r] != 'contradicted']
        if len(non_con) < 3 or not con:
            return None
        return con[0], non_con, seg

    made = None
    want_false = len(rows) % 4 == 3
    kinds = ['false'] if want_false else ['true']
    for kind in kinds:
        for a, b in pairs:
            out = build(a, b, kind)
            if not out:
                continue
            key_rel, rest, seg = out
            others = [r for r in rest if r != key_rel]
            rng.shuffle(others)
            opts = [key_rel] + others[:3]
            if len(set(opts)) != 4:
                continue
            opt_txt = [f"{a} {sym(r)} {b}" for r in opts]
            idx = len(rows)
            q_en = (PRE[idx % len(PRE)].format(c=' and '.join(f'{x} {sym(r)} {y}' for x, r, y in chain))
                    + ASKS[kind][idx % len(ASKS[kind])])
            sig = (q_en, tuple(sorted(opt_txt)))
            if sig in seen:
                continue
            seen.add(sig)
            made = (kind, a, b, key_rel, opt_txt, seg)
            break
        if made:
            break
    if not made:
        continue
    kind, a, b, key_rel, opt_txt, seg = made

    chain_en = ' and '.join(f"{x} {sym(r)} {y}" for x, r, y in chain)
    chain_as = ' আৰু '.join(f"{x} {sym(r)} {y}" for x, r, y in chain)

    running, cum = [], []
    for x, r, y in seg:
        running.append(r)
        cum.append((y, compose(running)))
    deriv_en = f"{seg[0][0]} {sym(seg[0][1])} {seg[0][2]}"
    deriv_as = f"{seg[0][0]} {sym(seg[0][1])} {seg[0][2]}"
    for i, (y, c) in enumerate(cum[1:], start=1):
        x, r, _ = seg[i]
        deriv_en += f"; with {x} {sym(r)} {y} that gives {a} {sym(c)} {y}"
        deriv_as += f"; {x} {sym(r)} {y} ৰ সৈতে লগ হৈ {a} {sym(c)} {y} হয়"
    comp = cum[-1][1]

    n_links = len(seg)
    lead_en = {2: "Two links, not one", 3: "Three links, not one"}.get(n_links, f"{n_links} links, not one")
    lead_as = {2: "ইয়াত এটা নহয়, দুটা খাপ জড়িত", 3: "ইয়াত এটা নহয়, তিনিটা খাপ জড়িত"}.get(
        n_links, f"ইয়াত এটা নহয়, {n_links} টা খাপ জড়িত")

    if kind == 'true':
        why_en = (f"{lead_en}: {deriv_en}. {NOTE[comp][0]}. So {a} {sym(comp)} {b} holds in every "
                  f"arrangement, while the options that reverse the relation, or that ask for a strict gap the "
                  f"chain does not guarantee, fail in at least one arrangement.")
        why_as = (f"{lead_as}: {deriv_as}। {NOTE[comp][1]}। গতিকে প্ৰতিটো ক্ষেত্রত {a} "
                  f"{sym(comp)} {b} সত্য; আনহাতে বিপৰীত সম্পৰ্ক দিয়া বা শিকলিয়ে নিদিয়া কঠোৰতা দাবী কৰা "
                  f"বিকল্পবোৰ কোনো এক ক্ষেত্রত অসত্য হৈ পৰে।")
    else:
        why_en = (f"{lead_en}: {deriv_en}. That is forced in every arrangement, so {a} {sym(key_rel)} "
                  f"{b} can never hold and it is the only option here that is definitely false. The other three "
                  f"are forced or still open, so none of them is definitely false.")
        why_as = (f"{lead_as}: {deriv_as}। এইটো প্ৰতিটো ক্ষেত্রত বাধ্যতামূলক, সেয়ে {a} "
                  f"{sym(key_rel)} {b} কেতিয়াও সত্য হ'ব নোৱাৰে আৰু এইটোৱেই একমাত্র নিশ্চিতভাৱে অসত্য বিকল্প। "
                  f"বাকী তিনিওটা বাধ্যতামূলক বা এতিয়াও সম্ভৱপৰ, গতিকে নিশ্চিতভাৱে অসত্য নহয়।")

    if why_en in seen_why:
        continue
    seen_why.add(why_en)
    idx = len(rows)
    rows.append(dict(q_en=(PRE[idx % len(PRE)].format(c=chain_en) + ASKS[kind][idx % len(ASKS[kind])]),
                     q_as=(PRE_AS[idx % len(PRE_AS)].format(c=chain_as)
                           + ASKS_AS[kind][idx % len(ASKS_AS[kind])]),
                     opts=opt_txt, key=f"{a} {sym(key_rel)} {b}", why_en=why_en, why_as=why_as,
                     kind=kind))

assert len(rows) == len(d), len(rows)

slot = {}
for i, (q, spec) in enumerate(zip(d, rows)):
    idx = spec['opts'].index(spec['key'])
    others = [o for j, o in enumerate(spec['opts']) if j != idx]
    rng.shuffle(others)
    # key position must not follow the answer kind, or the letter alone answers the row
    t = (slot.get(spec['kind'], 0) + (0 if spec['kind'] == 'true' else 2)) % 4
    slot[spec['kind']] = slot.get(spec['kind'], 0) + 1
    final = others[:t] + [spec['key']] + others[t:]
    q['type'] = 'inequality_direct'
    q['q'] = {'en': spec['q_en'], 'as': spec['q_as']}
    q['options'] = [{'en': o, 'as': o} for o in final]
    q['correct'] = final.index(spec['key'])
    q['explanation'] = {'en': spec['why_en'], 'as': spec['why_as']}

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(spec['kind'] for spec in rows))
print('distinct stems:', len({q['q']['en'] for q in d}))
print('distinct items:', len({(q['q']['en'], tuple(sorted(o['en'] for o in q['options']))) for q in d}))
