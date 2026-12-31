"""Check the arithmetic a file's explanations actually state.

Two shapes are checked:
  * "expression = number" - the expression is evaluated and must give the number;
  * "number = prime factors" - 24 = 2^3 x 3 must multiply back to 24.

Expressions that cannot be parsed (algebra, root three, unbalanced brackets) are counted as
unparsed rather than failed, so the coverage of the check stays visible.
"""
import json
import re
import sys
from fractions import Fraction as Fr

NUM = r'[0-9]+(?:\.[0-9]+)?'
SUPS = '⁰¹²³⁴⁵⁶⁷⁸⁹'
LEFT = r'[0-9][0-9\s.,()+\-*/×÷−–^' + SUPS + r']*'
RHS = r'(?:\d+/\d+|' + NUM + r')'
PAIR = re.compile(r'(?<![0-9/,' + SUPS + r'])' + LEFT + r'\s*=\s*(' + RHS + ')')
FACT = re.compile(r'(\d+)\s*=\s*([0-9' + SUPS + r'× ]+)')
SUP = str.maketrans(SUPS, '0123456789')


def to_python(expr):
    e = (expr.replace('×', '*').replace('÷', '/').replace('−', '-').replace('–', '-')
         .replace('^', '**'))
    for sup, dig in zip(SUPS[2:], range(2, 10)):
        e = re.sub(r'([0-9.])\s*' + sup, r'\1**%d' % dig, e)
    e = re.sub(r'([0-9]),([0-9]{3})', r'\1\2', e)
    e = e.replace(' ', '')
    if e.count('(') != e.count(')'):
        raise ValueError('unbalanced')
    if not e or e[-1] in '+-*/(':
        raise ValueError('trailing operator')
    return e


def normalise(text):
    # older rows write multiplication as a bare x, which the parser would treat as a word break
    text = re.sub(r'(?<=[\d)])\s+x\s+(?=[\d(])', ' × ', text)
    return re.sub(r'(?<=\d),(?=\d{3}(?!\d))', '', text)


def check_file(path):
    qs = json.load(open(path, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    pairs = unparsed = facts = 0
    bad = []
    for i, q in enumerate(qs):
        text = normalise(q['explanation']['en'])
        for frac, dec in (('½', '0.5'), ('¼', '0.25'), ('¾', '0.75')):
            text = text.replace(frac, dec)
        for m in FACT.finditer(text):
            rhs = m.group(2).strip()
            if not re.search('[' + SUPS + ']', rhs) or '×' not in rhs:
                continue
            expr = rhs.replace('×', '*').replace(' ', '')
            expr = re.sub(r'([0-9])([' + SUPS + '])',
                          lambda mm: mm.group(1) + '**' + mm.group(2).translate(SUP), expr)
            try:
                value = eval(expr, {'__builtins__': {}}, {})
            except Exception:
                unparsed += 1
                continue
            facts += 1
            if int(m.group(1)) != int(value):
                bad.append((i, m.group(0).strip(), value))
        for m in PAIR.finditer(text):
            window = text[max(0, m.start() - 3):m.end() + 4]
            if '√' in window:
                unparsed += 1
                continue
            rest = text[m.end():m.end() + 3]
            if re.match(r'\s*[' + SUPS + r']', rest) or re.match(r'\s*×', rest):
                unparsed += 1
                continue
            left = m.group(0)[:m.group(0).rindex('=')].strip()
            if re.search(r'\.\s', left):
                unparsed += 1
                continue
            stated = Fr(m.group(1))
            try:
                exact = re.sub(r'(\d+)/(\d+)', r'FR(\1,\2)', to_python(left))
                value = eval(exact, {'__builtins__': {}},
                             {'FR': lambda a, b: Fr(int(a), int(b))})
            except Exception:
                unparsed += 1
                continue
            if not isinstance(value, (int, float, Fr)):
                unparsed += 1
                continue
            pairs += 1
            if abs(float(value) - float(stated)) > 0.02:
                bad.append((i, '%s = %s' % (left, m.group(1)), float(value)))
    print('%-58s rows %3d  sums %3d  factors %3d  unparsed %3d  wrong %d'
          % (path.split('/')[-3], len(qs), pairs, facts, unparsed, len(bad)))
    for b in bad[:8]:
        print('   row %d: "%s" but it is %s' % b)
    return bad


if __name__ == '__main__':
    worst = 0
    for f in sys.argv[1:]:
        worst += len(check_file(f))
    print('RESULT: %s - %d wrong sums' % ('PASS' if worst == 0 else 'FAIL', worst))
