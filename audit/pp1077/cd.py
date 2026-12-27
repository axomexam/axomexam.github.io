"""Batch 1077: coding and decoding — read the rule off the worked example and apply it to the word asked about."""
import re

SYMBOL = {'A': '1', 'E': '2', 'I': '3', 'O': '4', 'U': '5'}


def shift(word, k):
    return ''.join(chr((ord(c) - 65 + k) % 26 + 65) for c in word)


def atbash(word):
    return ''.join(chr(25 - (ord(c) - 65) + 65) for c in word)


def numbers(word):
    return '-'.join(str(ord(c) - 64) for c in word)


def letters(nums):
    return ''.join(chr(int(n) + 64) for n in nums)


def rule_of(src, code):
    """Which transformation turns src into code."""
    if len(code) == 1 and code.isdigit():
        return ('sum', None)
    if code == src[::-1]:
        return ('reverse', None)
    if all((ord(a) - 65) + (ord(b) - 65) == 25 for a, b in zip(src, code)) and len(src) == len(code):
        return ('atbash', None)
    if len(code) == 2 and len(src) > 2 and code[0] == src[0] and code[-1] == src[-1]:
        return ('ends', None)
    if len(code) == len(src):
        diffs = [ord(b) - ord(a) for a, b in zip(src, code)]
        if len(set(diffs)) == 1:
            return ('shift', diffs[0])
        if diffs == list(range(1, len(src) + 1)):
            return ('rising', 1)
        if diffs == [-d for d in range(1, len(src) + 1)]:
            return ('rising', -1)
        if '-' in code:
            return ('letters_num', None)
    return (None, None)


def solve(q):
    s = q['q']['en']
    opts = [o['en'] for o in q['options']]
    m = re.match(r"If ([A-Z]+) is coded as (\d+(?:-\d+)*), how is ([A-Z]+) coded\?", s)
    if m:
        src, code, target = m.group(1), m.group(2), m.group(3)
        if '-' not in code:
            want = str(sum(ord(c) - 64 for c in target))
            return 'sum', want, hit(opts, want), {'target': target, 'src': src, 'code': code}
        want = numbers(target)
        return 'letters_num', want, hit(opts, want), {'src': src, 'target': target}
    m = re.match(r"If (\d+(?:-\d+)*) is coded as ([A-Z]+), what does (\d+(?:-\d+)*) mean\?", s)
    if m:
        nums, src, target = m.group(1).split('-'), m.group(2), m.group(3).split('-')
        want = letters(target)
        return 'num_letters', want, hit(opts, want), {'target': want}
    m = re.match(r"If ([A-Z]+) is coded as ([A-Z]+), how is ([A-Z]+) coded\?", s)
    if m:
        src, code, target = m.groups()
        kind, param = rule_of(src, code)
        if kind is None:
            return None, None, None, {}
        if kind == 'sum':
            want = str(sum(ord(c) - 64 for c in target))
        elif kind == 'reverse':
            want = target[::-1]
        elif kind == 'atbash':
            want = atbash(target)
        elif kind == 'ends':
            want = target[0] + target[-1]
        elif kind == 'shift':
            want = shift(target, param)
        elif kind == 'rising':
            want = ''.join(chr((ord(c) - 65 + param * (i + 1)) % 26 + 65) for i, c in enumerate(target))
        else:
            return None, None, None, {}
        return kind, want, hit(opts, want), {'src': src, 'code': code, 'target': target, 'param': param,
                                             'kind': kind}
    if s.startswith('In a code, A='):
        target = re.search(r'How is (\w+) written', s).group(1)
        want = ''.join(SYMBOL.get(c, c) for c in target)
        return 'symbol', want, hit(opts, want), {'target': target}
    m = re.match(r"In a certain code, '(\w+) (\w+)' is written as '(\w+) (\w+)' and '(\w+) (\w+)' as "
                 r"'(\w+) (\w+)'\. How is '(\w+)' written\?", s)
    if m:
        w1, w2, c1, c2, w3, w4, c3, c4, ask = m.groups()
        pairs = [(w1, c1.upper()), (w2, c2.upper()), (w3, c3.upper()), (w4, c4.upper())]
        want = dict(pairs).get(ask)
        return 'pair', want, hit(opts, want), {'ask': ask, 'pairs': pairs}
    return None, None, None, {}


def hit(opts, want):
    return [j for j, o in enumerate(opts) if o.strip().upper() == want.strip().upper()]
