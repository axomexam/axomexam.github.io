"""Batch 1142: show the swap and the BODMAS steps in both languages."""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import ops1142 as O  # noqa: E402
import render  # noqa: E402

F = O.F
AS_OP = {'+': 'যোগ', '-': 'বিয়োগ', '×': 'পূৰণ', '÷': 'হৰণ'}


def tokens(expr):
    return re.findall(r'\d+|[+\-×÷]', expr)


def fmt(v):
    v = Fraction(v)
    return str(v.numerator) if v.denominator == 1 else str(float(v))


def steps(expr):
    """BODMAS: × and ÷ left to right, then + and - left to right"""
    t = tokens(expr)
    out = []
    i = 0
    while i < len(t) - 1:
        if t[i + 1] in '×÷':
            a, op, b = int(t[i]), t[i + 1], int(t[i + 2])
            v = Fraction(a * b) if op == '×' else Fraction(a, b)
            out.append('%d %s %d = %s' % (a, op, b, fmt(v)))
            t[i:i + 3] = [fmt(v)]
            i = 0
        else:
            i += 2
    while len(t) > 1:
        a, op, b = Fraction(t[0]), t[1], Fraction(t[2])
        v = a + b if op == '+' else a - b
        out.append('%s %s %s = %s' % (fmt(a), op, fmt(b), fmt(v)))
        t[0:3] = [fmt(v)]
    return out, fmt(Fraction(t[0]))


def ltr(expr):
    t = tokens(expr)
    v = Fraction(int(t[0]))
    for i in range(1, len(t) - 1, 2):
        op, b = t[i], Fraction(int(t[i + 1]))
        v = v * b if op == '×' else v / b if op == '÷' else v + b if op == '+' else v - b
    return fmt(v)


def add_first(expr):
    t = tokens(expr)
    i = 1
    while i < len(t) - 1:
        if t[i] in '+-':
            a, op, b = Fraction(int(t[i - 1])), t[i], Fraction(int(t[i + 1]))
            v = a + b if op == '+' else a - b
            t[i - 1:i + 2] = [fmt(v)]
            i = 1
        else:
            i += 2
    return fmt(Fraction(eval(O.to_py(' '.join(t)), {'__builtins__': {}}, {})))


def work(kind, n, key):
    if kind == 'substitution':
        pairs = ', '.join('%s becomes %s' % (a, b) for a, b in n['m'].items())
        st, v = steps(n['new'])
        return ('The stem swaps the operators: %s, so %s is read as %s. Working in order, %s'
                % (pairs, n['expr'], n['new'], ', then '.join(st)),
                'প্ৰশ্নত চিহ্নবোৰ সলনি কৰা হৈছে: %s, সেয়ে %s ক %s হিচাপে পঢ়িব। ক্ৰমে গণনা কৰিলে, %s'
                % (', '.join('%s ৰ অৰ্থ %s' % (a, AS_OP.get(b, b)) for a, b in n['m'].items()),
                   n['expr'], n['new'], ', তাৰ পিছত '.join(st)))
    if kind == 'simplify':
        st, v = steps(n['expr'])
        return ('BODMAS takes multiplication and division before addition and subtraction, so %s works out as %s'
                % (n['expr'], ', then '.join(st)),
                'BODMAS অনুসৰি পূৰণ আৰু হৰণ আগতে, যোগ-বিয়োগ পিছত, সেয়ে %s ৰ মান %s'
                % (n['expr'], ', তাৰ পিছত '.join(st)))
    lhs, rhs, v = n['lhs'], n['rhs'], n['v']
    filled = lhs.replace('?', str(v))
    st, _ = steps(filled)
    return ('Filling the box with %d gives %s, and in order %s, which is the %d the stem asks for'
            % (v, filled, ', then '.join(st), rhs),
            'খালী ঠাইত %d দিলে %s হয়, আৰু ক্ৰমে %s, যি প্ৰশ্নৰ %d ৰ সমান'
            % (v, filled, ', তাৰ পিছত '.join(st), rhs))


def reject(kind, key, wrong, n):
    en, as_ = [], []
    if kind == 'missing':
        for o in wrong:
            t = o['en']
            if t.lstrip('-').isdigit():
                got = O.evaluate(n['lhs'].replace('?', t))
                en.append('%s makes the left side %s, not %d' % (t, fmt(got), n['rhs']))
                as_.append('%s দিলে বাওঁফালে %s হয়, %d নহয়' % (o['as'], fmt(got), n['rhs']))
            else:
                en.append('%s is not a number here' % t)
                as_.append('%s ইয়াত সংখ্যা নহয়' % o['as'])
        return '; '.join(en), ', '.join(as_)
    orig = n['expr']
    cands = []
    def safe(fn, arg, label_en, label_as):
        try:
            cands.append((label_en, fn(arg), label_as))
        except Exception:
            pass

    if kind == 'substitution':
        safe(O.evaluate, orig, 'if no operator were swapped', 'যদি কোনো চিহ্ন সলনি নহয়')
        safe(ltr, n['new'], 'if the swapped line were read left to right', 'যদি সলনি কৰা শাৰী বাওঁৰ পৰা সোঁ পঢ়া হয়')
    else:
        safe(ltr, orig, 'if the line were read left to right', 'যদি শাৰী বাওঁৰ পৰা সোঁ পঢ়া হয়')
        safe(add_first, orig, 'if addition and subtraction came first', 'যদি যোগ-বিয়োগ আগতে হয়')
    for o in wrong:
        t = o['en']
        hit = next((c for c in cands if fmt(c[1]) == t), None)
        if hit:
            en.append('%s is what you get %s' % (t, hit[0]))
            as_.append('%s ত পোৱা যায় %s' % (o['as'], hit[2]))
        else:
            en.append('%s is not the value of the expression' % t)
            as_.append('%s ৰাশিৰ মান নহয়' % o['as'])
    return '; '.join(en), ', '.join(as_)


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = O.solve(i, q['q']['en'], q['options'], q['options'][key]['en'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        en_w, as_w = work(kind, n, k_en)
        en_r, as_r = reject(kind, k_en, wrong, n)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en_w, k_en, en_r),
                            'as': '%s। সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_w, k_as, as_r)}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for j, x in enumerate(texts):
            idx[x].append(j)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()
