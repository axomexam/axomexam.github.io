#!/usr/bin/env python3
"""Generate the four Assam Police Combo verbal-reasoning banks.

Each leaf has 100 bilingual items and ten subtypes, ten items per subtype:
number & alphabet series, coding-decoding, analogy, classification.
Answers for series and coding are computed; word relations are curated and
checked by tools/verify-combo-verbal-4.py.
"""

import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from combo_verbal_bank import add, as_num, code_opt, num_opt, word_opt, write_bank
from combo_verbal_classification import gen_classification

AS_DIGITS = str.maketrans("0123456789", "০১২৩৪৫৬৭৮৯")


def a(x):
    return str(x).translate(AS_DIGITS)


def letters(seq):
    return ", ".join(seq)


# ---------------------------------------------------------------------------
# Number & alphabet series
# ---------------------------------------------------------------------------

def numeric_wrongs(answer, step):
    step = max(1, int(step))
    cands = [answer - 1, answer + 1, answer - step, answer + step,
             answer - 2, answer + 2, answer + 2 * step, answer - 2 * step]
    out = []
    for c in cands:
        if c > 0 and c != answer and c not in out:
            out.append(c)
        if len(out) == 3:
            break
    while len(out) < 3:
        for c in range(1, answer + 10):
            if c != answer and c not in out:
                out.append(c)
                break
    return [num_opt(c) for c in out]


def letter_wrongs(answer, offsets=(-1, 1, 2)):
    out = []
    for off in offsets:
        c = chr(ord("A") + (ord(answer) - 65 + off) % 26)
        if c != answer and c not in out:
            out.append(c)
    for off in (-2, 3, -3, 4):
        if len(out) == 3:
            break
        c = chr(ord("A") + (ord(answer) - 65 + off) % 26)
        if c != answer and c not in out:
            out.append(c)
    return [code_opt(c) for c in out]


def gen_series():
    rows = []

    ap = [
        ([9, 15, 21, 27, 33], 6),
        ([95, 88, 81, 74, 67], -7),
        ([3, 11, 19, 27, 35], 8),
        ([14, 23, 32, 41, 50], 9),
        ([105, 96, 87, 78, 69], -9),
        ([8, 15, 22, 29, 36], 7),
        ([21, 28, 35, 42, 49], 7),
        ([64, 58, 52, 46, 40], -6),
        ([6, 17, 28, 39, 50], 11),
        ([130, 119, 108, 97, 86], -11),
    ]
    for seq, d in ap:
        ans = seq[-1] + d
        word = "increases" if d > 0 else "decreases"
        word_as = "বাঢ়ে" if d > 0 else "কমে"
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, abs(d)),
            f"The series {word} by {abs(d)} each time, so {seq[-1]} {'+' if d > 0 else '-'} {abs(d)} = {ans}.",
            f"শৃংখলাটো প্ৰতিবাৰ {a(abs(d))} ৰে {word_as}, সেয়ে {a(seq[-1])} {'+' if d > 0 else '-'} {a(abs(d))} = {a(ans)}।",
            ("series_ap", {"seq": seq, "d": d}),
        )

    diff2 = [
        [2, 5, 10, 17, 26],
        [3, 6, 11, 18, 27],
        [6, 9, 14, 21, 30],
        [5, 8, 13, 20, 29],
        [10, 13, 18, 25, 34],
        [2, 4, 10, 20, 34],
        [3, 5, 11, 21, 35],
        [5, 7, 13, 23, 37],
        [1, 3, 9, 19, 33],
        [4, 6, 12, 22, 36],
    ]
    for seq in diff2:
        diffs = [seq[i + 1] - seq[i] for i in range(len(seq) - 1)]
        next_diff = diffs[-1] + (diffs[-1] - diffs[-2])
        ans = seq[-1] + next_diff
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, max(2, next_diff - 1)),
            f"The differences are {', '.join(map(str, diffs))}; the next difference is {next_diff}, so {seq[-1]} + {next_diff} = {ans}.",
            f"পাৰ্থক্যসমূহ {', '.join(a(x) for x in diffs)}; পৰৱৰ্তী পাৰ্থক্য {a(next_diff)}, সেয়ে {a(seq[-1])} + {a(next_diff)} = {a(ans)}।",
            ("series_diff2", {"seq": seq}),
        )

    gp = [
        ([3, 6, 12, 24, 48], 2),
        ([2, 6, 18, 54, 162], 3),
        ([5, 10, 20, 40, 80], 2),
        ([4, 12, 36, 108, 324], 3),
        ([7, 14, 28, 56, 112], 2),
        ([9, 27, 81, 243, 729], 3),
        ([2, 8, 32, 128, 512], 4),
        ([6, 12, 24, 48, 96], 2),
        ([8, 24, 72, 216, 648], 3),
        ([10, 20, 40, 80, 160], 2),
    ]
    for seq, r in gp:
        ans = seq[-1] * r
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, max(2, seq[-1] // 3)),
            f"Each term is multiplied by {r}: {seq[-1]} x {r} = {ans}.",
            f"প্ৰতিটো পদ {a(r)} ৰে পূৰণ কৰা হয়: {a(seq[-1])} x {a(r)} = {a(ans)}।",
            ("series_gp", {"seq": seq, "r": r}),
        )

    alt = [
        [4, 9, 7, 12, 10, 15],
        [2, 5, 4, 7, 6, 9],
        [10, 20, 13, 23, 16, 26],
        [3, 7, 6, 10, 9, 13],
        [12, 18, 15, 21, 18, 24],
        [5, 11, 8, 14, 11, 17],
        [20, 25, 18, 23, 16, 21],
        [7, 14, 10, 17, 13, 20],
        [9, 15, 12, 18, 15, 21],
        [11, 17, 14, 20, 17, 23],
    ]
    for seq in alt:
        step = seq[2] - seq[0]
        ans = seq[-2] + step
        direction = "increase" if step > 0 else "decrease"
        direction_as = "বাঢ়ে" if step > 0 else "কমে"
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, abs(step)),
            f"There are two alternating series. The odd-position terms {seq[0]}, {seq[2]}, {seq[4]} {direction} by {abs(step)}, so the next odd-position term is {ans}.",
            f"দুটা পৰ্যায়ক্ৰমে শৃংখলা গঠন কৰিছে। অযুগ্ম স্থানৰ পদ {a(seq[0])}, {a(seq[2])}, {a(seq[4])} প্ৰতিবাৰ {a(abs(step))} ৰে {direction_as}, সেয়ে পৰৱৰ্তী অযুগ্ম স্থানৰ পদ {a(ans)}।",
            ("series_alt", {"seq": seq}),
        )

    squares = [
        [1, 4, 9, 16, 25],
        [4, 9, 16, 25, 36],
        [9, 16, 25, 36, 49],
        [16, 25, 36, 49, 64],
    ]
    for seq in squares:
        start = int(round(seq[0] ** 0.5))
        n = int(round(seq[-1] ** 0.5)) + 1
        ans = n * n
        terms = ", ".join(f"{start + i}^2" for i in range(5))
        terms_as = ", ".join(f"{a(start + i)}^২" for i in range(5))
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, max(2, n)),
            f"These are {terms} in order; the next is {n}^2 = {ans}.",
            f"এইবোৰ ক্ৰমে {terms_as}; পৰৱৰ্তীটো {a(n)}^২ = {a(ans)}।",
            ("series_square", {"n": n}),
        )

    cubes = [
        [1, 8, 27, 64, 125],
        [8, 27, 64, 125, 216],
        [27, 64, 125, 216, 343],
    ]
    for seq in cubes:
        start = int(round(seq[0] ** (1 / 3)))
        n = int(round(seq[-1] ** (1 / 3))) + 1
        ans = n ** 3
        terms = ", ".join(f"{start + i}^3" for i in range(5))
        terms_as = ", ".join(f"{a(start + i)}^৩" for i in range(5))
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, max(2, n * n)),
            f"These are {terms} in order; the next is {n}^3 = {ans}.",
            f"এইবোৰ ক্ৰমে {terms_as}; পৰৱৰ্তীটো {a(n)}^৩ = {a(ans)}।",
            ("series_cube", {"n": n}),
        )

    n3plus = [2, 9, 28, 65, 126]
    n3minus = [0, 7, 26, 63, 124]
    n2plus = [4, 7, 12, 19, 28]
    for seq, delta, label in [
        (n3plus, 1, "n^3 + 1"),
        (n3minus, -1, "n^3 - 1"),
        (n2plus, 3, "n^2 + 3"),
    ]:
        d1 = seq[-1] - seq[-2]
        d2 = d1 - (seq[-2] - seq[-3])
        d3 = d2 - ((seq[-2] - seq[-3]) - (seq[-3] - seq[-4]))
        next_d2 = d2 + d3
        next_d1 = d1 + next_d2
        ans = seq[-1] + next_d1
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, max(2, next_d1 - 1)),
            f"The terms follow {label}: the next value is {ans}.",
            f"পদবোৰ {label} ধৰণ অনুসৰি আছে: পৰৱৰ্তী মান {a(ans)}।",
            ("series_formula", {"seq": seq, "delta": delta, "power": 3 if "3" in label else 2}),
        )

    primes = [
        [2, 3, 5, 7, 11],
        [3, 5, 7, 11, 13],
        [5, 7, 11, 13, 17],
        [7, 11, 13, 17, 19],
        [11, 13, 17, 19, 23],
        [13, 17, 19, 23, 29],
        [17, 19, 23, 29, 31],
        [19, 23, 29, 31, 37],
        [23, 29, 31, 37, 41],
        [29, 31, 37, 41, 43],
    ]
    for seq in primes:
        ans = next_prime(seq[-1])
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, 2),
            f"These are consecutive prime numbers; the next prime after {seq[-1]} is {ans}.",
            f"এইবোৰ ক্ৰমিক মৌলিক সংখ্যা; {a(seq[-1])} ৰ পিছৰ মৌলিক সংখ্যা {a(ans)}।",
            ("series_prime", {"last": seq[-1]}),
        )

    mult = [
        ([3, 7, 15, 31, 63], 2, 1),
        ([2, 5, 11, 23, 47], 2, 1),
        ([4, 9, 19, 39, 79], 2, 1),
        ([5, 11, 23, 47, 95], 2, 1),
        ([6, 13, 27, 55, 111], 2, 1),
        ([3, 10, 31, 94, 283], 3, 1),
        ([2, 7, 22, 67, 202], 3, 1),
        ([4, 13, 40, 121, 364], 3, 1),
        ([5, 16, 49, 148, 445], 3, 1),
        ([7, 15, 31, 63, 127], 2, 1),
    ]
    for seq, m, c in mult:
        ans = seq[-1] * m + c
        add(
            rows,
            f"Find the next term: {', '.join(map(str, seq))}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(a(x) for x in seq)}, ?",
            num_opt(ans),
            numeric_wrongs(ans, max(2, seq[-1] // 2)),
            f"Each term is multiplied by {m} and then {c} is added: {seq[-1]} x {m} + {c} = {ans}.",
            f"প্ৰতিটো পদ {a(m)} ৰে পূৰণ কৰি {a(c)} যোগ কৰা হয়: {a(seq[-1])} x {a(m)} + {a(c)} = {a(ans)}।",
            ("series_mult", {"seq": seq, "m": m, "c": c}),
        )

    fwd = [
        ("D", "F", "H", "J", 2),
        ("F", "H", "J", "L", 2),
        ("C", "E", "G", "I", 2),
        ("G", "J", "M", "P", 3),
        ("I", "L", "O", "R", 3),
        ("H", "K", "N", "Q", 3),
        ("D", "G", "J", "M", 3),
        ("E", "H", "K", "N", 3),
        ("F", "I", "L", "O", 3),
        ("A", "E", "I", "M", 4),
    ]
    for seq in fwd:
        ans = shift_letter(seq[3], seq[4])
        add(
            rows,
            f"Find the next letter: {', '.join(seq[:4])}, ?",
            f"পৰৱৰ্তী আখৰ নিৰ্ণয় কৰা: {', '.join(seq[:4])}, ?",
            code_opt(ans),
            letter_wrongs(ans),
            f"The letters move {seq[4]} steps forward: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, so the next is {ans}.",
            f"আখৰবোৰ {a(seq[4])} ধাপ আগুৱায়: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, সেয়ে পৰৱৰ্তীটো {ans}।",
            ("series_alpha", {"seq": list(seq[:4]), "step": seq[4]}),
        )

    bwd = [
        ("Y", "W", "U", "S", -2),
        ("Y", "V", "S", "P", -3),
        ("Z", "W", "T", "Q", -3),
        ("X", "U", "R", "O", -3),
        ("W", "T", "Q", "N", -3),
        ("V", "S", "P", "M", -3),
        ("U", "R", "O", "L", -3),
        ("T", "Q", "N", "K", -3),
        ("S", "P", "M", "J", -3),
        ("R", "O", "L", "I", -3),
    ]
    for seq in bwd:
        ans = shift_letter(seq[3], seq[4])
        add(
            rows,
            f"Find the next letter: {', '.join(seq[:4])}, ?",
            f"পৰৱৰ্তী আখৰ নিৰ্ণয় কৰা: {', '.join(seq[:4])}, ?",
            code_opt(ans),
            letter_wrongs(ans),
            f"The letters move {abs(seq[4])} steps backward: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, so the next is {ans}.",
            f"আখৰবোৰ {a(abs(seq[4]))} ধাপ পিছুৱায়: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, সেয়ে পৰৱৰ্তীটো {ans}।",
            ("series_alpha", {"seq": list(seq[:4]), "step": seq[4]}),
        )

    mixed = [
        ("C2", "E4", "G6", "I8", "K10"),
        ("E2", "G4", "I6", "K8", "M10"),
        ("D3", "F5", "H7", "J9", "L11"),
        ("C1", "F2", "I3", "L4", "O5"),
        ("D4", "G6", "J8", "M10", "P12"),
        ("E1", "H3", "K5", "N7", "Q9"),
        ("F2", "I5", "L8", "O11", "R14"),
        ("B3", "E6", "H9", "K12", "N15"),
        ("A5", "D8", "G11", "J14", "M17"),
        ("Z1", "X3", "V5", "T7", "R9"),
    ]
    for seq in mixed:
        ans = seq[4]
        letter, num = ans[0], int(ans[1:])
        wrongs = []
        for cand in [f"{letter}{num + 1}", f"{letter}{num - 1}",
                     f"{shift_letter(letter, 1)}{num}", f"{shift_letter(letter, -1)}{num}"]:
            if cand != ans and cand not in wrongs:
                wrongs.append(cand)
        lstep = ord(seq[1][0]) - ord(seq[0][0])
        nstep = int(seq[1][1:]) - int(seq[0][1:])
        direction = "forward" if lstep > 0 else "backward"
        as_direction = "আগুৱায়" if lstep > 0 else "পিছুৱায়"
        step_word = "step" if abs(lstep) == 1 else "steps"
        add(
            rows,
            f"Find the next term: {', '.join(seq[:4])}, ?",
            f"পৰৱৰ্তী পদ নিৰ্ণয় কৰা: {', '.join(seq[:4])}, ?",
            code_opt(ans),
            [code_opt(x) for x in wrongs[:3]],
            f"The letter moves {abs(lstep)} {step_word} {direction} and the number increases by {nstep}: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, so the next term is {ans}.",
            f"আখৰ {a(abs(lstep))} ধাপ {as_direction} আৰু সংখ্যা {a(nstep)} বাঢ়ে: {seq[0]}, {seq[1]}, {seq[2]}, {seq[3]}, সেয়ে পৰৱৰ্তী পদ {ans}।",
            ("series_mixed", {"seq": list(seq[:4]), "answer": ans}),
        )

    return rows


def shift_letter(ch, k):
    return chr(ord("A") + (ord(ch) - 65 + k) % 26)


def next_prime(n):
    def is_prime(x):
        if x < 2:
            return False
        if x % 2 == 0:
            return x == 2
        d = 3
        while d * d <= x:
            if x % d == 0:
                return False
            d += 2
        return True

    n += 1
    while not is_prime(n):
        n += 1
    return n


# ---------------------------------------------------------------------------
# Coding-decoding
# ---------------------------------------------------------------------------

def shift_word(word, k):
    return "".join(shift_letter(ch, k) for ch in word)


def atbash_word(word):
    return "".join(chr(ord("A") + (25 - (ord(ch) - 65))) for ch in word)


def letter_code_wrongs(code):
    out = []
    for i, ch in enumerate(code):
        for off in (1, -1, 2, -2, 3):
            cand = code[:i] + shift_letter(ch, off) + code[i + 1:]
            if cand != code and cand not in out:
                out.append(cand)
            if len(out) == 3:
                return out
    return out


def position_code(word):
    return "-".join(str(ord(ch) - 64) for ch in word)


def position_code_wrongs(code):
    parts = code.split("-")
    out = []
    for i in range(len(parts)):
        for delta in (1, -1, 2):
            new = parts[:]
            new[i] = str(int(new[i]) + delta)
            cand = "-".join(new)
            if cand != code and cand not in out:
                out.append(cand)
            if len(out) == 3:
                return out
    return out


def symbol_code(word):
    mapping = {"A": "@", "E": "#", "I": "$", "O": "%", "U": "&"}
    return "".join(mapping.get(ch, ch) for ch in word)


def symbol_wrongs(code):
    symbols = "@#$%&"
    out = []
    for i, ch in enumerate(code):
        if ch in symbols:
            for sym in symbols:
                cand = code[:i] + sym + code[i + 1:]
                if cand != code and cand not in out:
                    out.append(cand)
                if len(out) == 3:
                    return out
    return out


def position_shift_word(word):
    return "".join(shift_letter(ch, i + 1) for i, ch in enumerate(word))


def decode_positions(code):
    return "".join(chr(int(x) + 64) for x in code.split("-"))


def gen_coding():
    rows = []

    shift1 = [
        ("FISH", "STAR"), ("PEN", "BOOK"), ("TRAIN", "PLANE"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in shift1:
        code = shift_word(example, 1)
        ans = shift_word(target, 1)
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in letter_code_wrongs(ans)],
            f"Each letter moves one step forward: {example} -> {code}. Applying the same rule, {target} -> {ans}.",
            f"প্ৰতিটো আখৰ এক ধাপ আগুৱায়: {example} -> {code}। একে নিয়ম প্ৰয়োগ কৰি {target} -> {ans}।",
            ("coding_shift", {"word": target, "k": 1}),
        )

    atbash = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in atbash:
        code = atbash_word(example)
        ans = atbash_word(target)
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in letter_code_wrongs(ans)],
            f"Each letter is replaced by its mirror letter in the alphabet (A<->Z, B<->Y): {example} -> {code}; so {target} -> {ans}.",
            f"প্ৰতিটো আখৰ বৰ্ণমালাৰ বিপৰীত আখৰেৰে সলনি হয় (A<->Z, B<->Y): {example} -> {code}; সেয়ে {target} -> {ans}।",
            ("coding_atbash", {"word": target}),
        )

    reverse = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in reverse:
        code = example[::-1]
        ans = target[::-1]
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in letter_code_wrongs(ans)],
            f"The letters are written in reverse order: {example} -> {code}; so {target} -> {ans}.",
            f"আখৰবোৰ ওলোটা ক্ৰমত লিখা হয়: {example} -> {code}; সেয়ে {target} -> {ans}।",
            ("coding_reverse", {"word": target}),
        )

    firstlast = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in firstlast:
        code = example[0] + example[-1]
        ans = target[0] + target[-1]
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in letter_code_wrongs(ans)],
            f"The code uses the first and last letters: {example} -> {code}; so {target} -> {ans}.",
            f"ক'ডত প্ৰথম আৰু শেষ আখৰ লোৱা হয়: {example} -> {code}; সেয়ে {target} -> {ans}।",
            ("coding_firstlast", {"word": target}),
        )

    sums = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in sums:
        code = sum(ord(ch) - 64 for ch in example)
        ans = sum(ord(ch) - 64 for ch in target)
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            num_opt(ans),
            numeric_wrongs(ans, 2),
            f"Add the letter positions: {example} = {' + '.join(str(ord(ch) - 64) for ch in example)} = {code}; so {target} = {' + '.join(str(ord(ch) - 64) for ch in target)} = {ans}.",
            f"আখৰৰ স্থান যোগ কৰা হয়: {example} = {' + '.join(a(ord(ch) - 64) for ch in example)} = {a(code)}; সেয়ে {target} = {' + '.join(a(ord(ch) - 64) for ch in target)} = {a(ans)}।",
            ("coding_sum", {"word": target}),
        )

    poscode = [
        ("FISH", "STAR"), ("PEN", "BOOK"), ("CHENNAI", "MUMBAI"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in poscode:
        code = position_code(example)
        ans = position_code(target)
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in position_code_wrongs(ans)],
            f"Write each letter's position: {example} = {code}; so {target} = {ans}.",
            f"প্ৰতিটো আখৰৰ স্থান লিখা হয়: {example} = {code}; সেয়ে {target} = {ans}।",
            ("coding_position", {"word": target}),
        )

    symbols = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in symbols:
        code = symbol_code(example)
        ans = symbol_code(target)
        add(
            rows,
            f"In a code, A=@, E=#, I=$, O=%, U=&. How is {target} written?",
            f"এটা সংকেতত A=@, E=#, I=$, O=%, U=&। তেন্তে {target} ক কেনেকৈ লিখা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in symbol_wrongs(ans)],
            f"Replace each vowel using the mapping: {target} -> {ans}.",
            f"মানচিত্ৰ অনুসৰি স্বৰবোৰ সলনি কৰা হয়: {target} -> {ans}।",
            ("coding_symbol", {"word": target}),
        )

    sentences = [
        ("pen", "ink", "book", "ta", "na", "ja"),
        ("red", "blue", "green", "ka", "pa", "ra"),
        ("sun", "moon", "star", "mi", "tu", "la"),
        ("cat", "dog", "cow", "bo", "ni", "sa"),
        ("tree", "leaf", "root", "gu", "di", "ma"),
        ("car", "bus", "train", "ri", "po", "ke"),
        ("gold", "silver", "bronze", "zo", "vi", "nu"),
        ("north", "south", "east", "ja", "wa", "qi"),
        ("doctor", "nurse", "patient", "le", "fu", "ho"),
        ("rice", "wheat", "maize", "se", "ta", "be"),
    ]
    for w1, w2, w3, t1, t2, t3 in sentences:
        ans = t1
        wrongs = [t2, t3, "zi"]
        add(
            rows,
            f"In a certain code, '{w1} {w2}' is written as '{t1} {t2}' and '{w2} {w3}' as '{t2} {t3}'. How is '{w1}' written?",
            f"এটা সংকেতত '{w1} {w2}' ক '{t1} {t2}' আৰু '{w2} {w3}' ক '{t2} {t3}' বুলি লিখা হয়। '{w1}' ক কেনেকৈ লিখা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in wrongs],
            f"The common word '{w2}' has code '{t2}', so the remaining word '{w1}' has code '{t1}'.",
            f"সাধাৰণ শব্দ '{w2}' ৰ সংকেত '{t2}', সেয়ে বাকী শব্দ '{w1}' ৰ সংকেত '{t1}'।",
            ("coding_sentence", {"w1": w1, "w2": w2, "t1": t1, "t2": t2}),
        )

    number_to_letter = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in number_to_letter:
        code = position_code(example)
        ans_code = position_code(target)
        ans = target
        add(
            rows,
            f"If {code} is coded as {example}, what does {ans_code} mean?",
            f"যদি {code} ক {example} হিচাপে সংকেতিত কৰা হয়, তেন্তে {ans_code} ৰ অৰ্থ কি?",
            word_opt(ans, ans),
            [word_opt(x, x) for x in letter_code_wrongs(ans)],
            f"Each number gives a letter position: {ans_code} -> {ans}.",
            f"প্ৰতিটো সংখ্যাই আখৰৰ স্থান দিয়ে: {ans_code} -> {ans}।",
            ("coding_number_to_letter", {"word": target}),
        )

    position_shift = [
        ("CAT", "DOG"), ("PEN", "BOOK"), ("FISH", "STAR"), ("MOON", "PAGE"),
        ("LION", "TIGER"), ("ROAD", "SWAN"), ("BLUE", "PINK"), ("GIRL", "BOY"),
        ("MAN", "CAN"), ("INK", "BOX"),
    ]
    for example, target in position_shift:
        code = position_shift_word(example)
        ans = position_shift_word(target)
        add(
            rows,
            f"If {example} is coded as {code}, how is {target} coded?",
            f"যদি {example} ক {code} হিচাপে সংকেতিত কৰা হয়, তেন্তে {target} ক কেনেকৈ সংকেতিত কৰা হ'ব?",
            code_opt(ans),
            [code_opt(x) for x in letter_code_wrongs(ans)],
            f"The first letter moves +1, the second +2, the third +3, and so on: {example} -> {code}; so {target} -> {ans}.",
            f"প্ৰথম আখৰ +১, দ্বিতীয় +২, তৃতীয় +৩, এইদৰে আগুৱায়: {example} -> {code}; সেয়ে {target} -> {ans}।",
            ("coding_position_shift", {"word": target}),
        )

    return rows


# ---------------------------------------------------------------------------
# Analogy
# ---------------------------------------------------------------------------

def add_analogy(rows, kind, a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
                exp_en, exp_as, **args):
    add(
        rows,
        f"Complete the analogy: {a} : {b} :: {c} : ?",
        f"সাদৃশ্যটো সম্পূৰ্ণ কৰা: {a_as} : {b_as} :: {c_as} : ?",
        word_opt(ans, ans_as),
        [word_opt(*w) for w in wrongs],
        exp_en,
        exp_as,
        (f"analogy_{kind}", {"a": a, "b": b, "c": c, "answer": ans, **args}),
    )


def article(word):
    return "an" if word[:1].lower() in "aeiou" else "a"


def use_phrase(word):
    if word in ("scissors", "pliers", "chalk"):
        return word
    return f"{article(word)} {word}"


def gen_analogy():
    rows = []

    synonym = [
        ("happy", "সুখী", "joyful", "আনন্দিত", "quick", "ক্ষিপ্ৰ", "fast", "দ্ৰুত",
         [("slow", "লেহেমীয়া"), ("angry", "খং উঠা"), ("tired", "ভাগৰুৱা")]),
        ("brave", "সাহসী", "courageous", "নিৰ্ভীক", "wise", "জ্ঞানী", "intelligent", "বুদ্ধিমান",
         [("foolish", "মূৰ্খ"), ("young", "ডেকা"), ("strong", "শক্তিশালী")]),
        ("begin", "আৰম্ভ কৰা", "start", "আৰম্ভ", "huge", "বিশাল", "enormous", "অতিশয় ডাঙৰ",
         [("tiny", "অতি সৰু"), ("narrow", "সংকীৰ্ণ"), ("short", "চুটি")]),
        ("calm", "শান্ত", "peaceful", "শান্তিপূৰ্ণ", "sad", "দুখী", "unhappy", "অসুখী",
         [("glad", "আনন্দিত"), ("rich", "ধনী"), ("noisy", "শব্দপূৰ্ণ")]),
        ("rich", "ধনী", "wealthy", "ধনৱান", "small", "সৰু", "tiny", "অতি সৰু",
         [("huge", "বিশাল"), ("tall", "ওখ"), ("wide", "বহল")]),
        ("cold", "ঠাণ্ডা", "chilly", "শীতল", "hot", "গৰম", "warm", "উষ্ণ",
         [("freezing", "হিমশীতল"), ("icy", "বৰফৰ দৰে"), ("snowy", "বৰফপূৰ্ণ")]),
        ("silent", "নীৰৱ", "quiet", "শান্ত", "bright", "উজ্জ্বল", "luminous", "দীপ্তিমান",
         [("dark", "আন্ধাৰ"), ("dull", "ম্লান"), ("dim", "ক্ষীণ")]),
        ("difficult", "কঠিন", "hard", "কষ্টকৰ", "easy", "সহজ", "simple", "সৰল",
         [("complex", "জটিল"), ("tough", "কঠিন"), ("heavy", "গধুৰ")]),
        ("ancient", "প্ৰাচীন", "old", "পুৰণি", "modern", "আধুনিক", "new", "নতুন",
         [("rare", "বিৰল"), ("common", "সাধাৰণ"), ("usual", "স্বাভাৱিক")]),
        ("rapid", "দ্ৰুত", "swift", "ক্ষিপ্ৰ", "angry", "খং উঠা", "furious", "ক্ৰোধিত",
         [("calm", "শান্ত"), ("happy", "সুখী"), ("quiet", "নীৰৱ")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in synonym:
        add_analogy(
            rows, "synonym", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"{b} is a synonym of {a}; {ans} is a synonym of {c}.",
            f"{b_as} শব্দটো {a_as} ৰ সমাৰ্থক; {ans_as} শব্দটো {c_as} ৰ সমাৰ্থক।",
        )

    antonym = [
        ("hot", "গৰম", "cold", "ঠাণ্ডা", "big", "ডাঙৰ", "small", "সৰু",
         [("huge", "বিশাল"), ("tall", "ওখ"), ("wide", "বহল")]),
        ("fast", "দ্ৰুত", "slow", "লেহেমীয়া", "light", "পোহৰ", "dark", "আন্ধাৰ",
         [("bright", "উজ্জ্বল"), ("sunny", "ৰদীয়া"), ("clear", "পৰিষ্কাৰ")]),
        ("love", "প্ৰেম", "hate", "ঘৃণা", "victory", "জয়", "defeat", "পৰাজয়",
         [("win", "জয়"), ("success", "সফলতা"), ("triumph", "বিজয়")]),
        ("ancient", "প্ৰাচীন", "modern", "আধুনিক", "increase", "বৃদ্ধি", "decrease", "হ্ৰাস",
         [("rise", "বৃদ্ধি"), ("grow", "বাঢ়া"), ("expand", "বিস্তাৰ")]),
        ("brave", "সাহসী", "cowardly", "ভীতু", "friend", "বন্ধু", "enemy", "শত্ৰু",
         [("ally", "মিত্ৰ"), ("companion", "সংগী"), ("partner", "অংশীদাৰ")]),
        ("rich", "ধনী", "poor", "দৰিদ্ৰ", "strong", "শক্তিশালী", "weak", "দুৰ্বল",
         [("powerful", "শক্তিশালী"), ("mighty", "মহৎ"), ("sturdy", "দৃঢ়")]),
        ("tall", "ওখ", "short", "চুটি", "wide", "বহল", "narrow", "সংকীৰ্ণ",
         [("broad", "বহল"), ("long", "দীঘল"), ("deep", "গভীৰ")]),
        ("early", "সোনকালে", "late", "দেৰিকৈ", "begin", "আৰম্ভ কৰা", "end", "শেষ কৰা",
         [("start", "আৰম্ভ কৰা"), ("open", "খোলা"), ("close", "বন্ধ কৰা")]),
        ("happy", "সুখী", "sad", "দুখী", "clean", "পৰিষ্কাৰ", "dirty", "লেতেৰা",
         [("neat", "পৰিপাটি"), ("pure", "শুদ্ধ"), ("fresh", "সতেজ")]),
        ("wise", "জ্ঞানী", "foolish", "মূৰ্খ", "polite", "নম্ৰ", "rude", "অভদ্ৰ",
         [("kind", "দয়ালু"), ("gentle", "কোমল"), ("courteous", "নম্ৰ")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in antonym:
        add_analogy(
            rows, "antonym", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"{b} is the opposite of {a}; {ans} is the opposite of {c}.",
            f"{b_as} শব্দটো {a_as} ৰ বিপৰীত; {ans_as} শব্দটো {c_as} ৰ বিপৰীত।",
        )

    partwhole = [
        ("wheel", "চকা", "car", "গাড়ী", "page", "পৃষ্ঠা", "book", "কিতাপ",
         [("pen", "কলম"), ("paper", "কাগজ"), ("library", "পুথিভঁৰাল")]),
        ("petal", "পাহি", "flower", "ফুল", "finger", "আঙুলি", "hand", "হাত",
         [("nail", "নখ"), ("palm", "হাতৰ তলুৱা"), ("arm", "বাহু")]),
        ("leaf", "পাত", "tree", "গছ", "room", "কোঠা", "house", "ঘৰ",
         [("door", "দুৱাৰ"), ("wall", "বেৰ"), ("city", "চহৰ")]),
        ("toe", "ভৰিৰ আঙুলি", "foot", "ভৰি", "branch", "ডাল", "tree", "গছ",
         [("leaf", "পাত"), ("root", "শিপা"), ("wood", "কাঠ")]),
        ("handle", "হাতল", "door", "দুৱাৰ", "key", "কী", "keyboard", "কীবোৰ্ড",
         [("screen", "পৰ্দা"), ("mouse", "মাউছ"), ("cable", "তাঁৰ")]),
        ("chapter", "অধ্যায়", "book", "কিতাপ", "scene", "দৃশ্য", "play", "নাটক",
         [("actor", "অভিনেতা"), ("stage", "মঞ্চ"), ("ticket", "টিকট")]),
        ("brick", "ইটা", "wall", "বেৰ", "word", "শব্দ", "sentence", "বাক্য",
         [("letter", "আখৰ"), ("page", "পৃষ্ঠা"), ("book", "কিতাপ")]),
        ("drop", "টোপাল", "rain", "বৰষুণ", "grain", "দানা", "sand", "বালি",
         [("desert", "মৰুভূমি"), ("beach", "সাগৰতীৰ"), ("dust", "ধূলি")]),
        ("member", "সদস্য", "team", "দল", "student", "ছাত্ৰ", "class", "শ্ৰেণী",
         [("school", "বিদ্যালয়"), ("teacher", "শিক্ষক"), ("book", "কিতাপ")]),
        ("soldier", "সৈনিক", "army", "সেনা", "player", "খেলুৱৈ", "team", "দল",
         [("coach", "প্ৰশিক্ষক"), ("field", "খেলপথাৰ"), ("ball", "বল")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in partwhole:
        if a == "drop":
            exp_en = "A drop is a small unit of rain; a grain is a small unit of sand."
            exp_as = "টোপাল বৰষুণৰ এটা সৰু একক; দানা বালিৰ এটা সৰু একক।"
        else:
            exp_en = (f"{article(a).capitalize()} {a} is a part of {article(b)} {b}; "
                      f"{article(c).capitalize()} {c} is a part of {article(ans)} {ans}.")
            exp_as = (f"{a_as} হৈছে {b_as} ৰ এটা অংশ; "
                      f"{c_as} হৈছে {ans_as} ৰ এটা অংশ।")
        add_analogy(
            rows, "partwhole", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            exp_en, exp_as,
        )

    worker = [
        ("carpenter", "কাঠমিস্ত্ৰী", "saw", "কৰত", "tailor", "দৰ্জী", "needle", "বেজী",
         [("cloth", "কাপোৰ"), ("thread", "সূতা"), ("button", "বুটাম")]),
        ("farmer", "কৃষক", "plough", "হাল", "painter", "চিত্ৰকৰ", "brush", "ব্ৰাছ",
         [("canvas", "ক্যানভাছ"), ("paint", "ৰং"), ("wall", "বেৰ")]),
        ("surgeon", "শল্য চিকিৎসক", "scalpel", "স্কেলপেল", "gardener", "মালী", "spade", "খননী",
         [("plant", "গছ"), ("soil", "মাটি"), ("water", "পানী")]),
        ("blacksmith", "কামাৰ", "hammer", "হাতুৰী", "chef", "ৰান্ধনি", "knife", "ছুৰী",
         [("food", "খাদ্য"), ("recipe", "ৰেচিপি"), ("apron", "এপ্ৰন")]),
        ("barber", "নাপিত", "scissors", "কেঁচী", "cobbler", "মচী কৰা", "awl", "আউল",
         [("shoe", "জোতা"), ("leather", "চামৰা"), ("thread", "সূতা")]),
        ("doctor", "চিকিৎসক", "stethoscope", "ষ্টেথ'স্কোপ", "teacher", "শিক্ষক", "chalk", "চক",
         [("student", "ছাত্ৰ"), ("book", "কিতাপ"), ("desk", "ডেস্ক")]),
        ("fisherman", "মাছমৰীয়া", "net", "জাল", "soldier", "সৈনিক", "gun", "বন্দুক",
         [("uniform", "ইউনিফৰ্ম"), ("boots", "জোতা"), ("helmet", "হেলমেট")]),
        ("artist", "শিল্পী", "brush", "ব্ৰাছ", "writer", "লেখক", "pen", "কলম",
         [("paper", "কাগজ"), ("book", "কিতাপ"), ("desk", "ডেস্ক")]),
        ("mason", "ৰাজমিস্ত্ৰী", "trowel", "ট্ৰ'ৱেল", "electrician", "বিদ্যুৎকৰ্মী", "pliers", "প্লায়াৰ",
         [("wire", "তাঁৰ"), ("bulb", "বাল্ব"), ("switch", "চুইচ")]),
        ("plumber", "প্লাম্বাৰ", "pipe wrench", "পাইপ ৰেঞ্চ", "mechanic", "মেকানিক", "spanner", "স্পেনাৰ",
         [("car", "গাড়ী"), ("engine", "ইঞ্জিন"), ("oil", "তেল")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in worker:
        add_analogy(
            rows, "worker", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"{article(a).capitalize()} {a} uses {use_phrase(b)}; "
            f"{article(c).capitalize()} {c} uses {use_phrase(ans)}.",
            f"{a_as} এ {b_as} ব্যৱহাৰ কৰে; {c_as} এ {ans_as} ব্যৱহাৰ কৰে।",
        )

    animal = [
        ("cow", "গৰু", "calf", "গৰুৰ পোৱালি", "dog", "কুকুৰ", "puppy", "কুকুৰৰ পোৱালি",
         [("kitten", "মেকুৰীৰ পোৱালি"), ("chick", "চৰাইৰ পোৱালি"), ("foal", "ঘোঁৰাৰ পোৱালি")]),
        ("dog", "কুকুৰ", "puppy", "কুকুৰৰ পোৱালি", "cat", "মেকুৰী", "kitten", "মেকুৰীৰ পোৱালি",
         [("calf", "গৰুৰ পোৱালি"), ("chick", "চৰাইৰ পোৱালি"), ("lamb", "ভেড়াৰ পোৱালি")]),
        ("cat", "মেকুৰী", "kitten", "মেকুৰীৰ পোৱালি", "hen", "কুকুৰা", "chick", "চৰাইৰ পোৱালি",
         [("puppy", "কুকুৰৰ পোৱালি"), ("calf", "গৰুৰ পোৱালি"), ("lamb", "ভেড়াৰ পোৱালি")]),
        ("hen", "কুকুৰা", "chick", "চৰাইৰ পোৱালি", "horse", "ঘোঁৰা", "foal", "ঘোঁৰাৰ পোৱালি",
         [("calf", "গৰুৰ পোৱালি"), ("puppy", "কুকুৰৰ পোৱালি"), ("lamb", "ভেড়াৰ পোৱালি")]),
        ("horse", "ঘোঁৰা", "foal", "ঘোঁৰাৰ পোৱালি", "sheep", "ভেড়া", "lamb", "ভেড়াৰ পোৱালি",
         [("calf", "গৰুৰ পোৱালি"), ("chick", "চৰাইৰ পোৱালি"), ("cub", "পোৱালি")]),
        ("sheep", "ভেড়া", "lamb", "ভেড়াৰ পোৱালি", "goat", "ছাগলী", "kid", "ছাগলীৰ পোৱালি",
         [("foal", "ঘোঁৰাৰ পোৱালি"), ("chick", "চৰাইৰ পোৱালি"), ("cub", "পোৱালি")]),
        ("goat", "ছাগলী", "kid", "ছাগলীৰ পোৱালি", "lion", "সিংহ", "cub", "সিংহৰ পোৱালি",
         [("calf", "গৰুৰ পোৱালি"), ("puppy", "কুকুৰৰ পোৱালি"), ("foal", "ঘোঁৰাৰ পোৱালি")]),
        ("lion", "সিংহ", "cub", "সিংহৰ পোৱালি", "tiger", "বাঘ", "cub", "বাঘৰ পোৱালি",
         [("kitten", "মেকুৰীৰ পোৱালি"), ("puppy", "কুকুৰৰ পোৱালি"), ("chick", "চৰাইৰ পোৱালি")]),
        ("tiger", "বাঘ", "cub", "বাঘৰ পোৱালি", "deer", "হৰিণ", "fawn", "হৰিণৰ পোৱালি",
         [("cub", "বাঘৰ পোৱালি"), ("calf", "গৰুৰ পোৱালি"), ("chick", "চৰাইৰ পোৱালি")]),
        ("deer", "হৰিণ", "fawn", "হৰিণৰ পোৱালি", "cow", "গৰু", "calf", "গৰুৰ পোৱালি",
         [("cub", "বাঘৰ পোৱালি"), ("puppy", "কুকুৰৰ পোৱালি"), ("lamb", "ভেড়াৰ পোৱালি")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in animal:
        add_analogy(
            rows, "animal", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"A {b} is the young of a {a}; a {ans} is the young of a {c}.",
            f"{b_as} হৈছে {a_as} ৰ পোৱালি; {ans_as} হৈছে {c_as} ৰ পোৱালি।",
        )

    rows.extend(gen_analogy_more())
    return rows


def gen_analogy_more():
    rows = []

    male = [
        ("king", "ৰজা", "queen", "ৰাণী", "actor", "অভিনেতা", "actress", "অভিনেত্ৰী",
         [("hero", "নায়ক"), ("director", "পৰিচালক"), ("singer", "গায়ক")]),
        ("actor", "অভিনেতা", "actress", "অভিনেত্ৰী", "lion", "সিংহ", "lioness", "সিংহী",
         [("tiger", "বাঘ"), ("cub", "পোৱালি"), ("leopard", "নাহৰফুটুকী")]),
        ("lion", "সিংহ", "lioness", "সিংহী", "hero", "নায়ক", "heroine", "নায়িকা",
         [("actor", "অভিনেতা"), ("villain", "খলনায়ক"), ("star", "তৰা")]),
        ("hero", "নায়ক", "heroine", "নায়িকা", "waiter", "ৱেইটাৰ", "waitress", "ৱেইট্ৰেছ",
         [("cook", "ৰান্ধনি"), ("manager", "পৰিচালক"), ("guest", "অতিথি")]),
        ("waiter", "ৱেইটাৰ", "waitress", "ৱেইট্ৰেছ", "host", "আয়োজক", "hostess", "আয়োজিকা",
         [("guest", "অতিথি"), ("visitor", "দৰ্শনকাৰী"), ("manager", "পৰিচালক")]),
        ("host", "আয়োজক", "hostess", "আয়োজিকা", "prince", "ৰাজকুমাৰ", "princess", "ৰাজকুমাৰী",
         [("king", "ৰজা"), ("queen", "ৰাণী"), ("duke", "ডিউক")]),
        ("prince", "ৰাজকুমাৰ", "princess", "ৰাজকুমাৰী", "emperor", "সম্ৰাট", "empress", "সম্ৰাজ্ঞী",
         [("king", "ৰজা"), ("queen", "ৰাণী"), ("duke", "ডিউক")]),
        ("emperor", "সম্ৰাট", "empress", "সম্ৰাজ্ঞী", "duke", "ডিউক", "duchess", "ডাচেছ",
         [("count", "কাউণ্ট"), ("earl", "আৰ্ল"), ("baron", "বেৰন")]),
        ("duke", "ডিউক", "duchess", "ডাচেছ", "god", "দেৱতা", "goddess", "দেৱী",
         [("king", "ৰজা"), ("priest", "পুৰোহিত"), ("angel", "স্বৰ্গদূত")]),
        ("god", "দেৱতা", "goddess", "দেৱী", "king", "ৰজা", "queen", "ৰাণী",
         [("prince", "ৰাজকুমাৰ"), ("princess", "ৰাজকুমাৰী"), ("lady", "মহিলা")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in male:
        add_analogy(
            rows, "male", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"{b} is the female counterpart of {a}; {ans} is the female counterpart of {c}.",
            f"{b_as} হৈছে {a_as} ৰ নাৰী সমতুল্য; {ans_as} হৈছে {c_as} ৰ নাৰী সমতুল্য।",
        )

    country = [
        ("India", "ভাৰত", "New Delhi", "নতুন দিল্লী", "Japan", "জাপান", "Tokyo", "টকিঅ'",
         [("Beijing", "বেইজিং"), ("Seoul", "চিউল"), ("Bangkok", "বেংকক")]),
        ("Japan", "জাপান", "Tokyo", "টকিঅ'", "France", "ফ্ৰান্স", "Paris", "পেৰিছ",
         [("London", "লণ্ডন"), ("Berlin", "বাৰ্লিন"), ("Rome", "ৰোম")]),
        ("France", "ফ্ৰান্স", "Paris", "পেৰিছ", "Australia", "অষ্ট্ৰেলিয়া", "Canberra", "কানবেৰা",
         [("Sydney", "চিডনী"), ("Melbourne", "মেলবৰ্ণ"), ("Perth", "পাৰ্থ")]),
        ("Australia", "অষ্ট্ৰেলিয়া", "Canberra", "কানবেৰা", "Canada", "কানাডা", "Ottawa", "অটৱা",
         [("Toronto", "টৰণ্টো"), ("Vancouver", "ভেনকুভাৰ"), ("Montreal", "মণ্ট্ৰিয়েল")]),
        ("Canada", "কানাডা", "Ottawa", "অটৱা", "Brazil", "ব্ৰাজিল", "Brasilia", "ব্ৰাজিলিয়া",
         [("Rio de Janeiro", "ৰিঅ' ডি জেনেৰো"), ("Sao Paulo", "ছাও পাউলো"), ("Salvador", "ছালভাদৰ")]),
        ("Brazil", "ব্ৰাজিল", "Brasilia", "ব্ৰাজিলিয়া", "Egypt", "ইজিপ্ত", "Cairo", "কাইৰো",
         [("Alexandria", "আলেকজেণ্ড্ৰিয়া"), ("Giza", "গিজা"), ("Luxor", "লাক্সৰ")]),
        ("Egypt", "ইজিপ্ত", "Cairo", "কাইৰো", "Kenya", "কেনিয়া", "Nairobi", "নাইৰোবি",
         [("Mombasa", "মম্বাছা"), ("Kisumu", "কিসুমু"), ("Nakuru", "নাকুৰু")]),
        ("Kenya", "কেনিয়া", "Nairobi", "নাইৰোবি", "Nepal", "নেপাল", "Kathmandu", "কাঠমাণ্ডু",
         [("Pokhara", "পোখৰা"), ("Lalitpur", "ললিতপুৰ"), ("Biratnagar", "বিৰাটনগৰ")]),
        ("Nepal", "নেপাল", "Kathmandu", "কাঠমাণ্ডু", "Bhutan", "ভূটান", "Thimphu", "থিম্পু",
         [("Paro", "পাৰো"), ("Punakha", "পুনাখা"), ("Phuentsholing", "ফুয়েনশোলিং")]),
        ("Bhutan", "ভূটান", "Thimphu", "থিম্পু", "India", "ভাৰত", "New Delhi", "নতুন দিল্লী",
         [("Mumbai", "মুম্বাই"), ("Kolkata", "কলকাতা"), ("Chennai", "চেন্নাই")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in country:
        add_analogy(
            rows, "country", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"{b} is the capital of {a}; {ans} is the capital of {c}.",
            f"{b_as} হৈছে {a_as} ৰ ৰাজধানী; {ans_as} হৈছে {c_as} ৰ ৰাজধানী।",
        )

    for a, b, c, ans, op, wrongs in [
        ("2", "8", "3", "27", "cube", [("9", "৯"), ("12", "১২"), ("18", "১৮")]),
        ("3", "9", "4", "16", "square", [("12", "১২"), ("20", "২০"), ("24", "২৪")]),
        ("5", "25", "7", "49", "square", [("35", "৩৫"), ("42", "৪২"), ("56", "৫৬")]),
        ("4", "16", "6", "36", "square", [("24", "২৪"), ("30", "৩০"), ("42", "৪২")]),
        ("2", "4", "5", "25", "square", [("10", "১০"), ("15", "১৫"), ("20", "২০")]),
        ("3", "27", "4", "64", "cube", [("12", "১২"), ("16", "১৬"), ("48", "৪৮")]),
        ("6", "36", "8", "64", "square", [("48", "৪৮"), ("56", "৫৬"), ("72", "৭২")]),
        ("7", "49", "9", "81", "square", [("63", "৬৩"), ("72", "৭২"), ("90", "৯০")]),
        ("5", "125", "6", "216", "cube", [("36", "৩৬"), ("72", "৭২"), ("180", "১৮০")]),
        ("10", "100", "12", "144", "square", [("120", "১২০"), ("132", "১৩২"), ("156", "১৫৬")]),
    ]:
        add_analogy(
            rows, "number", a, as_num(a), b, as_num(b), c, as_num(c), ans, as_num(ans), wrongs,
            f"{b} is {a} {'cubed' if op == 'cube' else 'squared'}; {ans} is {c} {'cubed' if op == 'cube' else 'squared'}.",
            f"{as_num(b)} হৈছে {as_num(a)} ৰ {'ঘন' if op == 'cube' else 'বৰ্গ'}; {as_num(ans)} হৈছে {as_num(c)} ৰ {'ঘন' if op == 'cube' else 'বৰ্গ'}।",
            op=op,
        )

    letters = [
        ("A", "C", "B", "D", 2, [("E", "E"), ("C", "C"), ("F", "F")]),
        ("C", "E", "F", "H", 2, [("G", "G"), ("I", "I"), ("J", "J")]),
        ("Z", "X", "V", "T", -2, [("U", "U"), ("S", "S"), ("W", "W")]),
        ("A", "D", "B", "E", 3, [("F", "F"), ("C", "C"), ("D", "D")]),
        ("B", "E", "C", "F", 3, [("G", "G"), ("D", "D"), ("E", "E")]),
        ("Z", "W", "T", "Q", -3, [("R", "R"), ("S", "S"), ("P", "P")]),
        ("A", "B", "C", "D", 1, [("E", "E"), ("B", "B"), ("F", "F")]),
        ("M", "O", "P", "R", 2, [("Q", "Q"), ("S", "S"), ("T", "T")]),
        ("X", "V", "T", "R", -2, [("S", "S"), ("Q", "Q"), ("U", "U")]),
        ("D", "G", "H", "K", 3, [("J", "J"), ("L", "L"), ("I", "I")]),
    ]
    for a, b, c, ans, step, wrongs in letters:
        direction = "after" if step > 0 else "before"
        direction_as = "পিছত" if step > 0 else "আগত"
        add_analogy(
            rows, "letter", a, a, b, b, c, c, ans, ans,
            wrongs,
            f"{b} is {abs(step)} letter{'s' if abs(step) != 1 else ''} {direction} {a}; "
            f"{ans} is {abs(step)} letter{'s' if abs(step) != 1 else ''} {direction} {c}.",
            f"{b} হৈছে {a} ৰ {as_num(abs(step))} আখৰ {direction_as}; {ans} হৈছে {c} ৰ {as_num(abs(step))} আখৰ {direction_as}।",
            step=step,
        )

    category = [
        ("fruit", "ফল", "apple", "আপেল", "flower", "ফুল", "rose", "গোলাপ",
         [("carrot", "গাজৰ"), ("sparrow", "ঘৰচিৰা"), ("tiger", "বাঘ")]),
        ("flower", "ফুল", "rose", "গোলাপ", "fruit", "ফল", "mango", "আম",
         [("carrot", "গাজৰ"), ("tiger", "বাঘ"), ("sparrow", "ঘৰচিৰা")]),
        ("bird", "চৰাই", "sparrow", "ঘৰচিৰা", "animal", "প্ৰাণী", "tiger", "বাঘ",
         [("rose", "গোলাপ"), ("apple", "আপেল"), ("mango", "আম")]),
        ("animal", "প্ৰাণী", "tiger", "বাঘ", "bird", "চৰাই", "sparrow", "ঘৰচিৰা",
         [("rose", "গোলাপ"), ("apple", "আপেল"), ("mango", "আম")]),
        ("vegetable", "শাক-পাচলি", "carrot", "গাজৰ", "fruit", "ফল", "apple", "আপেল",
         [("rose", "গোলাপ"), ("tiger", "বাঘ"), ("sparrow", "ঘৰচিৰা")]),
        ("colour", "ৰং", "red", "ৰঙা", "shape", "আকৃতি", "circle", "বৃত্ত",
         [("apple", "আপেল"), ("rose", "গোলাপ"), ("tiger", "বাঘ")]),
        ("metal", "ধাতু", "iron", "লো", "nonmetal", "অধাতু", "oxygen", "অক্সিজেন",
         [("wood", "কাঠ"), ("water", "পানী"), ("air", "বতাহ")]),
        ("planet", "গ্ৰহ", "Mars", "মঙ্গল", "star", "তৰা", "Sun", "সূৰ্য",
         [("Moon", "চন্দ্ৰ"), ("Earth", "পৃথিৱী"), ("Jupiter", "বৃহস্পতি")]),
        ("river", "নদী", "Brahmaputra", "ব্ৰহ্মপুত্ৰ", "mountain", "পৰ্বত", "Everest", "এভাৰেষ্ট",
         [("Ganga", "গংগা"), ("Kaziranga", "কাজিৰঙা"), ("Assam", "অসম")]),
        ("language", "ভাষা", "Assamese", "অসমীয়া", "country", "দেশ", "India", "ভাৰত",
         [("Guwahati", "গুৱাহাটী"), ("Brahmaputra", "ব্ৰহ্মপুত্ৰ"), ("Kaziranga", "কাজিৰঙা")]),
    ]
    for a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs in category:
        add_analogy(
            rows, "category", a, a_as, b, b_as, c, c_as, ans, ans_as, wrongs,
            f"{b[:1].upper() + b[1:]} is an example of {article(a)} {a}; "
            f"{ans[:1].upper() + ans[1:]} is an example of {article(c)} {c}.",
            f"{b_as} হৈছে {a_as} ৰ এটা উদাহৰণ; {ans_as} হৈছে {c_as} ৰ এটা উদাহৰণ।",
        )

    return rows



if __name__ == "__main__":
    write_bank("number-alphabet-series", gen_series())
    write_bank("coding-decoding", gen_coding())
    write_bank("analogy", gen_analogy())
    write_bank("classification", gen_classification())
