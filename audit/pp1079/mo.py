"""Batch 1079: mathematical operations — rewrite the symbols the stem defines, then evaluate with normal precedence."""
import re

WORDS = {'multiplied by': '*', 'divided by': '/', 'plus': '+', 'minus': '-'}
SIGNS = {'+', '-', '×', '÷', '−'}
LETT = 'PQRSA BCD'.replace(' ', '')


def canon(op):
    op = op.strip()
    op = WORDS.get(op, op)
    return {'×': '*', '÷': '/', '−': '-'}.get(op, op)


def mapping(text):
    return {canon(a): canon(b) for a, b in re.findall(r"'(.+?)' means '(.+?)'", text)}


def tokenize(expr):
    out = []
    i = 0
    while i < len(expr):
        c = expr[i]
        if c.isdigit():
            j = i
            while j < len(expr) and expr[j].isdigit():
                j += 1
            out.append(('num', expr[i:j]))
            i = j
            continue
        if c in '+−-×÷*/':
            out.append(('op', canon(c)))
            i += 1
            continue
        if c.isalpha():
            out.append(('sym', c))
            i += 1
            continue
        i += 1
    return out


def evaluate(tokens):
    """Left-to-right inside each precedence level, multiplication and division first."""
    items = []
    for kind, val in tokens:
        items.append(int(val) if kind == 'num' else val)
    i = 0
    while i < len(items):
        if items[i] in ('*', '/'):
            a, b = items[i - 1], items[i + 1]
            items[i - 1:i + 2] = [a * b if items[i] == '*' else (int(a / b) if a % b == 0 else a / b)]
            i = max(i - 1, 0)
            continue
        i += 1
    total = items[0]
    i = 1
    while i < len(items):
        total = total + items[i + 1] if items[i] == '+' else total - items[i + 1]
        i += 2
    if isinstance(total, float) and total.is_integer():
        total = int(total)
    return total


def solve(q):
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    m = re.match(r'If a # b = (.+?), find the value of (\d+) # (\d+)\.', s)
    if m:
        rule, x, y = m.group(1), int(m.group(2)), int(m.group(3))
        want = compute_hash(rule, x, y)
        return 'hash', want, hit(opts, want), {'rule': rule, 'x': x, 'y': y}
    m = re.match(r'If (\d+) (.+?) (\d+) = (-?\d+), (\d+) (.+?) (\d+) = (-?\d+), then (\d+) (.+?) (\d+) = \?', s)
    if m:
        a, op1, b, r1, c, op2, d, r2, e, op3, f = m.groups()
        rule = find_rule((int(a), int(b), int(r1)), (int(c), int(d), int(r2)))
        if rule is None:
            return None, None, None, {}
        want = rule(int(e), int(f))
        return 'pattern', want, hit(opts, want), {'rule': rule, 'op': op1, 'e': int(e), 'f': int(f),
                                                  'ex': (int(a), int(b), int(r1), int(c), int(d), int(r2))}
    if s.startswith('Simplify:'):
        body = s.split(':', 1)[1].strip().rstrip('.')
        want = evaluate(tokenize(body))
        return 'simplify', want, hit(opts, want), {'expr': body, 'tokens': tokenize(body)}
    if 'missing number' in s:
        body = s.split('missing number:', 1)[1].strip().rstrip('.')
        lhs, rhs = body.split('=')
        sols = []
        for x in range(0, 2000):
            try:
                got = evaluate(tokenize(lhs.replace('?', str(x))))
            except ZeroDivisionError:
                continue
            if got == int(rhs.strip()):
                sols.append(x)
        if len(sols) != 1:
            return None, None, None, {}
        return 'missing', sols[0], hit(opts, sols[0]), {'lhs': lhs, 'rhs': rhs.strip(), 'x': sols[0]}
    mp = mapping(s)
    body = re.search(r'value of (.+?)\.?\s*$', s)
    if not body:
        return None, None, None, {}
    tokens = tokenize(body.group(1))
    out = []
    for kind, val in tokens:
        if kind == 'op':
            out.append(('op', mp.get(val, val)))
        elif kind == 'sym':
            if val not in mp:
                return None, None, None, {}
            out.append(('op', mp[val]))
        else:
            out.append((kind, val))
    want = evaluate(out)
    return 'substitute', want, hit(opts, want), {'mp': mp, 'expr': body.group(1), 'tokens': out}


def compute_hash(rule, x, y):
    r = rule.replace('a²', 'a*a').replace('b²', 'b*b').replace('²', '**2')
    r = re.sub(r'\b([ab])\^2\b', r'(\1*\1)', r)
    r = r.replace('*', '*')
    return eval(r, {}, {'a': x, 'b': y})


def find_rule(ex1, ex2):
    a, b, r = ex1
    cands = {
        'subtract': lambda x, y: x - y,
        'add': lambda x, y: x + y,
        'multiply': lambda x, y: x * y,
    }
    k = r - a * b
    if k:
        cands['multiply then add %d' % k] = (lambda x, y, k=k: x * y + k)
    k2 = r - (a + b)
    if k2:
        cands['add then add %d' % k2] = (lambda x, y, k2=k2: x + y + k2)
    for name, fn in cands.items():
        if fn(a, b) == r and fn(ex2[0], ex2[1]) == ex2[2]:
            return fn
    return None


def hit(opts, want):
    return [j for j, o in enumerate(opts) if str(want) == o.strip()]
