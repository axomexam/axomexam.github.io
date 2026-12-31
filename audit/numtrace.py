"""Check the arithmetic a file's explanations actually state.

Every "expression = value" pair in the English text is evaluated, and the stated value must
match. This catches prose that names the right answer but shows working that does not add up,
which the word-count and duplicate-cell gates cannot see. Expressions that cannot be parsed
(unbalanced brackets, root-three rows, algebra) are counted separately as unparsed rather than
reported as failures, so the coverage of the check stays visible.
"""
import json
import re
import sys

NUM = r'[0-9]+(?:\.[0-9]+)?'
LEFT = r'[0-9][0-9\s.,()+\-*/×÷−–^²]*'
PAIR = re.compile(LEFT + r'\s*=\s*(' + NUM + ')')


def to_python(expr):
    e = (expr.replace('×', '*').replace('÷', '/').replace('−', '-').replace('–', '-')
         .replace('^', '**'))
    e = re.sub(r'([0-9.])\s*²', r'\1**2', e)
    e = re.sub(r'([0-9]),([0-9]{3})', r'\1\2', e)
    e = e.replace(' ', '')
    if e.count('(') != e.count(')'):
        raise ValueError('unbalanced')
    if not e or e[-1] in '+-*/(':
        raise ValueError('trailing operator')
    return e


def check_file(path, verbose=False):
    qs = json.load(open(path, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    pairs = ok = unparsed = 0
    bad = []
    for i, q in enumerate(qs):
        text = q['explanation']['en']
        for frac, dec in (('½', '0.5'), ('¼', '0.25'), ('¾', '0.75'), ('⅓', '0.3333'), ('⅔', '0.6667')):
            text = text.replace(frac, dec)
        for m in PAIR.finditer(text):
            if '√' in text[max(0, m.start() - 3):m.end() + 4]:
                unparsed += 1
                continue
            left = m.group(0)[:m.group(0).rindex('=')].strip()
            stated = float(m.group(1))
            try:
                value = eval(to_python(left), {'__builtins__': {}}, {})
            except Exception:
                unparsed += 1
                continue
            pairs += 1
            if abs(float(value) - stated) > 0.02:
                bad.append((i, left, stated, float(value)))
            else:
                ok += 1
    print('%-64s rows %3d  sums checked %3d  unparsed %3d  wrong %d'
          % (path.split('/')[-3], len(qs), pairs, unparsed, len(bad)))
    for b in bad[:10]:
        print('   row %d: "%s = %s" but it is %s' % b)
    return bad


if __name__ == '__main__':
    files = sys.argv[1:]
    worst = 0
    for f in files:
        worst += len(check_file(f))
    print('RESULT: %s - %d wrong sums' % ('PASS' if worst == 0 else 'FAIL', worst))
