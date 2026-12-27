"""Batch 1075: break the rows that allow two answers, then explain every row from the property that holds."""
import json
import math
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1075')
import cl
import render

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/classification/'
     'question-001.json')
RANK = ['cube', 'square', 'prime', 'even']
AS_CAT = {'fruit': 'ফল', 'vegetable': 'পাচলি', 'flower': 'ফুল', 'tree': 'গছ', 'bird': 'চৰাই',
          'animal': 'প্ৰাণী', 'colour': 'ৰং', 'shape': 'আকৃতি', 'profession': 'পেছা', 'place': 'ঠাই',
          'furniture': 'আচবাব', 'utensil': 'বাচন', 'vehicle': 'যান', 'toy': 'খেলনা',
          'stationery': 'লিখাৰ সামগ্ৰী', 'length': 'দীঘ', 'mass': 'ভৰ', 'volume': 'আয়তন',
          'time': 'সময়', 'money': 'ধন', 'angle': 'কোণ', 'power': 'শক্তি (বিদ্যুৎ)', 'data': 'তথ্য',
          'force': 'বল', 'energy': 'শক্তি'}


def intended(found, key):
    props = found.get(key) or found.get(str(key))
    if not props:
        return None
    for name in RANK:
        if name in props:
            return name
    return sorted(props)[0]


def kind_of(name):
    return 'multiple' if name.startswith('multiple of') else name


def unique_with(items, key):
    cands = {x for name in cl.number_preds(items[0])
             if (lambda x, name=name: cl.number_preds(x)[name]) for x in ()}
    fams = {}
    for name in cl.number_preds(items[0]):
        odd = cl.split(items, lambda n, name=name: cl.number_preds(n)[name])
        if odd is not None:
            fams.setdefault(odd, set()).add(name)
    return fams


def repair(nums, key, prop):
    """Replace the odd number with one that keeps this property unique and does not open a second answer."""
    triple = [n for n in nums if n != key]
    start = max(triple) + 1
    for cand in list(range(start, max(triple) * 3 + 10)) + list(range(min(triple) - 3, max(triple))):
        if cand in nums or cand < 2:
            continue
        trial = triple + [cand]
        if cl.split(trial, lambda n: cl.number_preds(n)[prop]) != cand:
            continue
        fams = unique_with(trial, cand)
        if set(fams) == {cand}:
            return trial, cand
    return nums, key


def explain_number(others, odd, prop):
    trio = ', '.join(map(str, others))
    if prop == 'prime':
        fac = next(d for d in range(2, int(math.isqrt(odd)) + 1) if odd % d == 0) if odd > 3 else None
        detail = ('%d = %d x %d, so it has a divisor besides 1 and itself' % (odd, fac, odd // fac)) if fac else \
                 '%d is neither prime nor composite' % odd
        return ('The other three numbers are all prime, that is they have no divisor except 1 and themselves: %s. '
                'The remaining number fails that test, %s. That is why it is the odd one out. Check: "%s are prime; '
                '%s is not".' % (trio, detail, trio, odd))
    if prop == 'square':
        r = math.isqrt(odd)
        return ('The other three are perfect squares, each the product of a whole number with itself: %s. The '
                'remaining number is not a square, because %d x %d = %d and %d x %d = %d, so it lies between two '
                'squares. Check: "%s" is the odd one out.' % (trio, r, r, r * r, r + 1, r + 1, (r + 1) * (r + 1), odd))
    if prop == 'cube':
        r = round(odd ** (1 / 3.0))
        return ('The other three are perfect cubes, each a whole number multiplied by itself twice: %s. The remaining '
                'number is not a cube, since the cubes on either side of it are %d and %d. Nothing else about it puts '
                'it outside the group. Check: "%s" is the odd one out.' % (trio, r ** 3, (r + 1) ** 3, odd))
    if prop == 'even':
        return ('The other three are all even numbers, each ending in 0, 2, 4, 6 or 8 and divisible by 2. The remaining '
                'number ends in an odd digit and leaves a remainder when divided by 2, so it cannot join them. Check: '
                '"%s" is the odd one out.' % odd)
    k = int(prop.split()[-1])
    return ('The other three are all multiples of %d: %s. The remaining number is not, because %d = %d x %d + %d and '
            'so leaves a remainder of %d. That is what separates it from the rest. Check: "%s" is the odd one out.'
            % (k, trio, odd, k, odd // k, odd % k, odd % k, odd))


def explain_as_number(others, odd, prop):
    trio = ', '.join(map(str, others))
    if prop == 'prime':
        return ('বাকী তিনিটা সংখ্যা মৌলিক, অৰ্থাৎ 1 আৰু নিজৰ বাহিৰে আন কোনো সংখ্যাৰে বিভাজ্য নহয়: %s। বাকী সংখ্যাটো '
                'এই পৰীক্ষাত উত্তীৰ্ণ নহয়, কাৰণ ইয়াৰ এটা অতিৰিক্ত উৎপাদক আছে। সেয়ে ই দলত নিমিলে। পৰীক্ষা: "%s" '
                'হৈছে পৃথক সংখ্যা।' % (trio, odd))
    if prop == 'square':
        r = math.isqrt(odd)
        return ('বাকী তিনিটা পূৰ্ণবৰ্গ, অৰ্থাৎ কোনো পূৰ্ণসংখ্যাক নিজেৰে পূৰণ কৰি পোৱা যায়: %s। বাকী সংখ্যাটো পূৰ্ণবৰ্গ নহয়, '
                'কাৰণ %d x %d = %d আৰু %d x %d = %d ৰ মাজত পৰে। সেয়ে ই দলত নিমিলে। পৰীক্ষা: "%s" পৃথক।'
                % (trio, r, r, r * r, r + 1, r + 1, (r + 1) ** 2, odd))
    if prop == 'cube':
        r = round(odd ** (1 / 3.0))
        return ('বাকী তিনিটা পূৰ্ণঘন, অৰ্থাৎ পূৰ্ণসংখ্যা দুবাৰ নিজেৰে পূৰণ কৰি পোৱা যায়: %s। বাকী সংখ্যাটো ঘন নহয়; '
                'ইয়াৰ দুয়োপাশে থকা ঘন %d আৰু %d। সেয়ে ই দলত নিমিলে। পৰীক্ষা: "%s" পৃথক।'
                % (trio, r ** 3, (r + 1) ** 3, odd))
    if prop == 'even':
        return ('বাকী তিনিটা যুগ্ম সংখ্যা, অৰ্থাৎ 2 ৰে বিভাজ্য আৰু শেষ অংক 0, 2, 4, 6 বা 8। বাকী সংখ্যাটোৰ শেষ অংক '
                'অযুগ্ম আৰু 2 ৰে ভাগ কৰিলে ভাগশেষ থাকে। সেয়ে ই দলত নিমিলে। পৰীক্ষা: "%s" পৃথক।' % odd)
    k = int(prop.split()[-1])
    return ('বাকী তিনিটা %d ৰ গুণিতক: %s। বাকী সংখ্যাটো নহয়, কাৰণ %d = %d x %d + %d, অৰ্থাৎ ভাগশেষ %d থাকে। '
            'এইটোৱেই ইয়াক আনবোৰৰ পৰা পৃথক কৰে। পৰীক্ষা: "%s" পৃথক।'
            % (k, trio, odd, k, odd // k, odd % k, odd % k, odd))


def explain_words(items, key, table):
    others = [w for w in items if w != key]
    shared = table[others[0].lower()]
    own = table[key.lower()]
    if table is cl.UNIT:
        return ('The other three are units of the same quantity: %s all measure %s, so they can be added and compared. '
                '%s measures %s instead, which is a different quantity, so it cannot be used alongside them. Check: '
                '"%s measures %s, not %s".' % (', '.join(others), shared, key, own, key, own, shared),
                '%s ৰ প্রত্যেকটো একে ধৰণৰ ৰাশি জোখে: এইবোৰ %s ৰ একক। %s এ %s জোখে, যি বেলেগ ৰাশি, সেয়ে ইহঁতৰ '
                'লগত নিমিলে। পৰীক্ষা: "%s এ %s জোখে, %s নহয়"।'
                % (', '.join(others), AS_CAT.get(shared, shared), key, AS_CAT.get(own, own), key,
                   AS_CAT.get(own, own), AS_CAT.get(shared, shared)))
    return ('The other three belong to one class: %s are all %ss, which is what holds the group together. %s belongs '
            'to a different class, %s, so it is the one that does not fit. Check: "%s is a %s, not a %s".'
            % (', '.join(others), shared, key, own, key, AS_CAT.get(own, own) if False else own, shared),
            '%s ৰ প্রত্যেকটো এটা শ্ৰেণীৰ: এইবোৰ %s। %s আন এটা শ্ৰেণীৰ — %s — সেয়ে ই দলত নিমিলে। '
            'পৰীক্ষা: "%s %s, %s নহয়"।'
            % (', '.join(others), AS_CAT.get(shared, shared), key, AS_CAT.get(own, own), key,
               AS_CAT.get(own, own), AS_CAT.get(shared, shared)))


def main():
    qs = json.load(open(F, encoding='utf8'))
    repaired = []
    for i, q in enumerate(qs):
        kind, items = cl.parse(q)
        if kind != 'number':
            continue
        key = int(q['options'][q['correct']]['en'])
        cands, _, found = cl.solve(q)
        if len(cands) != 1:
            prop = intended({k: v for k, v in my_found(q, items).items()}, key)
            trial, new_key = repair(items, key, prop)
            if new_key != key:
                old = str(key)
                q['q']['en'] = q['q']['en'].replace(old, str(new_key))
                for o in q['options']:
                    if o['en'] == old:
                        o['en'] = str(new_key)
                        o['as'] = str(new_key)
                repaired.append((i, key, new_key))
    for i, q in enumerate(qs):
        kind, items = cl.parse(q)
        key = q['options'][q['correct']]['en']
        if kind == 'number':
            cands, _, found = cl.solve(q)
            assert cands == [int(key)], (i, cands, key)
            prop = intended(found, int(key))
            others = [n for n in items if n != int(key)]
            q['explanation'] = {'en': explain_number(others, int(key), prop),
                                'as': explain_as_number(others, int(key), prop)}
        elif kind == 'letter':
            cands, _, found = cl.solve(q)
            assert cands == [key], (i, cands, key)
            vowels = [c for c in items if c != key]
            if found[key] == {'vowel'}:
                en = ('The other three letters are vowels, sounds made without closing the mouth: %s. %s is a '
                      'consonant, so it is the one letter that does not belong with them. Check: "%s are vowels and '
                      '%s is not".' % (', '.join(vowels), key, ', '.join(vowels), key))
                as_ = ('বাকী তিনিটা আখৰ স্বৰবৰ্ণ: %s। %s ব্যঞ্জনবৰ্ণ, সেয়ে ই এইবোৰৰ লগত নিমিলে। পৰীক্ষা: "%s '
                       'স্বৰবৰ্ণ, %s নহয়"।' % (', '.join(vowels), key, ', '.join(vowels), key))
            else:
                en = ('The other three letters are consonants, sounds that need a vowel beside them: %s. %s is a '
                      'vowel, so it is the one letter that does not belong with them. Check: "%s are consonants and '
                      '%s is not".' % (', '.join(vowels), key, ', '.join(vowels), key))
                as_ = ('বাকী তিনিটা আখৰ ব্যঞ্জনবৰ্ণ: %s। %s স্বৰবৰ্ণ, সেয়ে ই এইবোৰৰ লগত নিমিলে। পৰীক্ষা: "%s '
                       'ব্যঞ্জনবৰ্ণ, %s নহয়"।' % (', '.join(vowels), key, ', '.join(vowels), key))
            q['explanation'] = {'en': en, 'as': as_}
        else:
            cands, _, found = cl.solve(q)
            assert cands == [key], (i, cands, key)
            table = cl.UNIT if any(w.lower() in cl.UNIT for w in items) else cl.CATEGORY
            en, as_ = explain_words(items, key, table)
            q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if len(cl.solve(q)[0] or []) != 1
           or str(cl.solve(q)[0][0]) != q['options'][q['correct']]['en']]
    print('rows', len(qs), 'numbers replaced', repaired, 'unconfirmed', bad)


def my_found(q, items):
    fams = {}
    for name in cl.number_preds(items[0]):
        odd = cl.split(items, lambda n, name=name: cl.number_preds(n)[name])
        if odd is not None:
            fams.setdefault(odd, set()).add(name)
    return fams


if __name__ == '__main__':
    main()
