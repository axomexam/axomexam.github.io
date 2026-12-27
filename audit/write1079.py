"""Batch 1079: mathematical operations — explanations that show the rewritten expression and every step."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1079')
import mo
import render

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/mathematical-operations/'
     'question-001.json')
SHOW = {'*': '×', '/': '÷'}


def show(items):
    out = []
    for kind, val in items:
        out.append((' %s ' % SHOW.get(val, val)) if kind == 'op' else str(val))
    return ''.join(out).strip()


def trace(items):
    """Multiply and divide left to right, then add and subtract; keep the lines for the explanation."""
    lines = []
    work = [int(v) if k == 'num' else v for k, v in items]
    i = 1
    while i < len(work):
        if work[i] in ('*', '/'):
            a, b = work[i - 1], work[i + 1]
            val = a * b if work[i] == '*' else (a // b if a % b == 0 else a / b)
            lines.append('%d %s %d = %s' % (a, SHOW[work[i]], b, val))
            work[i - 1:i + 2] = [val]
            i = max(i - 1, 1)
            continue
        i += 2
    total = work[0]
    i = 1
    rest = [work[0]]
    while i < len(work):
        total = total + work[i + 1] if work[i] == '+' else total - work[i + 1]
        rest.append('%s %d' % ('+' if work[i] == '+' else '−', work[i + 1]))
        i += 2
    if isinstance(total, float) and total.is_integer():
        total = int(total)
    return lines, ' '.join(str(x) for x in rest), total


def mapping_text(mp):
    return ', '.join('%s stands for %s' % (SHOW.get(k, k), SHOW.get(v, v)) for k, v in mp.items())


def en(q, fam, want, x):
    key = q['options'][q['correct']]['en']
    if fam == 'substitute':
        mp = x['mp']
        lines, rest, total = trace(x['tokens'])
        step = '; '.join(lines)
        return ('The stem renames the signs: %s. So the expression %s has to be read as %s. Working in the usual order, '
                'multiplication and division first: %s, which leaves %s = %s. That is why the answer is %s. Check: '
                '"%s = %s".'
                % (mapping_text(mp), x['expr'], show(x['tokens']), (step + ', after which ') + rest if step else rest,
                   rest, total, key, x['expr'], key))
    if fam == 'simplify':
        lines, rest, total = trace(x['tokens'])
        return ('Nothing is renamed here, so the ordinary order applies: division and multiplication before addition and '
                'subtraction, and the dividing and multiplying runs are read left to right. Working %s: %s, which leaves '
                '%s = %s. Check: "%s = %s".'
                % (x['expr'], '; '.join(lines), rest, total, x['expr'], key))
    if fam == 'missing':
        lhs = x['lhs'].replace('?', str(x['x']))
        lines, rest, total = trace(mo.tokenize(lhs))
        return ('Put the missing number in place and test it: with %s in the gap the left side reads %s. Working that '
                'out, %s, and the value is %s, which matches the right side. No other whole number fits, so the missing '
                'number is %s. Check: "%s".'
                % (x['x'], lhs, '; '.join(lines) if lines else rest, total, key, lhs + ' = ' + x['rhs']))
    if fam == 'pattern':
        a, b, r1, c, d, r2 = x['ex']
        name = rule_name(x['rule'], x['ex'])
        return ('The two worked lines have to be explained by one rule. %s, and %s, so the sign in these lines does not '
                'mean what it usually means: it stands for %s. Applying that to the third line gives %d and %d, so the '
                'answer is %s. Check: "%s".'
                % ('%d and %d give %d' % (a, b, r1), '%d and %d give %d' % (c, d, r2), name, x['e'], x['f'], key,
                   '%s %s %s = %s' % (x['e'], x['op'], x['f'], key)))
    if fam == 'hash':
        rule = x['rule']
        a, b = x['x'], x['y']
        return ('The sign # is defined by the stem as %s, so it is not a normal operation: a takes the place of the first '
                'number and b the place of the second. With a = %d and b = %d the rule gives %d − %d = %d. Check: "a # b '
                '= %s for a = %d, b = %d".'
                % (rule, a, b, a * a, b * b, a * a - b * b, key, a, b))
    return None


def rule_name(fn, ex):
    a, b, r, c, d, r2 = ex
    if fn(a, b) == a - b:
        return 'subtraction, a − b'
    if fn(a, b) == a + b:
        return 'addition, a + b'
    if fn(a, b) == a * b:
        return 'multiplication, a × b'
    k = r - a * b
    if fn(a, b) == a * b + k:
        return 'multiplication followed by adding %d' % k
    k2 = r - (a + b)
    return 'addition followed by adding %d' % k2


def as_(q, fam, want, x):
    key = q['options'][q['correct']]['as']
    if fam == 'substitute':
        mp = x['mp']
        lines, rest, total = trace(x['tokens'])
        mp_as = ', '.join('%s ৰ অৰ্থ %s' % (SHOW.get(k, k), SHOW.get(v, v)) for k, v in mp.items())
        return ('প্ৰশ্নত চিহ্নবোৰৰ অৰ্থ সলনি কৰা হৈছে: %s। সেয়ে %s ক %s হিচাপে পঢ়িব লাগে। সাধাৰণ নিয়মেৰে প্ৰথমে পূৰণ '
                'আৰু হৰণ: %s, তেতিয়া থাকে %s = %s। সেয়ে উত্তৰ %s। পৰীক্ষা: "%s = %s"।'
                % (mp_as, x['expr'], show(x['tokens']),
                   (('; '.join(lines) + ', তাৰ পিছত ') + rest) if lines else rest, rest, total, key, x['expr'], key))
    if fam == 'simplify':
        lines, rest, total = trace(x['tokens'])
        return ('ইয়াত কোনো চিহ্ন সলনি হোৱা নাই, সেয়ে সাধাৰণ ক্ৰম খাটে: যোগ-বিয়োগৰ আগতে হৰণ আৰু পূৰণ, আৰু সিহঁত বাওঁৰ '
                'পৰা সোঁলৈ। %s ক হিচাপ কৰিলে: %s, তেতিয়া থাকে %s = %s। পৰীক্ষা: "%s = %s"।'
                % (x['expr'], '; '.join(lines), rest, total, x['expr'], key))
    if fam == 'missing':
        return ('হেৰোৱা সংখ্যাটো ঠাইত বহুৱাই চালে বাওঁফাল %s হয়। হিচাপ কৰিলে পোৱা যায় %s, যি সোঁফালৰ লগত মিলে; আন '
                'কোনো পূৰ্ণসংখ্যাই নিমিলে। সেয়ে উত্তৰ %s। পৰীক্ষা: "%s = %s"।'
                % (x['lhs'].replace('?', str(x['x'])), x['x'], key, x['lhs'].replace('?', str(x['x'])), x['rhs']))
    if fam == 'pattern':
        a, b, r1, c, d, r2 = x['ex']
        return ('দুয়ো উদাহৰণ একেই নিয়মে চলিব লাগে। %d আৰু %d ৰ পৰা %d, আৰু %d আৰু %d ৰ পৰা %d — সেয়ে চিহ্নটোৱে সাধাৰণ '
                'অৰ্থ নিদিয়ে, ই বিয়োগ (বা যোগ/পূৰণ) বুজায়। তৃতীয় শাৰীত %d আৰু %d লগালে %s পোৱা যায়। পৰীক্ষা: '
                '"%s %s %s = %s"।' % (a, b, r1, c, d, r2, x['e'], x['f'], key, x['e'], x['op'], x['f'], key))
    if fam == 'hash':
        a, b = x['x'], x['y']
        return ('# ৰ অৰ্থ প্ৰশ্নতে দিয়া আছে: %s। অৰ্থাৎ a ৰ ঠাইত প্ৰথম সংখ্যা আৰু b ৰ ঠাইত দ্বিতীয় সংখ্যা বহে। '
                'a = %d, b = %d দিলে %d − %d = %d পোৱা যায়। পৰীক্ষা: "a = %d, b = %d ৰ বাবে a # b = %s"।'
                % (x['rule'], a, b, a * a, b * b, a * a - b * b, a, b, key))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        fam, want, hits, x = mo.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'])
        e, a = en(q, fam, want, x), as_(q, fam, want, x)
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if mo.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed', bad)


if __name__ == '__main__':
    main()
