"""Batch 1080: number and letter series — fit the simplest rule that reproduces every term, then read the next one."""
import re

TOKEN = re.compile(r'([A-Z])(\d+)$')


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(n ** 0.5) + 1):
        if n % d == 0:
            return False
    return True


def next_prime(n):
    k = n + 1
    while not is_prime(k):
        k += 1
    return k


def diffs(seq):
    out = []
    for a, b in zip(seq, seq[1:]):
        out.append(b - a)
    return out


def models(seq):
    """Every simple rule that reproduces the whole series, as (name, next value, detail)."""
    out = []
    d = diffs(seq)
    if len(set(d)) == 1:
        out.append(('constant_difference', seq[-1] + d[0], {'d': d[0], 'diffs': d}))
    if all(x != 0 for x in seq[:-1]) and len({b / a for a, b in zip(seq, seq[1:])}) == 1:
        r = seq[1] / seq[0]
        if float(r).is_integer():
            out.append(('constant_ratio', int(seq[-1] * r), {'r': int(r)}))
    if len(d) >= 2:
        dd = diffs(d)
        if len(set(dd)) == 1:
            out.append(('second_difference', seq[-1] + d[-1] + dd[0], {'diffs': d, 'dd': dd[0]}))
    if len(d) >= 3:
        ddd = diffs(diffs(d))
        if len(set(ddd)) == 1 and len(ddd) >= 2:
            out.append(('third_difference', seq[-1] + d[-1] + dd[-1] + ddd[0],
                        {'diffs': d, 'dd': diffs(d), 'ddd': ddd}))
    # two interleaved arithmetic series: the step alternates between two values
    if len(seq) >= 6 and len(d) >= 3 and d[0] != d[1]:
        pattern = [d[0] if k % 2 == 0 else d[1] for k in range(len(d))]
        odd, even = seq[0::2], seq[1::2]
        od, ed = diffs(odd), diffs(even)
        if d == pattern and len(set(od)) == 1 and len(set(ed)) == 1:
            nxt = odd[-1] + od[0] if len(seq) % 2 == 0 else even[-1] + ed[0]
            out.append(('interleaved', nxt, {'odd': odd, 'even': even, 'd1': od[0], 'd2': ed[0]}))
    # a(n+1) = k a(n) + c
    if len(seq) >= 3 and seq[0] != 0:
        k = (seq[2] - seq[1]) // (seq[1] - seq[0]) if seq[1] != seq[0] else None
        if k:
            c = seq[1] - k * seq[0]
            if all(seq[i + 1] == k * seq[i] + c for i in range(len(seq) - 1)):
                out.append(('affine', k * seq[-1] + c, {'k': k, 'c': c}))
    if all(is_prime(x) for x in seq) and seq == [p for p in range(seq[0], seq[-1] + 2) if is_prime(p)][:len(seq)]:
        out.append(('primes', next_prime(seq[-1]), {}))
    return out


def letters_to_nums(tokens):
    return [ord(t[0]) - 64 for t in tokens]


def solve(q):
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    body = s.split(':', 1)[1].strip().rstrip('.?').strip()
    toks = [t.strip() for t in body.split(',') if t.strip() and t.strip() != '?']
    if all(TOKEN.fullmatch(t) for t in toks):
        letters = [t[0] for t in toks]
        nums = [int(TOKEN.fullmatch(t).group(2)) for t in toks]
        lm = models(letters_to_nums(letters))
        nm = models(nums)
        if not lm or not nm:
            return None, None, None, {}
        ln = [m for m in lm if m[0] == 'constant_difference']
        nn = [m for m in nm if m[0] == 'constant_difference']
        if not ln or not nn:
            return None, None, None, {}
        want = '%s%d' % (chr(ln[0][1] + 64), nn[0][1])
        return 'letter_number', want, hit(opts, want), {'letters': letters, 'nums': nums,
                                                        'ld': ln[0][2]['d'], 'nd': nn[0][2]['d']}
    if all(re.fullmatch(r'[A-Z]', t) for t in toks):
        ms = models(letters_to_nums(toks))
        if not ms:
            return None, None, None, {}
        ms.sort(key=lambda m: ['constant_difference', 'constant_ratio', 'second_difference'].index(m[0])
                if m[0] in ('constant_difference', 'constant_ratio', 'second_difference') else 9)
        name, val, det = ms[0]
        want = chr(val + 64) if 1 <= val <= 26 else None
        if want is None:
            return None, None, None, {}
        return 'letter', want, hit(opts, want), {'letters': toks, 'name': name, 'det': det, 'nums':
                                                 letters_to_nums(toks)}
    seq = [int(t) for t in toks]
    ms = models(seq)
    if not ms:
        return None, None, None, {}
    order = ['constant_difference', 'constant_ratio', 'second_difference', 'third_difference', 'interleaved',
             'affine', 'primes']
    ms.sort(key=lambda m: order.index(m[0]))
    name, val, det = ms[0]
    return 'number', val, hit(opts, val), {'seq': seq, 'name': name, 'det': det, 'all': ms}


def hit(opts, want):
    return [j for j, o in enumerate(opts) if o.strip() == str(want)]
