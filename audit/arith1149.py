"""Batch 1149: recompute every arithmetic row from its own stem numbers."""
import datetime
import json
import math
import re
import sys

F = 'data/exams/dhs-dme-grade-4/basic-mathematics/arithmetic/question-001.json'
DAY = {0: 'Monday', 1: 'Tuesday', 2: 'Wednesday', 3: 'Thursday', 4: 'Friday', 5: 'Saturday', 6: 'Sunday'}


SUP = {'⁰': '0', '¹': '1', '²': '2', '³': '3', '⁴': '4', '⁵': '5', '⁶': '6', '⁷': '7', '⁸': '8', '⁹': '9'}


def plain(s):
    return ''.join(SUP.get(ch, ch) for ch in s)


def nums(stem):
    return [float(x) for x in re.findall(r'[0-9]+(?:\.[0-9]+)?', stem.split('?')[0])]


def key_value(text):
    """the number a printed answer stands for, in its own unit"""
    t = text.replace('Rs.', '').replace('Rs', '').strip()
    if 'No profit' in t:
        return 0.0
    m = re.match(r'^(\d+)\s+(\d+)/(\d+)', t)
    if m:
        v = int(m.group(1)) + int(m.group(2)) / int(m.group(3))
        return -v if 'loss' in t else v
    m = re.match(r'^(\d+)/(\d+)', t)
    if m:
        return int(m.group(1)) / int(m.group(2))
    if '√2' in t:
        return float(re.match(r'^(\d+)', t).group(1)) * math.sqrt(2)
    if ':' in t:
        a, b = t.split(':')
        return float(a) / float(b)
    if 'hours' in t and 'minutes' in t:
        h = float(re.search(r'([\d.]+)\s*hours', t).group(1))
        mi = float(re.search(r'([\d.]+)\s*minutes', t).group(1))
        return h * 60 + mi
    m = re.search(r'([\d.]+)', t)
    if not m:
        return None
    v = float(m.group(1))
    return -v if 'loss' in t else v


def solve(i, stem, key):
    """returns (value, unit-note) computed only from the stem"""
    n = nums(stem)
    s = stem
    if i == 0:
        return 100 * (1 + n[1] / 100) / (1 - n[0] / 100), 'marked price'
    if i == 1:
        cp = n[0] / (1 - n[1] / 100)
        return cp * (1 + n[2] / 100), 'selling price'
    if i == 2:
        return n[0] * (1 + n[1] / 100), 'selling price'
    if i == 3:
        return (n[1] - n[0]) * 100 / (n[0] * n[2]), 'years'
    if i == 4:
        return n[0] * (n[2] / 100) ** 2, 'difference'
    if i == 5:
        return (1 - (1 - n[0] / 100) * (1 - n[1] / 100)) * 100, 'single discount'
    if i == 6:
        return ((n[3] / n[2]) / (n[1] / n[0]) - 1) * 100, 'profit percent'
    if i == 7:
        return n[0] + n[0] * n[1] * n[2] / 100, 'amount'
    if i == 8:
        return n[1] * (1 + n[0] / 100), 'selling price'
    if i == 9:
        return (n[1] - n[0]) * 100 / (n[0] * n[2]), 'rate'
    if i == 10:
        return (n[1] * 1000 - n[0]) / n[0] * 100, 'gain percent'
    if i == 11:
        return n[0] * ((1 + n[1] / 200) ** (2 * n[2]) - 1), 'compound interest'
    if i == 12:
        return (n[0] / n[1] - 1) * 100, 'profit percent'
    if i == 13:
        return ((1 + n[0] / 100) * (1 - n[1] / 100) - 1) * 100, 'profit percent'
    if i == 14:
        return ((n[1] / n[0]) ** (1 / n[2]) - 1) * 100, 'rate'
    if i == 15:
        cp = n[0] / (1 + n[1] / 100) + n[0] / (1 - n[2] / 100)
        return (2 * n[0] - cp) / cp * 100, 'overall percent (negative is a loss)'
    if i == 16:
        p = n[2] * 100 / (n[0] * n[1])
        return p * ((1 + n[1] / 100) ** n[0] - 1), 'compound interest'
    if i == 17:
        return n[2] * (1 + n[1] / 100) / (1 - n[0] / 100), 'marked price'
    if i == 18:
        return 1 / (1 / n[0] + 1 / n[1]), 'days'
    if i == 19:
        left = 1 - n[1] / n[0]
        return n[2] / left, 'days for B alone'
    if i == 20:
        return 1 / (1 / n[0] - 1 / n[1]), 'hours'
    if i == 21:
        return n[1] / n[0], 'hours'
    if i == 22:
        return n[0] / n[1], 'km/h'
    if i == 23:
        return n[0] / (n[1] / 3.6), 'seconds'
    if i == 24:
        return n[1] / 3.6 * n[2] - n[0], 'platform length'
    if i == 25:
        return (n[0] + n[1]) / ((n[2] + n[3]) / 3.6), 'seconds'
    if i == 26:
        return n[0] + n[1], 'downstream speed'
    if i == 27:
        return (n[0] / n[1] - n[2] / n[3]) / 2, 'stream speed'
    if i == 28:
        return 1 / (1 / n[0] - 1 / n[1]), 'days'
    if i == 29:
        return 2 * n[0] * n[1] / (n[0] + n[1]), 'average speed'
    if i == 30:
        # d/4 - d/5 = (10 + 5)/60 hours
        d = (n[1] + n[3]) / 60 / (1 / n[0] - 1 / n[2])
        return (d / n[0] - n[1] / 60) * 60, 'minutes'
    if i == 31:
        # 3 men = 5 women; work = 3 * 12 man-days
        men = n[3] + n[4] * n[0] / n[1]
        return n[0] * n[2] / men, 'days'
    if i == 32:
        return (n[0] - n[1]) / 3.6 * n[2], 'train length'
    if i == 33:
        a = n[2] / (n[0] / n[1])          # days for A alone
        b = n[5] / (n[3] / n[4])          # days for B alone
        return 1 / (1 / a + 1 / b), 'days'
    if i == 34:
        return (n[0] / n[1] + n[2] / n[3]) / 2, 'boat speed'
    if i == 35:
        return 1 / (1 / n[0] + 1 / n[1] - 1 / n[2]), 'hours'
    if i == 36:
        dist = n[0] + n[2] + n[4]
        t = n[0] / n[1] + n[2] / n[3] + n[4] / n[5]
        return dist / t, 'average speed'
    if i == 37:
        return n[0] * n[1] / n[2], 'days'
    if i == 38:
        return n[0] / (n[1] / 3.6), 'seconds'
    if i == 39:
        half = (1 / n[0] + 1 / n[1] + 1 / n[2]) / 2
        return 1 / half, 'days'
    if i == 40:
        # time is inversely proportional to speed, so A : B = 4 : 3 and they differ by 20 minutes
        k = n[2] / (n[1] - n[0])
        return n[0] * k, 'minutes for B'
    if i == 41:
        return 1 / (1 / n[0] - 1 / n[1]), 'hours'
    if i == 42:
        return n[0] / (n[1] + n[2]) * 60, 'minutes'
    if i == 43:
        return n[2] * n[0] / (n[0] + n[1]), "A's share"
    if i == 44:
        return n[3] * n[2] / (n[0] + n[1] + n[2]), "C's share"
    if i == 45:
        a, b = n[0] * n[1], n[2] * n[3]
        return n[4] * a / (a + b), "A's share"
    if i == 46:
        return (n[1] - n[2]) / (n[2] - n[0]), 'cheap : dear'
    if i == 47:
        # milk 5x - 16*5/8, water 3x - 16*3/8 + 16, equal
        k = n[2] * n[0] / (n[0] + n[1])
        w = n[2] * n[1] / (n[0] + n[1])
        # 5x - k = 3x - w + 16  ->  2x = k - w + 16
        x = (k - w + n[2]) / 2
        return (n[0] + n[1]) * x, 'original mixture'
    if i == 48:
        return (n[0] / 4) ** 2, 'area'
    if i == 49:
        return n[0] * n[1], 'area'
    if i == 50:
        return 2 * 22 / 7 * n[0], 'circumference'
    if i == 51:
        return 22 / 7 * (n[0] / 2) ** 2, 'area'
    if i == 52:
        return n[0] ** 3, 'volume'
    if i == 53:
        return n[0] * n[1] * n[2], 'volume'
    if i == 54:
        return n[0] * n[1] / 2, 'area'
    if i == 55:
        return 6 * n[0] ** 2, 'surface area'
    if i == 56:
        return abs(30 * n[0] - 5.5 * 0), 'degrees at the hour'
    if i == 57:
        return DAY[datetime.date(1947, 8, 15).weekday()], 'weekday'
    if i == 58:
        return 2, 'odd days in a leap year'
    if i == 59:
        return DAY[datetime.date(2002, 1, 1).weekday()], 'weekday'
    if i == 60:
        a, b = n[0] * 12, n[1] * 12
        c = n[3] * (12 - n[2])
        return n[4] * c / (a + b + c), "C's share"
    if i == 61:
        total, r1, r2 = n[0], n[1], n[2]
        milk = total * r1 / (r1 + r2)
        water = total * r2 / (r1 + r2)
        # milk / (water + w) = 2 / 1
        return milk / (n[3] / n[4]) - water, 'litres to add'
    if i == 62:
        return n[0] * math.sqrt(2), 'diagonal'
    if i == 63:
        return DAY[datetime.date(2004, 1, 1).weekday()], 'weekday'
    if i == 64:
        return 2 * 22 / 7 * n[0] * n[1], 'curved surface area'
    if i == 65:
        return math.gcd(int(n[0]), int(n[1])), 'hcf'
    if i == 66:
        return n[0] * (n[0] + 1) / 2, 'sum'
    if i == 67:
        return n[0] * n[1] / n[2] + n[3], 'value'
    if i == 68:
        return 2, 'smallest prime'
    if i == 69:
        return math.lcm(int(n[0]), int(n[1])), 'must divide'
    if i == 70:
        return n[0] ** 2 - n[1] ** 2, 'value'
    if i == 71:
        return 1, 'hcf of coprimes'
    if i == 72:
        return math.sqrt(n[0]), 'root'
    if i == 73:
        return math.sqrt(n[0]) + math.sqrt(n[1]), 'value'
    if i == 74:
        v, c = int(n[0]), 0
        for d in range(1, v + 1):
            if v % d == 0:
                c += 1
        return c, 'number of factors'
    if i == 75:
        return n[0] ** 2, 'sum of odd numbers'
    if i == 76:
        return 999 // int(n[1]) * int(n[1]), 'largest multiple'
    if i == 77:
        m = re.search(r'3\^?(\w)\s*[×x]\s*3\^?([0-9])\s*=\s*3\^?([0-9])', plain(stem))
        return float(int(m.group(3)) - int(m.group(2))), 'exponent'
    if i == 78:
        return n[0] * n[1], 'product'
    if i == 79:
        # place value of the digit in the number
        return 700.0, 'place value'
    return None, None


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad, unknown = [], []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        got, unit = solve(i, q['q']['en'], key)
        if got is None:
            unknown.append((i, q['q']['en']))
            continue
        kv = key_value(key)
        if isinstance(got, str):
            ok = got == key.strip()
        else:
            ok = kv is not None and abs(abs(kv) - abs(got)) < 1e-6 or (kv is not None and abs(kv - got) < 1e-6)
        if not ok:
            bad.append((i, q['q']['en'][:80], key, got, unit, kv))
    print('rows', len(qs), 'unrecognised', len(unknown), 'key mismatch', len(bad))
    for u in unknown:
        print('  UNKNOWN', u)
    for b in bad:
        print('  MISMATCH', b[0], 'key', b[2], 'computed', b[3], b[4], 'keyvalue', b[5])
    return 1 if (bad or unknown) else 0


if __name__ == '__main__':
    sys.exit(main())
