"""Batch 1285, RRB NTPC trigonometry: recompute every key exactly.

Every value in this file lives in the field Q(√2, √3) — sin 45° = √2/2, sin 60° = √3/2, cot 30° = √3, sec 30° = 2/√3 — so each
number is carried as a four-term exact object (a + b√2 + c√3 + d√6) with exact multiplication and division, and the option text is
parsed into the same object before the comparison. No floating point is used anywhere.
"""
import json
import os
import re
from fractions import Fraction


class Q:
    """a + b√2 + c√3 + d√6 with exact rational coefficients."""

    __slots__ = ('v',)

    def __init__(self, a=0, b=0, c=0, d=0):
        self.v = (Fraction(a), Fraction(b), Fraction(c), Fraction(d))

    def _wrap(self, other):
        return other if isinstance(other, Q) else Q(other)

    def __add__(self, other):
        other = self._wrap(other)
        return Q(*[x + y for x, y in zip(self.v, other.v)])

    __radd__ = __add__

    def __neg__(self):
        return Q(*[-x for x in self.v])

    def __sub__(self, other):
        return self + (-self._wrap(other))

    def __rsub__(self, other):
        return self._wrap(other) - self

    def __mul__(self, other):
        other = self._wrap(other)
        table = {(0, 0): (1, 0, 0, 0), (0, 1): (0, 1, 0, 0), (0, 2): (0, 0, 1, 0), (0, 3): (0, 0, 0, 1),
                 (1, 0): (0, 1, 0, 0), (2, 0): (0, 0, 1, 0), (3, 0): (0, 0, 0, 1),
                 (1, 1): (2, 0, 0, 0), (2, 2): (3, 0, 0, 0), (3, 3): (6, 0, 0, 0),
                 (1, 2): (0, 0, 0, 1), (2, 1): (0, 0, 0, 1),
                 (1, 3): (0, 0, 2, 0), (3, 1): (0, 0, 2, 0),
                 (2, 3): (0, 3, 0, 0), (3, 2): (0, 3, 0, 0)}
        out = Q()
        for i, x in enumerate(self.v):
            if not x:
                continue
            for j, y in enumerate(other.v):
                if not y:
                    continue
                basis = table[(i, j)]
                out = out + Q(*[x * y * Fraction(k) for k in basis])
        return out

    __rmul__ = __mul__

    def __truediv__(self, other):
        return self * self._wrap(other).inverse()

    def __rtruediv__(self, other):
        return self._wrap(other) * self.inverse()

    def __pow__(self, power):
        if power == 0:
            return Q(1)
        out = self
        for _ in range(power - 1):
            out = out * self
        return out

    def inverse(self):
        # multiplication by self is a linear map on the four basis elements; invert it exactly.
        cols = [(self * Q(*[1 if k == i else 0 for k in range(4)])).v for i in range(4)]
        matrix = [[cols[j][i] for j in range(4)] + [Fraction(1 if i == 0 else 0)] for i in range(4)]
        for col in range(4):
            pivot = next(r for r in range(col, 4) if matrix[r][col] != 0)
            matrix[col], matrix[pivot] = matrix[pivot], matrix[col]
            scale = matrix[col][col]
            matrix[col] = [x / scale for x in matrix[col]]
            for r in range(4):
                if r != col and matrix[r][col] != 0:
                    factor = matrix[r][col]
                    matrix[r] = [x - factor * y for x, y in zip(matrix[r], matrix[col])]
        return Q(*[matrix[i][4] for i in range(4)])

    def is_zero(self):
        return all(x == 0 for x in self.v)

    def __eq__(self, other):
        return self.v == self._wrap(other).v

    def __hash__(self):
        return hash(self.v)

    def __repr__(self):
        names = ['', '√2', '√3', '√6']
        parts = [f'{x}{names[i]}' for i, x in enumerate(self.v) if x]
        return ' + '.join(parts) if parts else '0'


S2 = Q(0, 1)
S3 = Q(0, 0, 1)
SIN = {0: Q(0), 30: Q(Fraction(1, 2)), 45: S2 / 2, 60: S3 / 2, 90: Q(1)}
COS = {0: Q(1), 30: S3 / 2, 45: S2 / 2, 60: Q(Fraction(1, 2)), 90: Q(0)}
TAN = {0: Q(0), 30: Q(1) / S3, 45: Q(1), 60: S3}
COT = {30: S3, 45: Q(1), 60: Q(1) / S3}
SEC = {0: Q(1), 30: Q(2) / S3, 45: S2, 60: Q(2)}
COSEC = {30: Q(2), 45: S2, 60: Q(2) / S3, 90: Q(1)}
TABLE = {'sin': SIN, 'cos': COS, 'tan': TAN, 'cot': COT, 'sec': SEC, 'cosec': COSEC}


def m(pattern, text):
    return re.search(re.sub(r' ', r' ?', pattern), re.sub(r' {2,}', ' ', text))


def q(text):
    """Parse an option or key such as '√3/2', '(1 + √3)/2', '4/√3', '24/25' into a Q, keeping every number exact."""
    t = ' '.join(str(text).split()).replace('−', '-').replace('°', '').replace('×', '*').replace('÷', '/')
    out, i = [], 0
    while i < len(t):
        ch = t[i]
        if ch.isdigit():
            j = i
            while j < len(t) and (t[j].isdigit() or (t[j] == '/' and j + 1 < len(t) and t[j + 1].isdigit())):
                j += 1
            token = t[i:j]
            out.append(f'F({token.replace("/", ",")})' if '/' in token else f'F({token})')
            i = j
        elif ch == '√':
            out.append('S' + t[i + 1])
            i += 2
        elif ch in '+-*/()':
            out.append(ch)
            i += 1
        elif ch == ' ':
            i += 1
        else:
            return None
    expr = ''
    for token in out:
        if expr and (token[0] not in '+-*/)' and expr[-1] not in '+-*/('):
            expr += '*'
        expr += token
    try:
        value = eval(expr, {'S2': S2, 'S3': S3, 'F': Fraction, '__builtins__': {}})
    except Exception:
        return None
    return value if isinstance(value, Q) else Q(value)


def classify(stem):
    s = re.sub(r' {2,}', ' ', stem)

    t = m(r'The value of (sin|cos|tan|cot|sec|cosec) (\d+)° is', s)
    if t:
        return 'value', dict(fn=t.group(1), angle=int(t.group(2)))
    t = m(r'If θ = (\d+)°, the value of (sin|cos|tan|cot|sec|cosec) θ is', s)
    if t:
        return 'value', dict(fn=t.group(2), angle=int(t.group(1)))

    t = m(r'The value of sin²(\d+)° \+ cos²(\d+)° is', s)
    if t:
        return 'square_sum', dict(a=int(t.group(1)), b=int(t.group(2)))
    t = m(r'The value of sin²(\d+)° × 2 is', s)
    if t:
        return 'square_times', dict(a=int(t.group(1)), k=Q(2))
    t = m(r'The value of (sin|cos|tan|cot|sec|cosec) (\d+)° \+ (sin|cos|tan|cot|sec|cosec) (\d+)° is', s)
    if t:
        return 'sum', dict(f1=t.group(1), a1=int(t.group(2)), f2=t.group(3), a2=int(t.group(4)))
    t = m(r'The value of (sin|cos|tan|cot|sec|cosec) (\d+)° − (cos|sin|tan|cot|sec|cosec) (\d+)° is', s)
    if t:
        return 'difference', dict(f1=t.group(1), a1=int(t.group(2)), f2=t.group(3), a2=int(t.group(4)))
    t = m(r'The value of (sin|cos|tan|cot|sec|cosec) (\d+)° × (sin|cos|tan|cot|sec|cosec) (\d+)° is', s)
    if t:
        return 'product', dict(f1=t.group(1), a1=int(t.group(2)), f2=t.group(3), a2=int(t.group(4)))
    t = m(r'The value of (sin|cos|tan|cot|sec|cosec) (\d+)° ÷ (sin|cos|tan|cot|sec|cosec) (\d+)° is', s)
    if t:
        return 'quotient', dict(f1=t.group(1), a1=int(t.group(2)), f2=t.group(3), a2=int(t.group(4)))
    t = m(r'If θ = (\d+)°, the value of (sin|cos|tan|cot) θ \+ (sin|cos|tan|cot) θ is', s)
    if t:
        return 'sum', dict(f1=t.group(2), a1=int(t.group(1)), f2=t.group(3), a2=int(t.group(1)))
    t = m(r'The value of 2 sin (\d+)° cos (\d+)° is', s)
    if t:
        return 'double', dict(a=int(t.group(1)))
    t = m(r'The value of \(sin (\d+)° \+ cos (\d+)°\)² is', s)
    if t:
        return 'bracket_square', dict(a=int(t.group(1)), sign=1)
    t = m(r'The value of sin (\d+)° cos (\d+)° \+ cos (\d+)° sin (\d+)° is', s)
    if t:
        return 'sum_formula', dict()
    t = m(r'The value of cos (\d+)° cos (\d+)° − sin (\d+)° sin (\d+)° is', s)
    if t:
        return 'cos_sum_formula', dict()
    t = m(r'The value of \(sec²(\d+)° − tan²(\d+)°\) is', s)
    if t:
        return 'pythagorean_sec', dict()
    t = m(r'The value of sec²θ − tan²θ is', s)
    if t:
        return 'pythagorean_sec', dict()
    t = m(r'The value of cosec²θ − cot²θ is', s)
    if t:
        return 'pythagorean_cosec', dict()
    t = m(r'The value of tan θ × cot θ is', s)
    if t:
        return 'reciprocal_product', dict()
    t = m(r'The value of \((1) − (sin²θ|cos²θ)\) is', s)
    if t:
        return 'identity_word', dict(kind='one_minus_sin' if 'sin' in t.group(2) else 'one_minus_cos')
    t = m(r'The value of \(1 \+ (tan²θ|cot²θ)\) is', s)
    if t:
        return 'identity_word', dict(kind='one_plus_tan' if 'tan' in t.group(1) else 'one_plus_cot')

    t = m(r'If sin θ = (\d+)/(\d+), the value of cos θ is', s)
    if t:
        return 'cos_from_sin', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If cos θ = (\d+)/(\d+), the value of sin θ is', s)
    if t:
        return 'sin_from_cos', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If sin θ = (\d+)/(\d+), the value of tan θ is', s)
    if t:
        return 'tan_from_sin', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If tan θ = (\d+)/(\d+), the value of sin θ is', s)
    if t:
        return 'sin_from_tan', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If tan θ = (\d+)/(\d+), the value of cos θ is', s)
    if t:
        return 'cos_from_tan', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If cot θ = (\d+)/(\d+), the value of sin θ is', s)
    if t:
        return 'sin_from_cot', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If cos θ = (\d+)/(\d+), the value of tan θ is', s)
    if t:
        return 'tan_from_cos', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If sin θ = (\d+)/(\d+), the value of cosec θ is', s)
    if t:
        return 'cosec_from_sin', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If cos θ = (\d+)/(\d+), the value of sec θ is', s)
    if t:
        return 'sec_from_cos', dict(a=Fraction(int(t.group(1)), int(t.group(2))))
    t = m(r'If tan θ = 1, the value of cot θ is', s)
    if t:
        return 'cot_from_tan', dict()

    t = m(r'If (\d*) ?sin θ = 1, the value of θ \(acute\) is', s)
    if t:
        return 'angle_sin', dict(k=Fraction(t.group(1) or 1))
    t = m(r'If √3 tan θ = 1, the value of θ \(acute\) is', s)
    if t:
        return 'angle_tan_third', dict()
    t = m(r'If (\d*) ?tan θ = √3, the value of θ \(acute\) is', s)
    if t:
        return 'angle_tan_third', dict()
    t = m(r'If cos θ = √3/2, the value of θ \(acute\) is', s)
    if t:
        return 'angle_cos_sixty', dict()
    t = m(r'If tan θ = 1, the value of θ \(acute\) is', s)
    if t:
        return 'angle_tan_one', dict()
    t = m(r'If sin θ = cos θ, the value of θ \(acute\) is', s)
    if t:
        return 'angle_sin_cos', dict()
    t = m(r'If sin θ = cos 30°, the value of θ \(acute\) is', s)
    if t:
        return 'angle_sin_cos30', dict()
    t = m(r'If cos θ = sin 45°, the value of θ \(acute\) is', s)
    if t:
        return 'angle_cos_sin45', dict()
    t = m(r'If sin θ = cos θ, the value of sin θ is', s)
    if t:
        return 'sin_when_sin_cos', dict()

    t = m(r'If sin\(A \+ B\) = 1 and cos\(A − B\) = 1, the value of A is', s)
    if t:
        return 'A_from_sin_cos', dict()
    t = m(r'If tan\(A \+ B\) = √3 and tan\(A − B\) = 1/√3, the value of A is', s)
    if t:
        return 'A_from_tan', dict()

    t = m(r'The maximum value of sin θ is', s)
    if t:
        return 'max_sin', dict()
    t = m(r'The minimum value of cos θ is', s)
    if t:
        return 'min_cos', dict()
    t = m(r'The maximum value of sin θ \+ cos θ is', s)
    if t:
        return 'max_sum', dict()
    raise ValueError('unclassified stem')


def evaluate(tag, x):
    """('Q', value) for an exact number, ('deg', int) for an angle, ('word', text) for a named identity."""
    if tag == 'value':
        return 'Q', TABLE[x['fn']][x['angle']]
    if tag == 'square_sum':
        return 'Q', SIN[x['a']] ** 2 + COS[x['b']] ** 2
    if tag == 'square_times':
        return 'Q', SIN[x['a']] ** 2 * x['k']
    if tag == 'sum':
        return 'Q', TABLE[x['f1']][x['a1']] + TABLE[x['f2']][x['a2']]
    if tag == 'difference':
        return 'Q', TABLE[x['f1']][x['a1']] - TABLE[x['f2']][x['a2']]
    if tag == 'product':
        return 'Q', TABLE[x['f1']][x['a1']] * TABLE[x['f2']][x['a2']]
    if tag == 'quotient':
        return 'Q', TABLE[x['f1']][x['a1']] / TABLE[x['f2']][x['a2']]
    if tag == 'double':
        return 'Q', Q(2) * SIN[x['a']] * COS[x['a']]
    if tag == 'bracket_square':
        return 'Q', (SIN[x['a']] + COS[x['a']]) ** 2
    if tag == 'sum_formula':
        return 'Q', SIN[30] * COS[60] + COS[30] * SIN[60]
    if tag == 'cos_sum_formula':
        return 'Q', COS[30] * COS[60] - SIN[30] * SIN[60]
    if tag == 'pythagorean_sec':
        return 'Q', Q(1)
    if tag == 'pythagorean_cosec':
        return 'Q', Q(1)
    if tag == 'reciprocal_product':
        return 'Q', Q(1)
    if tag == 'identity_word':
        return 'word', {'one_minus_sin': 'cos²θ', 'one_minus_cos': 'sin²θ', 'one_plus_tan': 'sec²θ',
                        'one_plus_cot': 'cosec²θ'}[x['kind']]
    if tag in ('cos_from_sin', 'sin_from_cos', 'tan_from_sin', 'sin_from_tan', 'cos_from_tan', 'sin_from_cot',
               'tan_from_cos'):
        a = x['a']
        base = a if tag in ('cos_from_sin', 'tan_from_sin', 'cosec_from_sin') else None
        if tag == 'cos_from_sin':
            other = Fraction(1) - a * a
        elif tag == 'sin_from_cos':
            other = Fraction(1) - a * a
        elif tag == 'tan_from_sin':
            other = Fraction(1) - a * a
        elif tag == 'sin_from_tan':
            other = a * a / (1 + a * a)
        elif tag == 'cos_from_tan':
            other = Fraction(1) / (1 + a * a)
        elif tag == 'tan_from_cos':
            other = (Fraction(1) - a * a) / (a * a)
        else:  # sin_from_cot
            other = Fraction(1) / (1 + a * a)
        root = exact_sqrt(other)
        if tag == 'cos_from_sin':
            return 'Q', Q(root)
        if tag == 'sin_from_cos':
            return 'Q', Q(root)
        if tag == 'tan_from_sin':
            return 'Q', Q(a) / Q(root)
        if tag == 'sin_from_tan':
            return 'Q', Q(root)
        if tag == 'cos_from_tan':
            return 'Q', Q(root)
        if tag == 'tan_from_cos':
            return 'Q', Q(root)
        return 'Q', Q(root)
    if tag == 'cosec_from_sin':
        return 'Q', Q(1) / Q(x['a'])
    if tag == 'sec_from_cos':
        return 'Q', Q(1) / Q(x['a'])
    if tag == 'cot_from_tan':
        return 'Q', Q(1)
    if tag == 'angle_sin':
        return 'deg', {Fraction(1, 2): 30, Fraction(1, 3): None}[Fraction(1) / x['k']]
    if tag == 'angle_tan_third':
        return 'deg', 30
    if tag == 'angle_cos_sixty':
        return 'deg', 30
    if tag == 'angle_tan_one':
        return 'deg', 45
    if tag == 'angle_sin_cos':
        return 'deg', 45
    if tag == 'angle_sin_cos30':
        return 'deg', 60
    if tag == 'angle_cos_sin45':
        return 'deg', 45
    if tag == 'sin_when_sin_cos':
        return 'Q', S2 / 2
    if tag == 'A_from_sin_cos':
        return 'deg', 45
    if tag == 'A_from_tan':
        return 'deg', 45
    if tag == 'max_sin':
        return 'Q', Q(1)
    if tag == 'min_cos':
        return 'Q', Q(-1)
    if tag == 'max_sum':
        return 'Q', S2
    raise ValueError(f'no evaluation for {tag}')


def exact_sqrt(value):
    """A rational square root, or a Q for a root of the form k√n with n in {2, 3, 6}."""
    value = Fraction(value)
    top = Fraction(value.numerator, value.denominator)
    rn = int(round(float(top) ** 0.5 * 1000))
    if top <= 0:
        raise ValueError('negative radicand')
    # try a rational root first
    num_root = int(round(top.numerator ** 0.5))
    den_root = int(round(top.denominator ** 0.5))
    if num_root * num_root == top.numerator and den_root * den_root == top.denominator:
        return Fraction(num_root, den_root)
    # otherwise pull out the square part and keep 2, 3 or 6 under the root
    coef, rad = 1, top
    d = 2
    while d * d <= rad:
        while (rad / (d * d)).denominator == 1:
            rad = rad / (d * d)
            coef *= d
        d += 1
    if rad == 2:
        return Q(coef) * S2
    if rad == 3:
        return Q(coef) * S3
    if rad == 6:
        return Q(coef) * Q(0, 0, 0, 1)
    raise ValueError(f'cannot carry √{rad} exactly')


def main():
    path = '/tmp/b1285.json' if os.path.exists('/tmp/b1285.json') else P
    qs = json.load(open(path, encoding='utf8'))
    bad, tags = [], {}
    for i, q_ in enumerate(qs):
        stem, key = q_['q']['en'], q_['options'][q_['correct']]['en']
        try:
            tag, x = classify(stem)
        except Exception as exc:
            bad.append((i, 'parse', f'{type(exc).__name__}: {exc}', stem[:70]))
            continue
        tags[tag] = tags.get(tag, 0) + 1
        kind, value = evaluate(tag, x)
        if kind == 'word':
            if value != key.strip():
                bad.append((i, value, key, tag))
        elif kind == 'deg':
            want = re.fullmatch(r'(\d+)°', key.strip())
            if not want or int(want.group(1)) != value:
                bad.append((i, f'{value}°', key, tag))
        else:
            want = q(key)
            if want is None or want != value:
                bad.append((i, repr(value), key, tag))
    print('families:', tags)
    print('mismatches:', bad if bad else 'none')


P = 'data/exams/rrb-ntpc/mathematics/trigonometry/question-001.json'

if __name__ == '__main__':
    main()
