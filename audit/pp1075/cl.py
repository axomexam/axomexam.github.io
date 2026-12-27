"""Batch 1075: odd-one-out — find the property that three of the four items share and name the fourth."""
import math
import re

VOWELS = set('AEIOU')
CATEGORY = {
    'apple': 'fruit', 'mango': 'fruit', 'banana': 'fruit', 'carrot': 'vegetable',
    'rose': 'flower', 'lotus': 'flower', 'lily': 'flower', 'neem': 'tree',
    'sparrow': 'bird', 'crow': 'bird', 'parrot': 'bird', 'tiger': 'animal',
    'lion': 'animal', 'elephant': 'animal',
    'red': 'colour', 'blue': 'colour', 'green': 'colour',
    'circle': 'shape', 'square': 'shape', 'triangle': 'shape',
    'doctor': 'profession', 'teacher': 'profession', 'engineer': 'profession',
    'dentist': 'profession', 'pharmacist': 'profession', 'surgeon': 'profession',
    'carpenter': 'profession', 'tailor': 'profession', 'farmer': 'profession',
    'pilot': 'profession', 'sailor': 'profession', 'driver': 'profession',
    'judge': 'profession', 'lawyer': 'profession', 'nurse': 'profession',
    'architect': 'profession', 'scientist': 'profession', 'shopkeeper': 'profession',
    'chef': 'profession',
    'hospital': 'place', 'clinic': 'place', 'school': 'place', 'bank': 'place',
    'workshop': 'place', 'kitchen': 'place', 'office': 'place', 'factory': 'place',
    'airport': 'place', 'court': 'place', 'police station': 'place', 'post office': 'place',
    'library': 'place', 'laboratory': 'place', 'studio': 'place', 'shop': 'place',
    'market': 'place', 'mall': 'place',
    'chair': 'furniture', 'table': 'furniture', 'bed': 'furniture', 'spoon': 'utensil',
    'car': 'vehicle', 'bus': 'vehicle', 'train': 'vehicle', 'kite': 'toy',
    'pen': 'stationery', 'pencil': 'stationery', 'eraser': 'stationery',
}
UNIT = {
    'metre': 'length', 'centimetre': 'length', 'kilometre': 'length',
    'kilogram': 'mass', 'gram': 'mass', 'tonne': 'mass',
    'litre': 'volume', 'millilitre': 'volume', 'gallon': 'volume',
    'second': 'time', 'minute': 'time', 'hour': 'time',
    'rupee': 'money', 'paisa': 'money', 'dollar': 'money',
    'degree': 'angle', 'radian': 'angle', 'gradian': 'angle',
    'watt': 'power', 'kilowatt': 'power', 'horsepower': 'power',
    'byte': 'data', 'kilobyte': 'data', 'megabyte': 'data',
    'newton': 'force', 'dyne': 'force', 'pound-force': 'force',
    'joule': 'energy', 'calorie': 'energy', 'kilowatt-hour': 'energy',
}


def is_prime(n):
    if n < 2:
        return False
    for d in range(2, int(math.isqrt(n)) + 1):
        if n % d == 0:
            return False
    return True


def is_square(n):
    return n >= 0 and math.isqrt(n) ** 2 == n


def is_cube(n):
    r = round(n ** (1 / 3.0))
    return any((r + d) ** 3 == n for d in (-1, 0, 1))


def number_preds(n):
    out = {'prime': is_prime(n), 'even': n % 2 == 0, 'square': is_square(n), 'cube': is_cube(n)}
    for k in range(3, 13):
        out['multiple of %d' % k] = n % k == 0
    return out


def split(items, pred):
    """The item that fails when the other three share the property (or None)."""
    have = [x for x in items if pred(x)]
    lack = [x for x in items if not pred(x)]
    return lack[0] if len(have) == 3 and len(lack) == 1 else None


def parse(q):
    s = q['q']['en'].split(':', 1)[1].strip().rstrip('?')
    nums = re.findall(r'-?\d+', s)
    if len(nums) == 4 and len(re.sub(r'[-\d,\s]', '', s)) == 0:
        return 'number', [int(x) for x in nums]
    words = [w.strip() for w in s.split(',')]
    if all(len(w) == 1 and w.isalpha() for w in words):
        return 'letter', words
    return 'word', words


def solve(q):
    kind, items = parse(q)
    if kind == 'number':
        found = {}
        for name in number_preds(items[0]):
            odd = split(items, lambda n, name=name: number_preds(n)[name])
            if odd is not None:
                found.setdefault(odd, set()).add(name)
        cands = set(found)
        if not cands:
            return None, None, {}
        key = int(q['options'][q['correct']]['en'])
        return sorted(cands), key, found
    if kind == 'letter':
        found = {}
        for odd in split(items, lambda c: c.upper() in VOWELS), None:
            pass
        odd = split(items, lambda c: c.upper() in VOWELS)
        others = [c for c in items if c != odd]
        if odd is None:
            odd = split(items, lambda c: c.upper() not in VOWELS)
            others = [c for c in items if c != odd]
            if odd is None:
                return None, None, {}
            found[odd] = {'consonant'}
        else:
            found[odd] = {'vowel'}
        return sorted(found), q['options'][q['correct']]['en'], found
    table = UNIT if any(w.lower() in UNIT for w in items) else CATEGORY
    found = {}
    for cand in items:
        others = [w for w in items if w != cand]
        cats = {table.get(w.lower(), '?') for w in others}
        if len(cats) == 1 and table.get(cand.lower(), '?') != cats.pop():
            found.setdefault(cand, set()).add(table.get(cand.lower(), '?'))
    if not found:
        return None, None, {}
    return sorted(found), q['options'][q['correct']]['en'], found
