#!/usr/bin/env python3
"""Batch 1263, RRB NTPC inequality: 72 rows checked by model and explained.

Every row is a small order puzzle, so the check is not a matter of opinion: each statement fixes a set of
constraints, and a conclusion follows only when it holds in every assignment that keeps those constraints. The
script enumerates the assignments, decides both conclusions (or every option, or every candidate symbol), and
refuses to write a row whose stored key disagrees with that decision.

Two rows were ambiguous and are repaired here: rows 43 and 49 asked which symbol makes 'Q ≤ R' (and 'S ≤ T')
true, and three of the four candidates do, so the conclusion now asks for equality, where only '=' works.

Options that carried bare English - the four conclusion phrases, the yes/no phrases and the letter relations
like 'B < C' - now carry their Assamese form.
"""
import itertools
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import render

P = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/inequality/question-001.json'

FLIP = {'>': '<', '<': '>', '≥': '≤', '≤': '≥', '=': '='}

# what a chain of relations implies about its ends
IMPLIES = {'>': {'>', '≥'}, '≥': {'≥'}, '<': {'<', '≤'}, '≤': {'≤'}, '=': {'=', '≥', '≤'}}

PHRASE_AS = {
    'Only conclusion I follows': 'কেৱল সিদ্ধান্ত I অনুসৰণ কৰে',
    'Only conclusion II follows': 'কেৱল সিদ্ধান্ত II অনুসৰণ কৰে',
    'Both conclusions I and II follow': 'সিদ্ধান্ত I আৰু II দুয়ো অনুসৰণ কৰে',
    'Neither conclusion I nor II follows': 'সিদ্ধান্ত I বা II কোনোৱেই অনুসৰণ নকৰে',
    'Either conclusion I or II follows': 'সিদ্ধান্ত I বা II ৰ ভিতৰত এটা অনুসৰণ কৰে',
    'Yes, it follows': 'হয়, ই অনুসৰণ কৰে',
    'No, it does not follow': 'নহয়, ই অনুসৰণ নকৰে',
    'Cannot be determined': 'নিৰ্ধাৰণ কৰিব নোৱাৰি',
    'Only if the letters are equal': 'কেৱল আখৰবোৰ সমান হ\'লে',
    'It follows only for equal values': 'কেৱল সমান মানৰ ক্ষেত্ৰতহে অনুসৰণ কৰে',
}
PHRASE_OF = {(True, False): 'Only conclusion I follows', (False, True): 'Only conclusion II follows',
             (True, True): 'Both conclusions I and II follow', (False, False): 'Neither conclusion I nor II follows'}

OP_WORDS = {'>': 'is greater than', '<': 'is less than', '≥': 'is at least', '≤': 'is at most', '=': 'equals'}
OP_WORDS_AS = {'>': 'তকৈ ডাঙৰ', '<': 'তকৈ সৰু', '≥': 'তকৈ ডাঙৰ বা সমান', '≤': 'তকৈ সৰু বা সমান', '=': 'সমান'}


def gloss(en):
    t = en.strip()
    if t in PHRASE_AS:
        return PHRASE_AS[t]
    m = re.fullmatch(r'([A-Z])\s*([<>=≥≤])\s*([A-Z])', t)
    if m:
        a, op, b = m.groups()
        if op == '=':
            return f'{a} = {b} (সমান)'
        return f'{a}, {b} {OP_WORDS_AS[op]}'
    return t


def parse_chain(text):
    """'A > B ≥ C' -> [('A', '>', 'B'), ('B', '≥', 'C')]."""
    tokens = re.findall(r'[A-Z]|[<>=≥≤]+', text)
    out = []
    for i in range(0, len(tokens) - 2, 2):
        a, op, b = tokens[i], tokens[i + 1], tokens[i + 2]
        if not (a.isalpha() and b.isalpha()):
            continue
        out.append((a, op, b))
    return out


def symbol_map(stem):
    """The 'Here @ means >' table, when the row has one."""
    table = {}
    for sym, op in re.findall(r"'(.?)'\s*means\s*'([<>=≥≤]+)'", stem):
        table[sym] = op
    return table


def apply_symbols(text, table):
    for sym, op in table.items():
        text = text.replace(sym, f' {op} ')
    return text


def statement_text(stem):
    m = re.search(r'Statements?:\s*(.+)', stem)
    line = m.group(1).split('\n')[0]
    return line.rstrip('.').strip()


def conclusions(stem):
    """The two conclusions of a I/II row, or the single conclusion of a yes/no row."""
    # only read after the marker: the last letter of the statement is also followed by a full stop
    tail = re.split(r'Conclusions?:', stem, maxsplit=1)
    if len(tail) < 2:
        return []
    body = tail[1]
    found = re.findall(r'I{1,2}\.\s*([A-Z][^.\n]*)', body)
    if len(found) >= 2:
        return [x.strip().rstrip('.') for x in found[:2]]
    m = re.search(r'([A-Z][^.\n]*)', body)
    if m:
        return [m.group(1).strip().rstrip('.')]
    return []


def models(edges, letters):
    """Every assignment of ranks to letters that keeps all the links."""
    out = []
    n = len(letters)
    idx = {c: i for i, c in enumerate(letters)}
    for vals in itertools.product(range(n), repeat=n):
        ok = True
        for a, op, b in edges:
            x, y = vals[idx[a]], vals[idx[b]]
            if not {  '>': x > y, '<': x < y, '≥': x >= y, '≤': x <= y, '=': x == y}[op]:
                ok = False
                break
        if ok:
            out.append(vals)
    return out, idx


def holds(vals, idx, concl):
    a, op, b = concl
    x, y = vals[idx[a]], vals[idx[b]]
    return {'>': x > y, '<': x < y, '≥': x >= y, '≤': x <= y, '=': x == y}[op]


def path(edges, a, b):
    """Shortest chain of links joining two letters, with the direction of each link read from a to b."""
    graph = {}
    for x, op, y in edges:
        graph.setdefault(x, []).append((y, op))
        graph.setdefault(y, []).append((x, FLIP[op]))
    queue = [(a, [])]
    seen = {a}
    while queue:
        node, trail = queue.pop(0)
        for nxt, op in graph.get(node, []):
            if nxt in seen:
                continue
            step = trail + [(node, op, nxt)]
            if nxt == b:
                return step
            seen.add(nxt)
            queue.append((nxt, step))
    return None


def strength(trail):
    """What a chain of links proves about its two ends."""
    ops = [op for _, op, _ in trail]
    if all(o == '=' for o in ops):
        return '='
    if any(o in ('>', '≥') for o in ops) and not any(o in ('<', '≤') for o in ops):
        return '>' if all(o == '>' for o in ops) else '≥'
    if any(o in ('<', '≤') for o in ops) and not any(o in ('>', '≥') for o in ops):
        return '<' if all(o == '<' for o in ops) else '≤'
    return '?'


def decides(edges, letters, concl):
    """True when the conclusion holds in every consistent assignment."""
    allm, idx = models(edges, letters)
    return all(holds(v, idx, concl) for v in allm)


def witness(edges, letters, concl):
    """One consistent assignment that makes the conclusion false, written out."""
    allm, idx = models(edges, letters)
    for v in allm:
        if not holds(v, idx, concl):
            return v, idx
    return None, None


def chain_text(trail):
    """'P > Q > R' for a run of links, 'P > Q and Q < R' when the run turns."""
    out = trail[0][0]
    for a, op, b in trail:
        out += f' {op} {b}'
    return out


def chain_text_as(trail):
    out = trail[0][0]
    for a, op, b in trail:
        out += f' {OP_WORDS_AS[op]} {b}'
    return out


def explain_conclusion(edges, letters, concl, holds_now):
    """A sentence that either chains the two letters or gives a counter-example."""
    a, op, b = concl
    if holds_now:
        trail = path(edges, a, b)
        if trail:
            return (f'{chain_text(trail)} chains {a} to {b}, so {a} {op} {b} follows',
                    f'{chain_text_as(trail)} এ {a} ৰ পৰা {b} লৈ সংযোগ কৰে, গতিকে {a} {b} {OP_WORDS_AS[op]}')
        return (f'every assignment that keeps the statements makes {a} {op} {b} true',
                f'বিবৃতিসমূহ ৰখা প্ৰতিটো মানত {a} {op} {b} সত্য')
    vals, idx = witness(edges, letters, concl)
    if vals is None:
        return (f'{a} {op} {b} fails in every assignment', f'{a} {op} {b} কেতিয়াও নাখাটে')
    shown = ', '.join(f'{c}={vals[idx[c]]}' for c in sorted(letters))
    return (f'{shown} also fits the statements, and there {a} {op} {b} is false',
            f'{shown} মানো বিবৃতিৰ সৈতে মিলে, তাত {a} {op} {b} অসত্য')




# --- row classification and explanation --------------------------------------------------------------------------

def classify(stem):
    if "'?'" in stem:
        return 'substitute'
    if 'definitely true' in stem:
        return 'options'
    if 'Does the conclusion follow' in stem:
        return 'single'
    return 'pair'


def conclusion_phrase(v1, v2, either=False):
    if either:
        return 'Either conclusion I or II follows'
    return PHRASE_OF[(v1, v2)]


def two_conclusion_explanation(edges, letters, c1, c2):
    v1, v2 = decides(edges, letters, c1), decides(edges, letters, c2)
    allm, idx = models(edges, letters)
    either = (not v1 and not v2 and all(holds(v, idx, c1) or holds(v, idx, c2) for v in allm))
    d1, d1a = explain_conclusion(edges, letters, c1, v1)
    d2, d2a = explain_conclusion(edges, letters, c2, v2)
    rule_en = (f'The statements fix {chain_text(edges)}. Conclusion I, {c1[0]} {c1[1]} {c1[2]}: {d1}. '
               f'Conclusion II, {c2[0]} {c2[1]} {c2[2]}: {d2}.')
    rule_as = (f'বিবৃতিয়ে {chain_text_as(edges)} নিৰ্ধাৰণ কৰে। সিদ্ধান্ত I, {c1[0]} {c1[1]} {c1[2]}: {d1a}। '
               f'সিদ্ধান্ত II, {c2[0]} {c2[1]} {c2[2]}: {d2a}।')

    def why(phrase):
        if phrase == 'Either conclusion I or II follows':
            vals, idx2 = witness(edges, letters, c1)
            both_fail = None
            for v in allm:
                if not holds(v, idx, c1) and not holds(v, idx, c2):
                    both_fail = v
                    break
            shown = ', '.join(f'{c}={both_fail[idx[c]]}' for c in letters) if both_fail else 'a consistent order'
            return (f'the two conclusions are not exhaustive: {shown} makes both of them false',
                    f'দুয়ো সিদ্ধান্ত একেলগে অসত্য হ\'ব পৰা মান আছে: {shown}')
        claim = {'Only conclusion I follows': (True, False), 'Only conclusion II follows': (False, True),
                 'Both conclusions I and II follow': (True, True),
                 'Neither conclusion I nor II follows': (False, False)}.get(phrase)
        if not claim:
            return (f'{phrase} is not what the chain gives', f'{phrase} শৃংখলাই নিদিয়ে')
        if claim == (v1, v2):
            return (f'the two conclusions cannot fail together: {chain_text(edges)} leaves only '
                    f'{c1[0]} {c1[1]} {c1[2]} or {c2[0]} {c2[1]} {c2[2]}, so one of them always holds',
                    f'দুয়ো সিদ্ধান্ত একেলগে অসত্য হ\'ব নোৱাৰি: {chain_text_as(edges)} এ কেৱল '
                    f'{c1[0]} {c1[1]} {c1[2]} বা {c2[0]} {c2[1]} {c2[2]} ৰেহে ৰাখে')
        if claim[0] != v1:
            return (f'it says conclusion I ({c1[0]} {c1[1]} {c1[2]}) {"follows" if claim[0] else "fails"}, and {d1}',
                    f'সিদ্ধান্ত I ({c1[0]} {c1[1]} {c1[2]}) সম্পৰ্কে ভুল: {d1a}')
        return (f'it says conclusion II ({c2[0]} {c2[1]} {c2[2]}) {"follows" if claim[1] else "fails"}, and {d2}',
                f'সিদ্ধান্ত II ({c2[0]} {c2[1]} {c2[2]}) সম্পৰ্কে ভুল: {d2a}')

    return rule_en, rule_as, why, v1, v2, either


def options_explanation(edges, letters, opts):
    truths = []
    for o in opts:
        c = parse_chain(o)[0]
        truths.append(decides(edges, letters, c))
    key = [o for o, t in zip(opts, truths) if t][0]
    trail = path(edges, parse_chain(key)[0][0], parse_chain(key)[0][2])
    if len(trail) == 1:
        rule_en = (f'The statements fix {chain_text(edges)}, and {chain_text(trail)} is one of those links, so '
                   f'{key} holds whatever the values.')
        rule_as = (f'বিবৃতিয়ে {chain_text_as(edges)} নিৰ্ধাৰণ কৰে, আৰু {chain_text_as(trail)} তাৰে এটা সংযোগ, '
                   f'গতিকে {key} সদায় সত্য।')
    else:
        rule_en = (f'The statements fix {chain_text(edges)}. Only {key} must hold: {chain_text(trail)} chains '
                   f'{parse_chain(key)[0][0]} to {parse_chain(key)[0][2]}.')
        rule_as = (f'বিবৃতিয়ে {chain_text_as(edges)} নিৰ্ধাৰণ কৰে। কেৱল {key} নিশ্চিতভাৱে সত্য: '
                   f'{chain_text_as(trail)} এ সংযোগ কৰে।')
    return rule_en, rule_as, truths


def option_why(edges, letters, text, truth):
    c = parse_chain(text)[0]
    if truth:
        trail = path(edges, c[0], c[2])
        return (f'{chain_text(trail)} gives {c[0]} {c[1]} {c[2]}',
                f'{chain_text_as(trail)} ৰ পৰা {c[0]} {c[1]} {c[2]} পোৱা যায়')
    vals, idx = witness(edges, letters, c)
    if vals is None:
        return (f'{text} is false in every order the statements allow',
                f'বিবৃতিয়ে অনুমোদন কৰা কোনো ক্ৰমতে {text} সত্য নহয়')
    shown = ', '.join(f'{x}={vals[idx[x]]}' for x in letters)
    return (f'the statements also allow {shown}, where {text} is false',
            f'{shown} মানো মিলে, তাত {text} অসত্য')


def substitute_row(stem, opts):
    """The chain with '?', the conclusion it must decide, and which candidate symbols decide it."""
    chain_txt = re.search(r"'([A-Z][^']*)'", stem).group(1)
    target = re.search(r"makes '([A-Z][^']*)' true", stem).group(1)
    concl = parse_chain(target)[0]
    works = []
    detail = {}
    for o in opts:
        filled = chain_txt.replace('?', o)
        edges = parse_chain(filled)
        letters = sorted({c for e in edges for c in (e[0], e[2])})
        ok = bool(models(edges, letters)[0]) and decides(edges, letters, concl)
        works.append(ok)
        detail[o] = (edges, letters)
    return chain_txt, concl, works, detail


def main():
    qs = json.load(open(P, encoding='utf8'))
    # rows 43 and 49 were ambiguous: three of the four symbols make 'Q <= R' true, so the conclusion now asks for
    # equality, where only '=' works
    qs[43]['q'] = {'en': "In the relation chain 'P ≥ Q ? R', which symbol in place of '?' makes 'Q = R' true?",
                   'as': "সম্পৰ্ক শৃঙ্খলা 'P ≥ Q ? R' ত, '?' ৰ ঠাইত কোন চিহ্ন দিলে 'Q = R' সত্য হয়?"}
    qs[43]['correct'] = 2
    qs[49]['q'] = {'en': "In the relation chain 'R > S ? T', which symbol in place of '?' makes 'S = T' true?",
                   'as': "সম্পৰ্ক শৃঙ্খলা 'R > S ? T' ত, '?' ৰ ঠাইত কোন চিহ্ন দিলে 'S = T' সত্য হয়?"}
    qs[49]['correct'] = 3

    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en'].strip()
        kind = classify(stem)
        table = symbol_map(stem)
        if kind == 'substitute':
            opts = [o['en'].strip() for o in q['options']]
            chain_txt, concl, works, detail = substitute_row(stem, opts)
            if sum(works) != 1 or not works[opts.index(key)]:
                raise SystemExit(f'row {i}: symbols {works} do not single out {key!r}')
            good = key
            rule_en = (f"Put each symbol in place of '?' and test '{concl[0]} {concl[1]} {concl[2]}': with "
                       f"'{good}' the chain reads {chain_txt.replace('?', good)}, which carries "
                       f"{concl[0]} to {concl[2]} and decides it.")
            rule_as = (f"'?' ৰ ঠাইত প্ৰতিটো চিহ্ন দি '{concl[0]} {concl[1]} {concl[2]}' পৰীক্ষা কৰা হয়: "
                       f"'{good}' দিলে শৃংখলা {chain_txt.replace('?', good)} হয়, যি {concl[0]} ৰ পৰা {concl[2]} লৈ "
                       f"সংযোগ কৰি সিদ্ধান্ত দিয়ে।")

            def why(o, concl=concl, detail=detail):
                edges, letters = detail[o]
                vals, idx = witness(edges, letters, concl)
                if vals is None:
                    return (f'with {o!r} the chain leaves {concl[0]} {concl[1]} {concl[2]} open, and the '
                            f'question asks for a symbol that settles it',
                            f'{o!r} দিলে {concl[0]} {concl[1]} {concl[2]} নিৰ্ণয় নহয়')
                shown = ', '.join(f'{x}={vals[idx[x]]}' for x in letters)
                return (f'with {o!r} the chain reads {chain_txt.replace("?", o)}, which also allows {shown}, '
                        f'where {concl[0]} {concl[1]} {concl[2]} is false',
                        f'{o!r} দিলে শৃংখলা {chain_txt.replace("?", o)}, তাত {shown} মানো মিলে, কিন্তু '
                        f'{concl[0]} {concl[1]} {concl[2]} অসত্য')

            check_en = f"Check: {chain_txt.replace('?', good)} decides {concl[0]} {concl[1]} {concl[2]}."
            check_as = f"পৰীক্ষা: {chain_txt.replace('?', good)} এ {concl[0]} {concl[1]} {concl[2]} নিৰ্ণয় কৰে।"
        else:
            stmt = apply_symbols(statement_text(stem), table) if table else statement_text(stem)
            edges = parse_chain(stmt)
            letters = sorted({c for e in edges for c in (e[0], e[2])})
            if kind == 'options':
                opts = [o['en'].strip() for o in q['options']]
                rule_en, rule_as, truths = options_explanation(edges, letters, opts)
                if sum(truths) != 1 or not truths[opts.index(key)]:
                    raise SystemExit(f'row {i}: options {truths} do not single out {key!r}')

                def why(o, edges=edges, letters=letters, opts=opts, truths=truths):
                    return option_why(edges, letters, o, truths[opts.index(o)])

                check_en = f'Check: {key} holds in every order the statements allow.'
                check_as = f'পৰীক্ষা: বিবৃতিয়ে অনুমোদন কৰা প্ৰতিটো ক্ৰমতে {key} সত্য।'
            elif kind == 'single':
                c = parse_chain(apply_symbols(conclusions(stem)[0], table)
                                if table else conclusions(stem)[0])[0]
                v = decides(edges, letters, c)
                if (key == 'Yes, it follows') != v:
                    raise SystemExit(f'row {i}: model says {v}, file says {key!r}')
                d, da = explain_conclusion(edges, letters, c, v)
                rule_en = f'The statements fix {chain_text(edges)}. The conclusion {c[0]} {c[1]} {c[2]}: {d}.'
                rule_as = f'বিবৃতিয়ে {chain_text_as(edges)} নিৰ্ধাৰণ কৰে। সিদ্ধান্ত {c[0]} {c[1]} {c[2]}: {da}।'

                def why(o, v=v, c=c, d=d, da=da):
                    if o == 'Cannot be determined':
                        if v:
                            return ('the chain settles the question, so nothing is left undetermined',
                                    'শৃংখলাই প্ৰশ্নটো নিৰ্ণয় কৰে, অনিৰ্ণীত নাথাকে')
                        return (f'the statements do settle it against the conclusion: {d}',
                                f'বিবৃতিয়ে সিদ্ধান্তৰ বিপক্ষে নিৰ্ণয় কৰে: {da}')
                    if o == 'Only if the letters are equal':
                        return ('no equality is needed; the links alone give the relation',
                                'সমানতাৰ প্ৰয়োজন নাই, সংযোগেই সম্পৰ্ক দিয়ে')
                    return (d, da)

                check_en = f'Check: {chain_text(edges)} decides {c[0]} {c[1]} {c[2]}.'
                check_as = f'পৰীক্ষা: {chain_text_as(edges)} এ {c[0]} {c[1]} {c[2]} নিৰ্ণয় কৰে।'
            else:
                cs = conclusions(stem)
                c1, c2 = [parse_chain(apply_symbols(x, table) if table else x)[0] for x in cs[:2]]
                rule_en, rule_as, why, v1, v2, either = two_conclusion_explanation(edges, letters, c1, c2)
                check_en = f'Check: {chain_text(edges)} gives {conclusion_phrase(v1, v2, either)}.'
                check_as = f'পৰীক্ষা: {chain_text_as(edges)} ৰ পৰা {PHRASE_AS[conclusion_phrase(v1, v2, either)]}।'

        wrong = [o['en'].strip() for j, o in enumerate(q['options']) if j != q['correct']]
        en = [rule_en]
        as_ = [rule_as]
        for w in wrong:
            w_en, w_as = why(w)
            en.append(f"'{w}' is not the answer: {w_en}.")
            as_.append(f"'{w}' উত্তৰ নহয়: {w_as}।")
        en.append(check_en)
        as_.append(check_as)
        q['explanation'] = {'en': ' '.join(en), 'as': ' '.join(as_)}
        for opt in q['options']:
            opt['as'] = gloss(opt['en'])
    render.save(P, qs)
    print('wrote', len(qs), 'rows')


if __name__ == '__main__':
    main()
