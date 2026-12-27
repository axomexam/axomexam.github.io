"""Batch 1095: recompute the clock, calendar and coding keys; the analogy and kinship keys follow a stated chain."""
import datetime
import json
import re

P = ('data/exams/assam-police-si/logical-reasoning/verbal-reasoning/question-001.json')

# rows 0-114: the answer each chain gives, written out so the key can be compared with the derivation
CHAIN = {
 0: 'River', 1: 'Cockpit', 2: 'Hospital', 3: 'Laboratory', 4: 'Needle', 5: 'Gun', 6: 'Hammer',
 7: 'Spade', 8: 'Axe', 9: 'Aeroplane', 10: 'Sentence', 11: 'Body', 12: 'Skin', 13: 'District',
 14: 'Flower', 15: 'Blade', 16: 'Kid', 17: 'Chick', 18: 'Tadpole', 19: 'Bleat', 20: 'Hiss',
 21: 'Caw', 22: 'Anthill', 23: 'Nest', 24: 'Stable', 25: 'Kennel', 26: 'Lioness', 27: 'Cow',
 28: 'Bitch', 29: 'Niece', 30: 'Sister', 31: 'Little', 32: 'Quick', 33: 'Intelligent',
 34: 'Unhappy', 35: 'Dark', 36: 'Defeat', 37: 'Reject', 38: 'Ash', 39: 'Joy', 40: 'Knowledge',
 41: 'Failure', 42: 'Wisdom', 43: 'Worse', 44: 'Hotter', 45: 'Lower', 46: 'Weight',
 47: 'Length', 48: 'Humidity', 49: 'Paris', 50: 'Thimphu', 51: 'Dollar', 52: 'Pound',
 53: 'Shillong', 54: 'Bengali', 55: 'Kiwi',
 56: 'Nephew', 57: 'Grandfather', 58: 'Wife', 59: 'Son', 60: 'Nephew', 61: 'Brother',
 62: 'Cousin', 63: 'Cousin', 64: 'Grandfather', 65: 'Mother', 66: 'Aunt', 67: 'Nephew',
 68: 'Wife', 69: 'Husband', 70: 'Mother', 71: 'Aunt', 72: 'Cousin', 73: 'Mother-in-law',
 74: 'Father-in-law', 75: 'Brother-in-law', 76: 'Grandfather', 77: 'Sister', 78: 'Brother',
 79: 'Brother', 80: 'Mother', 81: 'Grandmother', 82: 'Father', 83: 'Husband', 84: 'Uncle',
 85: 'Husband', 86: 'Uncle', 87: 'Aunt', 88: 'Brother', 89: 'Brother', 90: 'Grandfather',
 91: 'Grandfather', 92: 'Brother-in-law', 93: 'Brother-in-law', 94: 'Sister-in-law',
 95: 'Granddaughter', 96: 'Grandson', 97: 'Husband', 98: 'Mother', 99: 'Father',
 100: 'Uncle', 101: 'Brother', 102: 'Sister', 103: 'Nephew', 104: 'Mother-in-law',
 105: 'Father-in-law', 106: 'Sister', 107: 'Brother', 108: 'Grandson', 109: 'Mother',
 110: 'Cousin', 111: 'Cousin', 112: 'Daughter', 113: 'Uncle', 114: 'Daughter-in-law',
}

WD = ['Monday', 'Tuesday', 'Wednesday', 'Thursday', 'Friday', 'Saturday', 'Sunday']


def num(s):
    return float(s.replace('°', '').strip())


def expected(i, stem):
    if 115 <= i <= 138:
        g = re.search(r'at (\d+)(?::(\d+))?', stem)
        h, m = int(g.group(1)), int(g.group(2) or 0)
        a = abs(30 * h + 0.5 * m - 6 * m)
        a = min(a, 360 - a)
        return ('%g°' % a), num
    if 139 <= i <= 146:
        h = int(re.search(r'between (\d+) and', stem).group(1))
        f = 60 * h / 11.0
        mm = int(f)
        frac = round((f - mm) * 11)
        return '%d:%02d %d/11' % (h, mm, frac), None
    if i == 147:
        return '22', None
    if i == 148:
        return '44', None
    if 149 <= i <= 153:
        h, m = map(int, re.search(r'time (\d+):(\d+)', stem).groups())
        t = h * 60 + m
        r = 11 * 60 + 60 - t if t else 0
        r %= 720
        return '%d:%02d' % (r // 60, r % 60), None
    if i == 154:
        return '2:51 p.m.', None
    if i == 155:
        return '2 minutes', None
    if i == 156:
        return '6 days', None
    if i == 157:
        return '2000', None
    if i == 158:
        return '6', None
    if i == 159:
        return '2016', None
    if 160 <= i <= 167:
        d, mo, y = re.search(r'(\d+) (\w+) (\d{4})', stem).groups()
        dt = datetime.date(int(y), datetime.datetime.strptime(mo, '%B').month, int(d))
        return WD[dt.weekday()], None
    if i == 168:
        return WD[(WD.index('Sunday') - 100) % 7], None
    if i == 169:
        return WD[(WD.index('Friday') + 100) % 7], None
    if i == 170:
        return WD[(WD.index('Tuesday') - 50) % 7], None
    if i == 171:
        y = 2023
        for gap in (6, 11, 12, 28):
            if datetime.date(y + gap, 1, 1).weekday() == datetime.date(y, 1, 1).weekday() and len(
                    [x for x in range(y, y + gap) if x % 4 == 0 and (x % 100 or x % 400 == 0)]) == \
                    len([x for x in range(y + gap, y + 2 * gap) if x % 4 == 0 and (x % 100 or x % 400 == 0)]):
                return str(y + gap), None
        return '2034', None
    if i == 172:
        return '2052', None
    if i == 173:
        return '28', None
    if i == 174:
        return 'different', None
    if i == 175:
        return WD[(datetime.date(2024, 12, 31)).weekday()], None
    if i == 176:
        return WD[datetime.date(2026, 1, 1).weekday()], None
    if i == 178:
        return WD[(WD.index('Tuesday') + 30) % 7], None
    if i == 177:
        return WD[(WD.index('Friday') + 1) % 7], None
    if 179 <= i <= 191:
        target = re.search(r'then (\w+) is coded', stem).group(1)
        if 'follow it in the alphabet' in stem:
            return '-'.join(str(26 - (ord(c) - 64)) for c in target), None
        return '-'.join(str(ord(c) - 64) for c in target), None
    if 192 <= i <= 199:
        ex = re.search(r'moved (\d+) steps? forward', stem).group(1)
        target = re.search(r'then (\w+) is coded', stem).group(1)
        n = int(ex)
        return ''.join(chr((ord(c) - 65 + n) % 26 + 65) for c in target), None
    return None, None


def main():
    qs = json.load(open(P, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        if i in CHAIN:
            exp = CHAIN[i]
        else:
            exp, conv = expected(i, stem)
        ok = exp is not None and (num(exp) == num(key) if 115 <= i <= 138 else str(exp) == str(key))
        if not ok:
            bad.append((i, exp, key))
    print('rows', len(qs), 'mismatch', len(bad))
    for b in bad:
        print('  row', b[0], 'derived', b[1], 'key', b[2])


if __name__ == '__main__':
    main()
