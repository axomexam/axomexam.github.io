#!/usr/bin/env python3
"""Fractions & Decimals: 120 hard bilingual questions for Assam Police Combo."""

import itertools
import sys
from decimal import Decimal, getcontext
from fractions import Fraction

sys.path.insert(0, "tools")
from combo_bank import add, write_bank, as_num as A, frac

getcontext().prec = 28
rows = []


def mixed(f):
    f = Fraction(f)
    if f.denominator == 1:
        return str(f.numerator)
    if abs(f.numerator) > f.denominator:
        w = f.numerator // f.denominator
        r = f.numerator % f.denominator
        return f"{w} {r}/{f.denominator}"
    return f"{f.numerator}/{f.denominator}"


def dec_str(d):
    d = Decimal(d)
    s = format(d.normalize(), "f")
    return s


# 1. Compare two fractions ---------------------------------------------------
for (n1, d1), (n2, d2) in [((3, 4), (5, 7)), ((7, 9), (5, 6)), ((11, 15), (13, 18)),
                            ((9, 13), (7, 10)), ((17, 20), (21, 25)), ((8, 11), (13, 17))]:
    f1, f2 = Fraction(n1, d1), Fraction(n2, d2)
    sym = ">" if f1 > f2 else ("<" if f1 < f2 else "=")
    add(rows, f"Compare the fractions {n1}/{d1} and {n2}/{d2}. Which relation is correct?",
        f"{A(n1)}/{A(d1)} আৰু {A(n2)}/{A(d2)} ভগ্নাংশ দুটা তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        f"{n1}/{d1} {sym} {n2}/{d2}",
        [f"{n1}/{d1} {'<' if sym != '<' else '>'} {n2}/{d2}",
         f"{n1}/{d1} = {n2}/{d2}",
         f"{n2}/{d2} {sym} {n1}/{d1}"],
        f"Cross-multiply: {n1} x {d2} = {n1*d2} and {n2} x {d1} = {n2*d1}; so {n1}/{d1} {sym} {n2}/{d2}.",
        f"ক্ৰছ-গুণ কৰিলে {A(n1)} x {A(d2)} = {A(n1*d2)} আৰু {A(n2)} x {A(d1)} = {A(n2*d1)}; সেয়ে {A(n1)}/{A(d1)} {sym} {A(n2)}/{A(d2)}।",
        ("frac_cmp", [n1, d1, n2, d2]))

# 2/3. Order fractions -------------------------------------------------------
ORDER_SETS = [[(2, 3), (3, 5), (5, 8)], [(7, 10), (2, 3), (11, 15)],
              [(5, 6), (7, 9), (9, 11)], [(3, 7), (4, 9), (5, 11)],
              [(8, 15), (11, 20), (7, 12)], [(13, 18), (7, 10), (11, 15)]]
for fs in ORDER_SETS:
    asc = sorted(fs, key=lambda x: Fraction(*x))
    asc_s = " < ".join(f"{n}/{d}" for n, d in asc)
    wrong = []
    for perm in itertools.permutations(fs):
        s = " < ".join(f"{n}/{d}" for n, d in perm)
        if s != asc_s and s not in wrong:
            wrong.append(s)
    add(rows, f"Arrange the fractions {', '.join(f'{n}/{d}' for n, d in fs)} in ascending order.",
        f"{', '.join(f'{A(n)}/{A(d)}' for n, d in fs)} ভগ্নাংশসমূহ আৰোহী ক্ৰমত সজোৱা।",
        asc_s, wrong[:3],
        f"Converting to decimals gives {' < '.join(f'{n}/{d}' for n, d in asc)}.",
        f"দশমিকলৈ ৰূপান্তৰ কৰিলে {' < '.join(f'{A(n)}/{A(d)}' for n, d in asc)} পোৱা যায়।",
        ("order_frac", [list(map(list, fs)), "asc"]))

    desc_s = " > ".join(f"{n}/{d}" for n, d in reversed(asc))
    wrongd = []
    for perm in itertools.permutations(fs):
        s = " > ".join(f"{n}/{d}" for n, d in perm)
        if s != desc_s and s not in wrongd:
            wrongd.append(s)
    add(rows, f"Arrange the fractions {', '.join(f'{n}/{d}' for n, d in fs)} in descending order.",
        f"{', '.join(f'{A(n)}/{A(d)}' for n, d in fs)} ভগ্নাংশসমূহ অৱৰোহী ক্ৰমত সজোৱা।",
        desc_s, wrongd[:3],
        f"Converting to decimals gives {' > '.join(f'{n}/{d}' for n, d in reversed(asc))}.",
        f"দশমিকলৈ ৰূপান্তৰ কৰিলে {' > '.join(f'{A(n)}/{A(d)}' for n, d in reversed(asc))} পোৱা যায়।",
        ("order_frac", [list(map(list, fs)), "desc"]))

# 4. Add fractions -----------------------------------------------------------
for a, b, c, d in [(3, 4, 5, 6), (2, 3, 7, 9), (5, 8, 7, 12), (4, 9, 5, 6),
                   (7, 10, 3, 5), (5, 6, 7, 9)]:
    s = Fraction(a, b) + Fraction(c, d)
    v = f"{s.numerator}/{s.denominator}" if s.denominator != 1 else str(s.numerator)
    add(rows, f"Find the sum: {a}/{b} + {c}/{d}.",
        f"যোগফল নিৰ্ণয় কৰা: {A(a)}/{A(b)} + {A(c)}/{A(d)}।",
        v, [frac(a + c, b + d), f"{(s*2).numerator}/{(s*2).denominator}", f"{(s-1).numerator}/{(s-1).denominator}", "1"],
        f"With a common denominator the two fractions add to {v}.",
        f"{A(b)} আৰু {A(d)} ৰ ল.সা.গু. লৈ দুয়োটা ভগ্নাংশ একে হৰত লিখি যোগ কৰিলে {A(a)}/{A(b)} + {A(c)}/{A(d)} = {v}।",
        ("frac_add", [[a, b], [c, d]]))

# 5. Subtract fractions ------------------------------------------------------
for a, b, c, d in [(7, 8, 3, 5), (9, 10, 5, 6), (11, 12, 7, 9), (13, 15, 7, 10),
                   (5, 6, 3, 8), (8, 9, 5, 12)]:
    s = Fraction(a, b) - Fraction(c, d)
    v = f"{s.numerator}/{s.denominator}" if s.denominator != 1 else str(s.numerator)
    add(rows, f"Find the difference: {a}/{b} - {c}/{d}.",
        f"পাৰ্থক্য নিৰ্ণয় কৰা: {A(a)}/{A(b)} - {A(c)}/{A(d)}।",
        v, [frac(a - c, b - d), f"{(s*2).numerator}/{(s*2).denominator}", f"{(s+1).numerator}/{(s+1).denominator}", "0"],
        f"With a common denominator, {a}/{b} - {c}/{d} = {v}.",
        f"একে হৰত লিখিলে {A(a)}/{A(b)} - {A(c)}/{A(d)} = {v}।",
        ("frac_sub", [a, b, c, d]))

# 6. Multiply fractions ------------------------------------------------------
for a, b, c, d in [(3, 5, 10, 9), (4, 7, 21, 8), (5, 12, 8, 15), (7, 9, 18, 35),
                   (6, 11, 33, 16), (9, 14, 28, 27)]:
    s = Fraction(a, b) * Fraction(c, d)
    v = f"{s.numerator}/{s.denominator}" if s.denominator != 1 else str(s.numerator)
    add(rows, f"Multiply: ({a}/{b}) x ({c}/{d}).",
        f"গুণ কৰা: ({A(a)}/{A(b)}) x ({A(c)}/{A(d)})।",
        v, [frac(a * c, b * d + 1), f"{(s*2).numerator}/{(s*2).denominator}", f"{a*c}/{b*d+2}", "1"],
        f"Multiply numerators and denominators and cancel: ({a} x {c})/({b} x {d}) = {v}.",
        f"লব আৰু হৰ গুণি কটা: ({A(a)} x {A(c)})/({A(b)} x {A(d)}) = {v}।",
        ("frac_mul", [a, b, c, d]))

# 7. Divide fractions --------------------------------------------------------
for a, b, c, d in [(3, 4, 9, 16), (5, 6, 10, 21), (7, 8, 21, 32), (4, 9, 8, 27),
                   (9, 10, 27, 40), (8, 15, 16, 45)]:
    s = Fraction(a, b) / Fraction(c, d)
    v = f"{s.numerator}/{s.denominator}" if s.denominator != 1 else str(s.numerator)
    add(rows, f"Divide: ({a}/{b}) / ({c}/{d}).",
        f"হৰণ কৰা: ({A(a)}/{A(b)}) / ({A(c)}/{A(d)})।",
        v, [frac(a * c, b * d), f"{(s*2).numerator}/{(s*2).denominator}", f"{(s+1).numerator}/{(s+1).denominator}", "1"],
        f"Multiply by the reciprocal: {a}/{b} x {d}/{c} = {v}.",
        f"প্ৰতিক্ৰমেৰে গুণ কৰা: {A(a)}/{A(b)} x {A(d)}/{A(c)} = {v}।",
        ("frac_div", [a, b, c, d]))

# 8. Complex fraction --------------------------------------------------------
for a, b, c, d, e, f in [(1, 2, 1, 3, 1, 4), (2, 3, 3, 4, 5, 6), (3, 5, 7, 10, 2, 5),
                          (5, 8, 3, 4, 15, 16), (4, 7, 2, 5, 8, 35), (7, 12, 5, 6, 7, 10)]:
    num = Fraction(a, b) + Fraction(c, d)
    den = Fraction(e, f)
    s = num / den
    v = f"{s.numerator}/{s.denominator}" if s.denominator != 1 else str(s.numerator)
    add(rows, f"Simplify: ({a}/{b} + {c}/{d}) / ({e}/{f}).",
        f"সৰল কৰা: ({A(a)}/{A(b)} + {A(c)}/{A(d)}) / ({A(e)}/{A(f)})।",
        v, [frac(a * f + c * f, b * e), f"{(s*2).numerator}/{(s*2).denominator}", f"{(s-1).numerator}/{(s-1).denominator}", "1"],
        f"First add the numerator to get {num.numerator}/{num.denominator}, then multiply by {f}/{e}: the result is {v}.",
        f"প্ৰথমে লব যোগ কৰিলে {A(num.numerator)}/{A(num.denominator)} পোৱা যায়, তাৰ পিছত {A(f)}/{A(e)} ৰে গুণিলে {v}।",
        ("complex_frac", [a, b, c, d, e, f]))

# 9. Fraction of a quantity --------------------------------------------------
for n, d, whole in [(3, 5, 250), (4, 7, 420), (5, 8, 640), (7, 12, 720),
                    (9, 20, 800), (11, 15, 900)]:
    v = Fraction(n, d) * whole
    v = int(v)
    add(rows, f"What is {n}/{d} of {whole}?",
        f"{A(whole)} ৰ {A(n)}/{A(d)} কিমান?",
        v, [whole - v, v + n, v - d, whole // d],
        f"{n}/{d} of {whole} = ({n} x {whole}) / {d} = {v}.",
        f"{A(whole)} ৰ {A(n)}/{A(d)} = ({A(n)} x {A(whole)}) / {A(d)} = {A(v)}।",
        ("frac_of", [n, d, whole]))

# 10. Mixed numbers ----------------------------------------------------------
for w1, n1, d1, w2, n2, d2, op in [(3, 2, 5, 2, 3, 7, "+"), (3, 1, 3, 2, 3, 5, "+"),
                                    (5, 2, 7, 2, 5, 7, "-"), (4, 3, 8, 1, 5, 6, "-"),
                                    (2, 5, 9, 3, 2, 3, "+"), (6, 1, 4, 2, 7, 8, "-")]:
    f1 = Fraction(w1 * d1 + n1, d1)
    f2 = Fraction(w2 * d2 + n2, d2)
    s = f1 + f2 if op == "+" else f1 - f2
    v = mixed(s)
    other = mixed(f1 + f2 if op == "-" else f1 - f2)
    add(rows, f"Simplify: {w1} {n1}/{d1} {op} {w2} {n2}/{d2}.",
        f"সৰল কৰা: {A(w1)} {A(n1)}/{A(d1)} {op} {A(w2)} {A(n2)}/{A(d2)}।",
        v, [other, mixed(s + 1), mixed(s - Fraction(1, 2)), mixed(f1)],
        f"Convert to improper fractions: {f1.numerator}/{f1.denominator} {op} {f2.numerator}/{f2.denominator} = {s.numerator}/{s.denominator} = {v}.",
        f"অশুদ্ধ ভগ্নাংশলৈ ৰূপান্তৰ কৰিলে {A(f1.numerator)}/{A(f1.denominator)} {op} {A(f2.numerator)}/{A(f2.denominator)} = {v}।",
        ("mixed_op", [w1, n1, d1, w2, n2, d2, op]))

# 11. Recurring decimal to fraction -----------------------------------------
for rep in ["3", "6", "27", "45", "63", "135"]:
    k = len(rep)
    s = Fraction(int(rep), 10 ** k - 1)
    v = f"{s.numerator}/{s.denominator}"
    add(rows, f"Express the recurring decimal 0.{rep}‾ (i.e. 0.{rep}{rep}{rep}...) as a fraction in lowest terms.",
        f"পৌনঃপুনিক দশমিক 0.{rep}‾ (অৰ্থাৎ 0.{rep}{rep}{rep}...) ক লঘিষ্ঠ ৰূপত ভগ্নাংশ হিচাপে প্ৰকাশ কৰা।",
        v, [f"{int(rep)}/{10 ** k}", f"{int(rep)}/{10 ** k - 2}", f"{int(rep)+1}/{10 ** k - 1}", f"1/{int(rep)}"],
        f"For a pure repetend of {k} digits, 0.{rep}‾ = {int(rep)}/(10^{k} - 1) = {int(rep)}/{10**k-1} = {v}.",
        f"{A(k)} অংকৰ বিশুদ্ধ পৌনঃপুনিকৰ বাবে 0.{A(rep)}‾ = {A(int(rep))}/(10^{A(k)} - 1) = {v}।",
        ("rec_to_frac", [rep]))

# 12. Fraction to decimal ----------------------------------------------------
for n, d in [(7, 8), (9, 16), (13, 20), (11, 25), (17, 40), (19, 50)]:
    s = Fraction(n, d)
    dv = Decimal(s.numerator) / Decimal(s.denominator)
    v = dec_str(dv)
    add(rows, f"Express the fraction {n}/{d} as a decimal.",
        f"{A(n)}/{A(d)} ভগ্নাংশক দশমিকত প্ৰকাশ কৰা।",
        v, [dec_str(dv + Decimal("0.01")), dec_str(dv - Decimal("0.01")), dec_str(dv + Decimal("0.1")), dec_str(dv * 2)],
        f"Divide the numerator by the denominator: {n} / {d} = {v}.",
        f"লবক হৰেৰে হৰণ কৰিলে {A(n)} / {A(d)} = {A(v)}।",
        ("to_decimal", [n, d]))

# 13. Decimal addition / subtraction ----------------------------------------
for x, y, op in [("12.45", "7.8", "+"), ("9.06", "4.7", "-"), ("15.375", "8.25", "+"),
                 ("20.5", "13.75", "-"), ("6.125", "9.5", "+"), ("18.04", "9.86", "-")]:
    dx, dy = Decimal(x), Decimal(y)
    v = dec_str(dx + dy if op == "+" else dx - dy)
    add(rows, f"Evaluate: {x} {op} {y}.",
        f"মান নিৰ্ণয় কৰা: {A(x)} {op} {A(y)}।",
        v, [dec_str(dx + dy if op == "-" else dx - dy), dec_str((dx + dy if op == "+" else dx - dy) + Decimal("0.1")), dec_str((dx + dy if op == "+" else dx - dy) - Decimal("0.01")), dec_str(dx * dy)],
        f"Line up the decimal points: {x} {op} {y} = {v}.",
        f"দশমিক বিন্দু একে শাৰীত ৰাখি {A(x)} {op} {A(y)} = {A(v)}।",
        ("dec_op", [x, y, op]))

# 14. Decimal multiplication / division -------------------------------------
for x, y, op in [("2.5", "1.6", "x"), ("0.75", "0.4", "x"), ("4.8", "1.2", "/"),
                 ("9.6", "0.8", "/"), ("3.25", "4", "x"), ("12.6", "0.7", "/")]:
    dx, dy = Decimal(x), Decimal(y)
    v = dec_str(dx * dy if op == "x" else dx / dy)
    add(rows, f"Evaluate: {x} {op} {y}.",
        f"মান নিৰ্ণয় কৰা: {A(x)} {op} {A(y)}।",
        v, [dec_str(dx * dy if op == "/" else dx / dy), dec_str((dx * dy if op == "x" else dx / dy) + Decimal("1")), dec_str((dx * dy if op == "x" else dx / dy) - Decimal("0.1")), dec_str(dx + dy)],
        f"{x} {op} {y} = {v}.",
        f"{A(x)} {op} {A(y)} = {A(v)}।",
        ("dec_op", [x, y, op]))

# 15. Order decimals ---------------------------------------------------------
for ds in [["0.3", "0.29", "0.301"], ["0.45", "0.405", "0.5"],
           ["1.2", "1.19", "1.205"], ["0.08", "0.8", "0.081"],
           ["2.35", "2.305", "2.4"], ["0.6", "0.606", "0.66"]]:
    asc = sorted(ds, key=Decimal)
    asc_s = " < ".join(asc)
    wrong = []
    for perm in itertools.permutations(ds):
        s = " < ".join(perm)
        if s != asc_s and s not in wrong:
            wrong.append(s)
    add(rows, f"Arrange the decimals {', '.join(ds)} in ascending order.",
        f"{', '.join(A(d) for d in ds)} দশমিক সংখ্যাসমূহ আৰোহী ক্ৰমত সজোৱা।",
        asc_s, wrong[:3],
        f"Comparing place by place: {asc_s}.",
        f"স্থান অনুসৰি তুলনা কৰিলে: {asc_s}।",
        ("order_dec", [ds]))

# 16. Fraction between two fractions ----------------------------------------
for (a, b), (c, d), cand in [((2, 3), (3, 4), (5, 7)), ((3, 5), (2, 3), (5, 8)),
                             ((5, 8), (3, 4), (11, 16)), ((4, 7), (2, 3), (13, 21)),
                             ((7, 10), (3, 4), (5, 7)), ((8, 15), (3, 5), (5, 9))]:
    cn, cd = cand
    lo, hi = sorted([Fraction(a, b), Fraction(c, d)])
    mid = Fraction(cn, cd)
    assert lo < mid < hi, (a, b, c, d, cand)
    dl = lo * Fraction(1, 2)
    dh = hi + Fraction(1, 10)
    ds = [f"{dl.numerator}/{dl.denominator}", f"{dh.numerator}/{dh.denominator}",
          f"{lo.numerator}/{lo.denominator}"]
    add(rows, f"Which of the following fractions lies between {a}/{b} and {c}/{d}?",
        f"তলৰ কোনটো ভগ্নাংশ {A(a)}/{A(b)} আৰু {A(c)}/{A(d)} ৰ মাজত অৱস্থিত?",
        f"{cn}/{cd}", ds,
        f"{cn}/{cd} = {float(mid):.4f}, which lies between {float(lo):.4f} and {float(hi):.4f}.",
        f"{A(cn)}/{A(cd)} = {float(mid):.4f}, যি {float(lo):.4f} আৰু {float(hi):.4f} ৰ মাজত আছে।",
        ("between", [a, b, c, d, cn, cd]))

# 17. Expression with fractions ---------------------------------------------
for a, b, c, d, e, f in [(3, 4, 5, 6, 8, 19), (2, 3, 4, 5, 9, 11),
                          (5, 6, 7, 9, 12, 29), (7, 8, 5, 12, 18, 31),
                          (4, 5, 3, 7, 14, 43), (9, 10, 2, 3, 20, 47)]:
    s = (Fraction(a, b) + Fraction(c, d)) * Fraction(e, f)
    v = f"{s.numerator}/{s.denominator}" if s.denominator != 1 else str(s.numerator)
    add(rows, f"Simplify: ({a}/{b} + {c}/{d}) x {e}/{f}.",
        f"সৰল কৰা: ({A(a)}/{A(b)} + {A(c)}/{A(d)}) x {A(e)}/{A(f)}।",
        v, [frac(a + c, b + d), f"{(s*2).numerator}/{(s*2).denominator}", f"{(s+1).numerator}/{(s+1).denominator}", "1"],
        f"The bracket is {Fraction(a,b)+Fraction(c,d)}, and multiplying by {e}/{f} gives {v}.",
        f"বন্ধনীত {Fraction(a,b)+Fraction(c,d)} পোৱা যায়, {A(e)}/{A(f)} ৰে গুণিলে {v}।",
        ("expr_add_mul", [a, b, c, d, e, f]))

# 18. Fraction of the remainder ---------------------------------------------
for a, b, c, d in [(2, 5, 1, 3), (3, 7, 1, 2), (1, 4, 2, 3), (2, 3, 1, 4),
                   (3, 8, 2, 5), (4, 9, 1, 3)]:
    left = (1 - Fraction(a, b)) * (1 - Fraction(c, d))
    v = f"{left.numerator}/{left.denominator}"
    add(rows, f"A man spends {a}/{b} of his money and then {c}/{d} of the remainder. What fraction of the original money is left?",
        f"এজন মানুহে তেওঁৰ ধনৰ {A(a)}/{A(b)} খৰচ কৰি তাৰ পিছত বাকী থকা ধনৰ {A(c)}/{A(d)} খৰচ কৰে। মূল ধনৰ কিমান অংশ বাকী থাকিল?",
        v, [str(Fraction(a, b) * Fraction(c, d)), f"1/{b*d}", f"{Fraction(a, b).numerator}/{Fraction(a, b).denominator}", f"{(left+Fraction(1,10)).numerator}/{(left+Fraction(1,10)).denominator}"],
        f"Remainder after the first spend = {1-Fraction(a,b)}; after spending {c}/{d} of it, left = {1-Fraction(a,b)} x {1-Fraction(c,d)} = {v}.",
        f"প্ৰথম খৰচৰ পিছত বাকী = {A(1-Fraction(a,b))}; তাৰ {A(c)}/{A(d)} খৰচ কৰাৰ পিছত বাকী = {v}।",
        ("remaining", [a, b, c, d]))

# 19. Reciprocal of a mixed number ------------------------------------------
for w, n, d in [(2, 3, 5), (3, 2, 7), (4, 5, 9), (5, 1, 6), (2, 7, 8), (6, 3, 11)]:
    f = Fraction(w * d + n, d)
    r = 1 / f
    v = f"{r.numerator}/{r.denominator}"
    add(rows, f"What is the reciprocal of the mixed number {w} {n}/{d}?",
        f"মিশ্ৰ সংখ্যা {A(w)} {A(n)}/{A(d)} ৰ প্ৰতিক্ৰম কিমান?",
        v, [f"{f.numerator}/{f.denominator}", f"{d+1}/{w*d+n}", f"{r.numerator+1}/{r.denominator}", f"{w}/{n}"],
        f"{w} {n}/{d} = {f.numerator}/{f.denominator}, so its reciprocal is {v}.",
        f"{A(w)} {A(n)}/{A(d)} = {A(f.numerator)}/{A(f.denominator)}, সেয়ে প্ৰতিক্ৰম {v}।",
        ("reciprocal", [w, n, d]))

# 20. Compare decimals -------------------------------------------------------
for x, y in [("0.7", "0.68"), ("0.45", "0.5"), ("1.09", "1.1"), ("2.3", "2.29"), ("0.303", "0.33"), ("3.07", "3.7")]:
    sym = ">" if Decimal(x) > Decimal(y) else ("<" if Decimal(x) < Decimal(y) else "=")
    add(rows, f"Compare the decimals {x} and {y}. Which relation is correct?",
        f"{A(x)} আৰু {A(y)} দশমিক দুটা তুলনা কৰা। কোনটো সম্পৰ্ক শুদ্ধ?",
        f"{x} {sym} {y}",
        [f"{x} {'<' if sym != '<' else '>'} {y}", f"{x} = {y}", f"{y} {sym} {x}"],
        f"Writing both with the same number of decimal places, {x} {sym} {y}.",
        f"দুয়োটাক একে দশমিক স্থানলৈ লিখিলে {A(x)} {sym} {A(y)}।",
        ("dec_cmp", [x, y]))

write_bank("fractions-decimals", rows)
