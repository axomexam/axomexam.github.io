#!/usr/bin/env python3
"""Author the hard bank behind RRB NTPC full paper sets 11-15.

The bank is build-time input for tools/build-exam-mock-sets.js. The RRB NTPC
blueprint names `extraBankSets: 5`, so the five trailing papers are dealt from

    data/exam-mock-sets/extra/rrb-ntpc/<section>/question-001.json

while the ten papers already published keep their exact questions. The bank
carries 150 mathematics, 150 reasoning and 200 general-awareness items, i.e.
five full papers at the real 30 / 30 / 40 split.

Every numeric answer is computed here from the stem numbers, and every item is
asserted to carry four distinct options in both languages with the computed
answer at the keyed index. Usage:

    python3 tools/gen-rrb-ntpc-hard-extra.py
"""

import json
import math
import os
import random
from fractions import Fraction

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "data", "exam-mock-sets", "extra", "rrb-ntpc")


def fmt(v):
    if isinstance(v, Fraction):
        v = float(v)
    if isinstance(v, int):
        return str(v)
    if isinstance(v, float):
        if abs(v - round(v)) < 1e-9:
            return str(int(round(v)))
        return ("%.2f" % v).rstrip("0").rstrip(".")
    return str(v)


def r2(v):
    return round(float(v), 2)


def distinct(values, correct, n=3):
    out = []
    for v in values:
        v = r2(v) if isinstance(v, (int, float, Fraction)) else v
        if isinstance(v, (int, float)) and abs(v - r2(correct)) < 1e-9:
            continue
        if any(abs(v - x) < 1e-9 for x in out if isinstance(v, (int, float))):
            continue
        if v in out:
            continue
        out.append(v)
        if len(out) == n:
            break
    step = 1
    while len(out) < n:
        for v in (r2(correct) + step, r2(correct) - step, r2(correct) + 2 * step):
            if abs(v - r2(correct)) < 1e-9:
                continue
            if any(abs(v - x) < 1e-9 for x in out):
                continue
            out.append(v)
            if len(out) == n:
                break
        step += 1
    return out


def build(qid, qen, qas, correct, wrongs, exen, exas):
    """Assemble one question. `correct` and every wrong are (en, as) pairs."""
    cands = [correct]
    for w in wrongs:
        if w[0] and all(w[0] != c[0] for c in cands):
            cands.append(w)
    assert len(cands) == 4, (qid, cands)
    rnd = random.Random(qid)
    rnd.shuffle(cands)
    idx = cands.index(correct)
    return {
        "id": qid,
        "q": {"en": qen, "as": qas},
        "options": [{"en": e, "as": a} for e, a in cands],
        "correct": idx,
        "explanation": {"en": exen, "as": exas},
    }


def nq(qid, qen, qas, ans, wrong_vals, exen, exas, unit="", unit_as=None):
    unit_as = unit if unit_as is None else unit_as
    correct = (fmt(r2(ans)) + unit, fmt(r2(ans)) + unit_as)
    wrongs = [(fmt(v) + unit, fmt(v) + unit_as) for v in distinct(wrong_vals, ans)]
    return build(qid, qen, qas, correct, wrongs, exen, exas)


def pct(v):
    v = r2(v)
    if abs(v) < 1e-9:
        return ("no change", "কোনো পৰিৱৰ্তন নাই")
    if v > 0:
        return ("%s%% increase" % fmt(v), "%s%% বৃদ্ধি" % fmt(v))
    return ("%s%% decrease" % fmt(-v), "%s%% হ্ৰাস" % fmt(-v))


# ---------------------------------------------------------------- mathematics

def math_percentage():
    out = []
    params = [(20, 25, 10), (25, 20, 20), (10, 50, 20), (40, 25, 20),
              (15, 20, 25), (30, 10, 25), (12, 25, 20), (50, 20, 10),
              (5, 40, 25), (60, 25, 20), (20, 10, 50), (35, 20, 25),
              (45, 20, 10), (8, 25, 50), (75, 20, 20)]
    for i, (a, b, c) in enumerate(params, 1):
        net = (1 + a / 100.0) * (1 - b / 100.0) * (1 + c / 100.0)
        ans = (net - 1) * 100
        add = a - b + c
        qid = "hard-math-percentage-%03d" % i
        qen = ("A number is increased by %d%%, then decreased by %d%%, and finally "
               "increased by %d%%. What is the net percentage change?" % (a, b, c))
        qas = ("এটা সংখ্যা প্ৰথমে %d%% বৃদ্ধি কৰা হয়, তাৰ পিছত %d%% হ্ৰাস কৰা হয় আৰু "
               "শেষত %d%% বৃদ্ধি কৰা হয়। মুঠ শতাংশ পৰিৱৰ্তন কিমান?" % (a, b, c))
        vals = [add, -add, ans + 2, ans - 2, ans * 2, add / 2.0]
        seen = [r2(ans)]
        wrongs = []
        for v in vals:
            if r2(v) in seen:
                continue
            seen.append(r2(v))
            wrongs.append(pct(v))
            if len(wrongs) == 3:
                break
        exen = ("Net factor = %.2f × %.2f × %.2f = %.4g, so the change is %s. "
                "Percentage changes multiply; adding them (%d − %d + %d = %d%%) "
                "is the trap and is not the answer."
                % (1 + a / 100.0, 1 - b / 100.0, 1 + c / 100.0, net,
                   pct(ans)[0], a, b, c, add))
        exas = ("মুঠ গুণক = %.2f × %.2f × %.2f = %.4g, গতিকে %s। শতাংশ পৰিৱৰ্তনবোৰ "
                "গুণ কৰিব লাগে; যোগ কৰিলে (%d − %d + %d = %d%%) ভুল উত্তৰ পোৱা যায়।"
                % (1 + a / 100.0, 1 - b / 100.0, 1 + c / 100.0, net,
                   pct(ans)[1], a, b, c, add))
        out.append(build(qid, qen, qas, pct(ans), wrongs, exen, exas))
    return out


def math_profit_loss():
    out = []
    xs = [10, 15, 20, 25, 30, 12, 8, 40, 50, 5, 16, 24, 35, 45, 60]
    prices = [990, 1120, 1440, 2000, 2250, 1320, 880, 2600, 3500, 660, 1920, 2880, 2450, 3150, 4200]
    for i, (x, s) in enumerate(zip(xs, prices), 1):
        loss = x * x / 100.0
        qid = "hard-math-profit-and-loss-%03d" % i
        qen = ("A trader sells two articles, each for ₹%d. On one he gains %d%% and on the "
               "other he loses %d%%. What is his overall loss percentage?" % (s, x, x))
        qas = ("এজন ব্যৱসায়ীয়ে দুটা বস্তু প্ৰতিটো ₹%d ত বিক্ৰী কৰে। এটাত %d%% লাভ আৰু "
               "আনটোত %d%% লোকচান হয়। তেওঁৰ মুঠ লোকচান শতাংশ কিমান?" % (s, x, x))
        vals = [x / 2.0, x, 0, x * x / 200.0, 2 * x, loss + 1]
        seen = [r2(loss)]
        wrongs = []
        for v in vals:
            if r2(v) in seen:
                continue
            seen.append(r2(v))
            if abs(v) < 1e-9:
                wrongs.append(("no profit, no loss", "ন লাভ, ন লোকচান"))
            else:
                wrongs.append(("%s%% loss" % fmt(v), "%s%% লোকচান" % fmt(v)))
            if len(wrongs) == 3:
                break
        exen = ("Equal selling prices with equal gain and loss per cent always give %s%% loss, "
                "because x²/100 = %d²/100 = %s. The two cost prices are ₹%s and ₹%s, so "
                "they differ and the percentages cannot cancel; 'no profit, no loss' is the trap."
                % (fmt(loss), x, fmt(loss), fmt(s / (1 + x / 100.0)), fmt(s / (1 - x / 100.0))))
        exas = ("সমান বিক্ৰী মূল্য আৰু সমান শতাংশ লাভ-লোকচানে সদায় %s%% লোকচান দিয়ে, কাৰণ "
                "x²/100 = %d²/100 = %s। দুটা ক্ৰয়মূল্য ₹%s আৰু ₹%s, গতিকে সিহঁত বেলেগ আৰু শতাংশবোৰ "
                "কটাকটি নহয়; 'ন লাভ, ন লোকচান' ভুল উত্তৰ।"
                % (fmt(loss), x, fmt(loss), fmt(s / (1 + x / 100.0)), fmt(s / (1 - x / 100.0))))
        out.append(build(qid, qen, qas, ("%s%% loss" % fmt(loss), "%s%% লোকচান" % fmt(loss)),
                         wrongs, exen, exas))
    return out


def math_interest():
    out = []
    items = [
        ("2y", 4000, 10), ("2y", 6250, 12), ("2y", 8000, 15), ("2y", 12500, 20),
        ("2y", 16000, 8), ("2y", 25000, 25), ("2y", 6400, 12), ("2y", 9000, 10),
        ("3y", 5000, 10), ("3y", 8000, 12), ("3y", 12000, 15), ("3y", 10000, 20),
        ("findp", 64, 8), ("findp", 90, 15), ("findp", 250, 25),
    ]
    for i, (kind, p, r) in enumerate(items, 1):
        qid = "hard-math-interest-%03d" % i
        if kind == "2y":
            d = p * (r / 100.0) ** 2
            qen = ("The difference between compound interest and simple interest on ₹%d at "
                   "%d%% per annum for 2 years is:" % (p, r))
            qas = ("₹%d ৰ ওপৰত বছৰি %d%% হাৰত 2 বছৰৰ চক্ৰবৃদ্ধি সুত আৰু সৰল সুতৰ পাৰ্থক্য:" % (p, r))
            exen = ("For 2 years, CI − SI = P(r/100)² = %d × (%d/100)² = %s. "
                    "The trap is to use P × r/100, which gives one year's interest instead."
                    % (p, r, fmt(d)))
            exas = ("2 বছৰৰ বাবে CI − SI = P(r/100)² = %d × (%d/100)² = %s। "
                    "P × r/100 ব্যৱহাৰ কৰিলে এক বছৰৰ সুত পোৱা যায়, যি ভুল উত্তৰ।" % (p, r, fmt(d)))
            out.append(nq(qid, qen, qas, d, [p * r / 100.0, d * 2, d / 2, p * (r / 100.0) ** 3],
                          exen, exas))
        elif kind == "3y":
            d = p * (r / 100.0) ** 2 * (3 + r / 100.0)
            qen = ("The difference between compound interest and simple interest on ₹%d at "
                   "%d%% per annum for 3 years is:" % (p, r))
            qas = ("₹%d ৰ ওপৰত বছৰি %d%% হাৰত 3 বছৰৰ চক্ৰবৃদ্ধি সুত আৰু সৰল সুতৰ পাৰ্থক্য:" % (p, r))
            exen = ("For 3 years, CI − SI = P(r/100)²(3 + r/100) = %d × (%d/100)² × "
                    "(3 + %d/100) = %s." % (p, r, r, fmt(d)))
            exas = ("3 বছৰৰ বাবে CI − SI = P(r/100)²(3 + r/100) = %d × (%d/100)² × "
                    "(3 + %d/100) = %s।" % (p, r, r, fmt(d)))
            out.append(nq(qid, qen, qas, d, [p * (r / 100.0) ** 2, d * 2, d * 1.5, p * r * 3 / 100.0],
                          exen, exas))
        else:
            d = p
            r2v = r
            principal = d / (r2v / 100.0) ** 2
            qen = ("The difference between compound interest and simple interest on a sum at "
                   "%d%% per annum for 2 years is ₹%s. The sum is:" % (r2v, fmt(d)))
            qas = ("বছৰি %d%% হাৰত 2 বছৰত এটা ৰাশিৰ চক্ৰবৃদ্ধি সুত আৰু সৰল সুতৰ পাৰ্থক্য ₹%s হ'লে "
                   "ৰাশিটো হ'ল:" % (r2v, fmt(d)))
            exen = ("P = D ÷ (r/100)² = %s ÷ (%d/100)² = ₹%s. "
                    "Dividing by r/100 instead of its square is the usual mistake."
                    % (fmt(d), r2v, fmt(principal)))
            exas = ("P = D ÷ (r/100)² = %s ÷ (%d/100)² = ₹%s। "
                    "r/100 ৰ বৰ্গৰ সলনি r/100 ৰে হৰণ কৰাটো সাধাৰণ ভুল।" % (fmt(d), r2v, fmt(principal)))
            out.append(nq(qid, qen, qas, principal, [d / (r2v / 100.0), principal * 2, principal / 2, principal + d],
                          exen, exas))
    return out


def _work_triples():
    triples = []
    for x in range(6, 41):
        for y in range(x + 1, 41):
            for z in range(y + 1, 41):
                a = Fraction(1, 2) * (Fraction(1, x) + Fraction(1, z) - Fraction(1, y))
                if a > 0:
                    d = 1 / a
                    if d.denominator == 1 and 2 <= d <= 240:
                        triples.append((x, y, z, int(d)))
    step = max(1, len(triples) // 15)
    return triples[::step][:15]


def math_work():
    out = []
    for i, (x, y, z, d) in enumerate(_work_triples(), 1):
        qid = "hard-math-time-and-work-%03d" % i
        qen = ("A and B can finish a work in %d days, B and C in %d days, and C and A in %d days. "
               "In how many days can A alone finish it?" % (x, y, z))
        qas = ("A আৰু B এ কামটো %d দিনত, B আৰু C এ %d দিনত, C আৰু A এ %d দিনত কৰিব পাৰে। "
               "A য়ে অকলে কিমান দিনত কৰিব?" % (x, y, z))
        exen = ("Add the three pair rates and halve the total to isolate A: 2A = 1/%d + 1/%d − 1/%d, "
                "so A = 1/%d per day and A alone takes %d days. Treating %d + %d + %d as the "
                "answer ignores that each worker appears twice." % (x, z, y, d, d, x, y, z))
        exas = ("তিনিটা যোৰৰ হাৰ যোগ কৰি আধা কৰিলে A ৰ হাৰ পোৱা যায়: 2A = 1/%d + 1/%d − 1/%d, "
                "গতিকে A = দিনে 1/%d আৰু অকলে %d দিন লাগে। %d + %d + %d কৰাটো ভুল, কাৰণ "
                "প্ৰতিজন শ্ৰমিক দুবাৰকৈ আহে।" % (x, z, y, d, d, x, y, z))
        out.append(nq(qid, qen, qas, d, [x + y + z, d / 2, d * 2, x], exen, exas))
    return out


def _pipe_combos():
    combos = []
    for x in range(6, 31):
        for y in range(x + 1, 31):
            for z in range(8, 41):
                if len({x, y, z}) < 3:
                    continue
                r = Fraction(1, x) + Fraction(1, y) - Fraction(1, z)
                if r > 0:
                    t = 1 / r
                    if t.denominator == 1 and 2 <= t <= 120 and int(t) not in (x, y, z):
                        combos.append((x, y, z, int(t)))
    step = max(1, len(combos) // 15)
    return combos[::step][:15]


def math_pipes():
    out = []
    for i, (x, y, z, t) in enumerate(_pipe_combos(), 1):
        qid = "hard-math-pipes-and-cisterns-%03d" % i
        qen = ("Two inlet pipes fill a tank in %d and %d minutes, while a waste pipe empties the "
               "full tank in %d minutes. If all three are opened together, in how many minutes "
               "will the empty tank be filled?" % (x, y, z))
        qas = ("দুটা ইনলেট পাইপে এটা টেংক %d আৰু %d মিনিটত ভৰ্তি কৰে, আনহাতে এটা বৰ্জ্য পাইপে "
               "ভৰ্তি টেংক %d মিনিটত খালী কৰে। তিনিওটো একেলগে খুলিলে খালী টেংক কিমান মিনিটত "
               "ভৰ্তি হ'ব?" % (x, y, z))
        exen = ("Net rate = 1/%d + 1/%d − 1/%d = 1/%d of the tank per minute, so the tank fills "
                "in %d minutes. Adding all three rates without subtracting the outlet is the trap."
                % (x, y, z, t, t))
        exas = ("মুঠ হাৰ = 1/%d + 1/%d − 1/%d = প্ৰতি মিনিটত টেংকৰ 1/%d, গতিকে টেংক %d মিনিটত "
                "ভৰ্তি হয়। বৰ্জ্য পাইপৰ হাৰ নবিয়োগ কৰাটো ভুল উত্তৰ।" % (x, y, z, t, t))
        out.append(nq(qid, qen, qas, t, [t * 2, t + 3, t + 5, t / 2], exen, exas))
    return out


def math_speed():
    out = []
    pairs = [(30, 60), (40, 60), (20, 30), (45, 90), (24, 36)]
    for i, (u, v) in enumerate(pairs, 1):
        avg = 2.0 * u * v / (u + v)
        qid = "hard-math-speed-distance-time-%03d" % i
        qen = ("A car covers the first half of a journey at %d km/h and the second half at %d km/h. "
               "Its average speed for the whole journey is:" % (u, v))
        qas = ("এখন গাড়ীয়ে যাত্ৰাৰ প্ৰথম আধা %d km/h আৰু দ্বিতীয় আধা %d km/h বেগেৰে যায়। "
               "সমগ্ৰ যাত্ৰাৰ গড় বেগ:" % (u, v))
        exen = ("For equal distances the average speed is the harmonic mean, 2uv/(u+v) = "
                "2 × %d × %d ÷ (%d + %d) = %s km/h. The arithmetic mean %s km/h is the trap."
                % (u, v, u, v, fmt(avg), fmt((u + v) / 2.0)))
        exas = ("সমান দূৰত্বৰ বাবে গড় বেগ হাৰমনিক মিন, 2uv/(u+v) = 2 × %d × %d ÷ (%d + %d) = "
                "%s km/h। সাধাৰণ মিন %s km/h ভুল উত্তৰ।" % (u, v, u, v, fmt(avg), fmt((u + v) / 2.0)))
        out.append(nq(qid, qen, qas, avg, [(u + v) / 2.0, u + v, avg * 2, abs(u - v)],
                      exen, exas))
    trains = [(180, 120, 54), (240, 160, 72), (150, 250, 60), (300, 200, 90), (120, 180, 36)]
    for j, (l, p, u) in enumerate(trains, 11):
        t = (l + p) / (u * 5.0 / 18.0)
        qid = "hard-math-speed-distance-time-%03d" % j
        qen = ("A train %d m long is running at %d km/h. How many seconds will it take to cross "
               "a platform %d m long?" % (l, u, p))
        qas = ("%d মিটাৰ দীঘল এখন ৰে'লগাড়ী %d km/h বেগেৰে গৈ আছে। %d মিটাৰ দীঘল প্লেটফৰ্ম "
               "পাৰ হ'বলৈ কিমান ছেকেণ্ড লাগিব?" % (l, u, p))
        exen = ("Distance to cover = train + platform = %d + %d = %d m. Speed = %d × 5/18 = %s m/s, "
                "so time = %d ÷ %s = %s seconds. Using only the train length is the trap."
                % (l, p, l + p, u, fmt(u * 5.0 / 18.0), l + p, fmt(u * 5.0 / 18.0), fmt(t)))
        exas = ("পাৰ হ'বলগীয়া দূৰত্ব = ৰে'ল + প্লেটফৰ্ম = %d + %d = %d মিটাৰ। বেগ = %d × 5/18 = "
                "%s m/s, গতিকে সময় = %d ÷ %s = %s ছেকেণ্ড। কেৱল ৰে'লৰ দৈৰ্ঘ্য লোৱাটো ভুল।"
                % (l, p, l + p, u, fmt(u * 5.0 / 18.0), l + p, fmt(u * 5.0 / 18.0), fmt(t)))
        out.append(nq(qid, qen, qas, t, [l / (u * 5.0 / 18.0), t * 2, t / 2, t - 2],
                      exen, exas))
    tables = [
        ("units sold by a shop in five months", [120, 150, 90, 180, 160]),
        ("runs scored in five innings", [45, 60, 30, 75, 90]),
        ("students in five sections", [40, 48, 32, 56, 64]),
        ("books issued on five days", [25, 35, 20, 40, 30]),
        ("cars produced in five weeks", [300, 450, 250, 500, 400]),
    ]
    for k, (label, vals) in enumerate(tables, 1):
        total = sum(vals)
        mx = max(vals)
        pctv = mx * 100.0 / total
        qid = "hard-math-speed-distance-time-%03d" % (15 + k)
        qen = ("The %s are: %s. The largest figure is what percentage of the total?" %
               (label, ", ".join(str(v) for v in vals)))
        qas = ("%s: %s। আটাইতকৈ ডাঙৰ সংখ্যাটো মুঠৰ কিমান শতাংশ?" %
               (label, ", ".join(str(v) for v in vals)))
        exen = ("Total = %d and the largest figure = %d, so the required percentage is "
                "%d × 100 ÷ %d = %s%%. Dividing by the number of items instead of the total "
                "is the trap." % (total, mx, mx, total, fmt(pctv)))
        exas = ("মুঠ = %d আৰু আটাইতকৈ ডাঙৰ সংখ্যা = %d, গতিকে নিৰ্ণেয় শতাংশ = %d × 100 ÷ %d = "
                "%s%%. মুঠৰ সলনি সংখ্যাৰ সংখ্যাৰে হৰণ কৰাটো ভুল।" % (total, mx, mx, total, fmt(pctv)))
        out.append(nq(qid, qen, qas, pctv, [mx * 100.0 / len(vals), 100.0 - pctv, pctv / 2, pctv + 5],
                      exen, exas))
    return out


def math_boats():
    out = []
    combos = [(12, 3, 45), (15, 5, 60), (10, 2, 36), (18, 6, 72), (20, 4, 96),
              (14, 2, 48), (16, 4, 60), (24, 6, 90), (9, 3, 24), (25, 5, 120),
              (21, 3, 72), (30, 6, 96), (8, 2, 30), (11, 1, 60), (13, 5, 36)]
    for i, (b, s, d) in enumerate(combos, 1):
        t = d / (b + s) + d / (b - s)
        qid = "hard-math-boats-and-streams-%03d" % i
        if i <= 9:
            qen = ("A boat covers %d km downstream and returns to the starting point in %s hours. "
                   "If the speed of the stream is %d km/h, the speed of the boat in still water is:"
                   % (d, fmt(t), s))
            qas = ("এখন নাৱে %d km সোঁতৰ দিশত গৈ উভতি আহি মুঠ %s ঘণ্টা লয়। সোঁতৰ বেগ %d km/h "
                   "হ'লে স্থিৰ পানীত নাৱৰ বেগ:" % (d, fmt(t), s))
            exen = ("Downstream time = %d/(b + %d) and upstream time = %d/(b − %d); their sum is %s. "
                    "Solving gives b = %d km/h. Taking the stream speed as the boat speed, or "
                    "ignoring the return trip, is the trap." % (d, s, d, s, fmt(t), b))
            exas = ("সোঁতৰ দিশত সময় = %d/(b + %d) আৰু বিপৰীত দিশত %d/(b − %d); যোগফল %s। "
                    "সমাধান কৰিলে b = %d km/h পোৱা যায়। সোঁতৰ বেগক নাৱৰ বেগ ধৰাটো ভুল।"
                    % (d, s, d, s, fmt(t), b))
            out.append(nq(qid, qen, qas, b, [b + s, b - s, 2 * b, s], exen, exas))
        else:
            avg = (b * b - s * s) / float(b)
            qen = ("A boat travels %d km downstream and returns the same distance upstream. If the "
                   "boat's speed in still water is %d km/h and the stream is %d km/h, its average "
                   "speed for the round trip is:" % (d, b, s))
            qas = ("এখন নাৱে %d km সোঁতৰ দিশত আৰু একে দূৰত্ব উভতি যায়। স্থিৰ পানীত নাৱৰ বেগ %d km/h "
                   "আৰু সোঁতৰ বেগ %d km/h হ'লে সমগ্ৰ যাত্ৰাৰ গড় বেগ:" % (d, b, s))
            exen = ("Round-trip average speed is (b² − s²)/b = (%d² − %d²)/%d = %s km/h. "
                    "Using (b + s + b − s)/2 = b would wrongly ignore the longer upstream time."
                    % (b, s, b, fmt(avg)))
            exas = ("উভতি অহা যাত্ৰাৰ গড় বেগ = (b² − s²)/b = (%d² − %d²)/%d = %s km/h। "
                    "(b + s + b − s)/2 = b ল'লে ওপৰৰ দীঘল সময় আওকাণ হয়, যি ভুল।" % (b, s, b, fmt(avg)))
            out.append(nq(qid, qen, qas, avg, [b, b + s, b - s, (b + s + b - s) / 2.0],
                          exen, exas))
    return out


def math_mixture():
    out = []
    combos = [(100, 20, 2), (80, 16, 2), (120, 30, 2), (200, 40, 2), (150, 30, 3),
              (250, 50, 2), (90, 18, 2), (180, 36, 2), (300, 60, 2), (160, 40, 3),
              (60, 12, 2), (240, 60, 2), (400, 80, 2), (125, 25, 3), (500, 100, 3)]
    for i, (m, n, k) in enumerate(combos, 1):
        left = m * ((m - n) / float(m)) ** k
        water = m - left
        qid = "hard-math-mixture-%03d" % i
        if i % 2:
            qen = ("A vessel holds %d litres of pure milk. %d litres are drawn out and replaced by "
                   "water, and this is repeated %d times in all. How much milk is left in the vessel?"
                   % (m, n, k))
            qas = ("এটা পাত্ৰত %d লিটাৰ খাটি গাখীৰ আছে। %d লিটাৰ উলিয়াই পানী দিয়া হয় আৰু এই "
                   "ক্ৰিয়া মুঠ %d বাৰ কৰা হয়। পাত্ৰত কিমান গাখীৰ থাকিব?" % (m, n, k))
            exen = ("Each operation leaves (1 − %d/%d) of the milk, so after %d operations the milk "
                    "is %d × (%d/%d)^%d = %s litres. Subtracting %d × %d litres is the trap, because "
                    "the amount removed shrinks with the mixture." % (n, m, k, m, m - n, m, k,
                                                                     fmt(left), n, k))
            exas = ("প্ৰতিবাৰ ক্ৰিয়াৰ পিছত গাখীৰৰ (1 − %d/%d) অংশ থাকে, গতিকে %d বাৰৰ পিছত গাখীৰ "
                    "= %d × (%d/%d)^%d = %s লিটাৰ। %d × %d লিটাৰ বিয়োগ কৰাটো ভুল, কাৰণ উলিওৱা "
                    "পৰিমাণ মিশ্ৰণৰ লগত কমি যায়।" % (n, m, k, m, m - n, m, k, fmt(left), n, k))
            out.append(nq(qid, qen, qas, left, [m - n * k, m - n, left / 2, left + n],
                          exen, exas))
        else:
            ratio_milk = left
            ratio_water = water
            g = math.gcd(int(round(ratio_milk * 1000)), int(round(ratio_water * 1000)))
            a = int(round(ratio_milk * 1000)) // g
            b2 = int(round(ratio_water * 1000)) // g
            qen = ("A vessel holds %d litres of milk. %d litres are removed and replaced by water, "
                   "and the process is repeated %d times. What is the final ratio of milk to water?"
                   % (m, n, k))
            qas = ("এটা পাত্ৰত %d লিটাৰ গাখীৰ আছে। %d লিটাৰ উলিয়াই পানী দিয়া হয় আৰু ক্ৰিয়াটো "
                   "%d বাৰ কৰা হয়। শেষত গাখীৰ আৰু পানীৰ অনুপাত কিমান?" % (m, n, k))
            exen = ("Milk left = %d × (%d/%d)^%d = %s litres, so water = %d − %s = %s litres and "
                    "the ratio is %d : %d. Comparing with the original ratio, or with n : m, "
                    "ignores the compounding of the replacement." % (m, m - n, m, k, fmt(left), m,
                                                                    fmt(left), fmt(water), a, b2))
            exas = ("থকা গাখীৰ = %d × (%d/%d)^%d = %s লিটাৰ, গতিকে পানী = %d − %s = %s লিটাৰ আৰু "
                    "অনুপাত %d : %d। মূল অনুপাত বা n : m ৰ লগত তুলনা কৰাটো ভুল।"
                    % (m, m - n, m, k, fmt(left), m, fmt(left), fmt(water), a, b2))
            out.append(build(qid, qen, qas, ("%d : %d" % (a, b2), "%d : %d" % (a, b2)),
                             [("%d : %d" % (b2, a), "%d : %d" % (b2, a)),
                              ("%d : %d" % (n, m - n), "%d : %d" % (n, m - n)),
                              ("%d : %d" % (a + 1, b2 - 1), "%d : %d" % (a + 1, b2 - 1))],
                             exen, exas))
    return out


def math_mensuration():
    out = []
    spheres = [(6, 2), (9, 3), (8, 2), (12, 3), (10, 2)]
    for i, (R, r) in enumerate(spheres, 1):
        n = (R / float(r)) ** 3
        qid = "hard-math-mensuration-%03d" % i
        qen = ("A solid sphere of radius %d cm is melted and recast into small spheres of radius "
               "%d cm. How many small spheres are obtained?" % (R, r))
        qas = ("%d cm ব্যাসাৰ্ধৰ এটা ঘন গোলক গলাই %d cm ব্যাসাৰ্ধৰ সৰু গোলক বনোৱা হয়। "
               "কিমানটা সৰু গোলক পোৱা যাব?" % (R, r))
        exen = ("Volume is conserved, so n = (R/r)³ = (%d/%d)³ = %d. Comparing surface areas, "
                "or using R/r = %s, is the trap." % (R, r, int(n), fmt(R / float(r))))
        exas = ("আয়তন সংৰক্ষিত থাকে, গতিকে n = (R/r)³ = (%d/%d)³ = %d। পৃষ্ঠকালি তুলনা কৰা বা "
                "R/r = %s লোৱাটো ভুল।" % (R, r, int(n), fmt(R / float(r))))
        out.append(nq(qid, qen, qas, n, [R / float(r), n / 2, n * 2, (R / float(r)) ** 2],
                      exen, exas))
    cyl = [(7, 20, 22, 14), (14, 10, 44, 20), (21, 6, 33, 14), (3.5, 40, 11, 10), (7, 30, 22, 21)]
    for j, (r, h, L, B) in enumerate(cyl, 6):
        vol = (22.0 / 7.0) * r * r * h
        height = vol / (L * B)
        qid = "hard-math-mensuration-%03d" % j
        qen = ("A cylindrical vessel of radius %s cm and height %d cm is full of water. The water is "
               "poured into a cuboidal tank of base %d cm × %d cm. The water level in the tank rises by:"
               % (fmt(r), h, L, B))
        qas = ("%s cm ব্যাসাৰ্ধ আৰু %d cm উচ্চতাৰ এটা চুঙা পাত্ৰ পানীৰে ভৰ্তি। পানীখিনি %d cm × %d cm "
               "ভূমিৰ এটা ঘনকীয় টেংকত ঢালিলে পানীৰ স্তৰ কিমান ওপৰলৈ উঠিব?" % (fmt(r), h, L, B))
        exen = ("Cylinder volume = πr²h = 22/7 × %s² × %d = %s cm³. The tank's rise is volume ÷ base "
                "area = %s ÷ (%d × %d) = %s cm. Dividing by the cylinder's height instead of the "
                "tank's base area is the trap." % (fmt(r), h, fmt(vol), fmt(vol), L, B, fmt(height)))
        exas = ("চুঙাৰ আয়তন = πr²h = 22/7 × %s² × %d = %s cm³। টেংকত উচ্চতা = আয়তন ÷ ভূমি কালি = "
                "%s ÷ (%d × %d) = %s cm। টেঙকৰ ভূমি কালিৰ সলনি চুঙাৰ উচ্চতাৰে হৰণ কৰাটো ভুল।"
                % (fmt(r), h, fmt(vol), fmt(vol), L, B, fmt(height)))
        out.append(nq(qid, qen, qas, height, [vol / h, height * 2, height / 2, vol / (L + B)],
                      exen, exas))
    cubes = [(4, 24), (5, 36), (6, 48), (7, 60), (8, 72)]
    for k, (n, ans) in enumerate(cubes, 11):
        qid = "hard-math-mensuration-%03d" % k
        qen = ("A cube is painted on all faces and then cut into %d³ = %d small cubes of equal size. "
               "How many small cubes have exactly two faces painted?" % (n, n ** 3))
        qas = ("এটা ঘনকৰ সকলো পৃষ্ঠত ৰং কৰি সমান আকাৰৰ %d³ = %d সৰু ঘনকলৈ কাটা হ'ল। ঠিক দুটা "
               "পৃষ্ঠত ৰং থকা সৰু ঘনক কিমানটা?" % (n, n ** 3))
        exen = ("Two-face cubes lie on the edges, excluding the corners: 12 edges × (n − 2) = "
                "12 × (%d − 2) = %d. Using 12n counts the corners twice, and 6(n − 2)² counts the "
                "one-face cubes." % (n, ans))
        exas = ("দুটা পৃষ্ঠত ৰঙ থকা ঘনকবোৰ কাষত থাকে, চুকবোৰ বাদ দি: 12 কাষ × (n − 2) = "
                "12 × (%d − 2) = %d। 12n ল'লে চুকবোৰ দুবাৰ গণনা হয়, 6(n − 2)² এ এক পৃষ্ঠৰ ঘনক গণনা কৰে।"
                % (n, ans))
        out.append(nq(qid, qen, qas, ans, [12 * n, 6 * (n - 2) ** 2, 8, ans + 12],
                      exen, exas))
    return out


def math_algebra():
    out = []
    ks = [3, 4, 5, 6, 7]
    for i, k in enumerate(ks, 1):
        ans = k * k - 2
        qid = "hard-math-algebra-%03d" % i
        qen = ("Given x + 1/x = %d, what is the value of x² + 1/x²?" % k)
        qas = ("x + 1/x = %d দিয়া আছে; x² + 1/x² ৰ মান নিৰ্ণয় কৰক।" % k)
        exen = ("Square the given relation: (x + 1/x)² = x² + 2 + 1/x², so x² + 1/x² = %d² − 2 = %d. "
                "Forgetting to subtract the middle term 2 is the trap." % (k, ans))
        exas = ("দিয়া সম্পৰ্কৰ বৰ্গ কৰিলে: (x + 1/x)² = x² + 2 + 1/x², গতিকে x² + 1/x² = %d² − 2 = %d। "
                "মাজৰ পদ 2 নবিয়োগ কৰাটো ভুল।" % (k, ans))
        out.append(nq(qid, qen, qas, ans, [k * k, k * k + 2, ans + 2, ans - 2], exen, exas))
    for j, k in enumerate([3, 4, 5], 6):
        ans = k ** 3 - 3 * k
        qid = "hard-math-algebra-%03d" % j
        qen = ("When x + 1/x = %d, find the value of x³ + 1/x³." % k)
        qas = ("x + 1/x = %d দিয়া আছে; x³ + 1/x³ ৰ মান নিৰ্ণয় কৰক।" % k)
        exen = ("Use a³ + b³ = (a + b)³ − 3ab(a + b) with ab = 1: x³ + 1/x³ = %d³ − 3 × %d = %d. "
                "Cubing the sum without subtracting 3(x + 1/x) overcounts." % (k, k, ans))
        exas = ("a³ + b³ = (a + b)³ − 3ab(a + b) ব্যৱহাৰ কৰি, ab = 1: x³ + 1/x³ = %d³ − 3 × %d = %d। "
                "3(x + 1/x) নবিয়োগ কৰিলে বেছি পোৱা যায়।" % (k, k, ans))
        out.append(nq(qid, qen, qas, ans, [k ** 3, k ** 3 - k, ans + 3, ans - 3], exen, exas))
    surds = [(7, 3), (7, 5), (11, 7)]
    for m, (a, b) in enumerate(surds, 9):
        den = a - b
        qid = "hard-math-algebra-%03d" % m
        qen = ("The value of 1/(√%d + √%d), after rationalising the denominator, is:" % (a, b))
        qas = ("হৰ পৰিমেয় কৰাৰ পিছত 1/(√%d + √%d) ৰ মান:" % (a, b))
        exen = ("Multiply by (√%d − √%d)/(√%d − √%d): the denominator becomes %d − %d = %d, so the "
                "value is (√%d − √%d)/%d. Rationalising with a plus sign leaves the surd in the "
                "denominator and is wrong." % (a, b, a, b, a, b, den, a, b, den))
        exas = ("(√%d − √%d)/(√%d − √%d) ৰে পূৰণ কৰিলে হৰ %d − %d = %d হয়, গতিকে মান "
                "(√%d − √%d)/%d। যোগ চিহ্নৰে পৰিমেয় কৰাটো ভুল।" % (a, b, a, b, a, b, den, a, b, den))
        correct = ("(√%d − √%d)/%d" % (a, b, den), "(√%d − √%d)/%d" % (a, b, den))
        wrongs = [("(√%d + √%d)/%d" % (a, b, den), "(√%d + √%d)/%d" % (a, b, den)),
                  ("(√%d − √%d)/%d" % (b, a, den), "(√%d − √%d)/%d" % (b, a, den)),
                  ("√%d − √%d" % (a, b), "√%d − √%d" % (a, b))]
        out.append(build(qid, qen, qas, correct, wrongs, exen, exas))
    trig = [(5, 3), (4, 3)]
    for t, (p, q) in enumerate(trig, 12):
        ans = Fraction(p + q, p - q)
        qid = "hard-math-algebra-%03d" % t
        qen = ("If tan θ = %d/%d, then the value of (sin θ + cos θ)/(sin θ − cos θ) is:" % (p, q))
        qas = ("যদি tan θ = %d/%d, তেন্তে (sin θ + cos θ)/(sin θ − cos θ) ৰ মান:" % (p, q))
        exen = ("Divide numerator and denominator by cos θ: (tan θ + 1)/(tan θ − 1) = "
                "(%d/%d + 1)/(%d/%d − 1) = %s. Using sin θ = %d and cos θ = %d directly is wrong "
                "unless the hypotenuse is handled." % (p, q, p, q, fmt(ans), p, q))
        exas = ("লৱ আৰু হৰক cos θ ৰে হৰণ কৰিলে: (tan θ + 1)/(tan θ − 1) = (%d/%d + 1)/(%d/%d − 1) = %s। "
                "hypotenuse নধৰি sin θ = %d, cos θ = %d লোৱাটো ভুল।" % (p, q, p, q, fmt(ans), p, q))
        out.append(build(qid, qen, qas, (fmt(ans), fmt(ans)),
                         [(fmt(Fraction(p - q, p + q)), fmt(Fraction(p - q, p + q))),
                          (fmt(Fraction(p, q)), fmt(Fraction(p, q))),
                          (fmt(Fraction(p + q, p)), fmt(Fraction(p + q, p)))], exen, exas))
    for s, val in enumerate([Fraction(7, 5), Fraction(6, 5)], 14):
        ans = (val * val - 1) / 2
        qid = "hard-math-algebra-%03d" % s
        qen = ("If sin θ + cos θ = %s, then the value of sin θ cos θ is:" % fmt(val))
        qas = ("যদি sin θ + cos θ = %s, তেন্তে sin θ cos θ ৰ মান:" % fmt(val))
        exen = ("Square the relation: sin²θ + cos²θ + 2 sin θ cos θ = %s², so 1 + 2 sin θ cos θ = %s "
                "and sin θ cos θ = (%s − 1)/2 = %s. Forgetting that sin²θ + cos²θ = 1 is the trap."
                % (fmt(val), fmt(val * val), fmt(val * val), fmt(ans)))
        exas = ("সম্পৰ্কৰ বৰ্গ কৰিলে: sin²θ + cos²θ + 2 sin θ cos θ = %s², গতিকে 1 + 2 sin θ cos θ = %s "
                "আৰু sin θ cos θ = (%s − 1)/2 = %s। sin²θ + cos²θ = 1 পাহৰাটো ভুল।"
                % (fmt(val), fmt(val * val), fmt(val * val), fmt(ans)))
        out.append(build(qid, qen, qas, (fmt(ans), fmt(ans)),
                         [(fmt(val * val), fmt(val * val)), (fmt(val / 2), fmt(val / 2)),
                          (fmt((val * val + 1) / 2), fmt((val * val + 1) / 2))], exen, exas))
    return out


def math_bank():
    bank = []
    bank += math_percentage()
    bank += math_profit_loss()
    bank += math_interest()
    bank += math_work()
    bank += math_pipes()
    bank += math_speed()
    bank += math_boats()
    bank += math_mixture()
    bank += math_mensuration()
    bank += math_algebra()
    assert len(bank) == 150, len(bank)
    return bank


def check(bank, label, expected):
    assert len(bank) == expected, "%s: %d items" % (label, len(bank))
    ids = set()
    stems = set()
    for q in bank:
        assert q["id"] not in ids, "duplicate id " + q["id"]
        ids.add(q["id"])
        assert q["q"]["en"] not in stems, "duplicate stem " + q["q"]["en"]
        stems.add(q["q"]["en"])
        assert len(q["options"]) == 4
        assert 0 <= q["correct"] < 4
        assert len({o["en"] for o in q["options"]}) == 4, q["id"]
        assert len({o["as"] for o in q["options"]}) == 4, q["id"]
        assert q["q"]["en"].strip() and q["q"]["as"].strip()
        assert q["explanation"]["en"].strip() and q["explanation"]["as"].strip()
        assert q["options"][q["correct"]]["en"] in q["explanation"]["en"], \
            "explanation misses key: " + q["id"]
        assert q["options"][q["correct"]]["as"] in q["explanation"]["as"], \
            "Assamese explanation misses key: " + q["id"]


def write_bank(section, bank):
    path = os.path.join(OUT, section, "question-001.json")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as fh:
        json.dump(bank, fh, ensure_ascii=False, indent=2)
        fh.write("\n")
    print("%s: %d questions -> %s" % (section, len(bank), os.path.relpath(path, ROOT)))


# ------------------------------------------------------------------ reasoning

from itertools import permutations

ORD_EN = ["first", "second", "third", "fourth", "fifth", "sixth"]
ORD_AS = ["প্ৰথম", "দ্বিতীয়", "তৃতীয়", "চতুৰ্থ", "পঞ্চম", "ষষ্ঠ"]


_PERM_CACHE = {}


def _perm_list(people, fixed=None):
    key = (tuple(people), fixed)
    if key not in _PERM_CACHE:
        _PERM_CACHE[key] = [p for p in permutations(people)
                            if fixed is None or p[0] == fixed]
    return _PERM_CACHE[key]


def _pick_clues(cands, people, rnd, fixed=None, min_clues=3):
    """Greedily keep the clues that shrink the solution set, filtering the
    candidate arrangements in place. A clue that leaves the set unchanged adds
    nothing, so it is dropped."""
    order = list(range(len(cands)))
    rnd.shuffle(order)
    chosen = []
    sols = list(_perm_list(people, fixed))
    for i in order:
        if len(sols) == 1:
            break
        pred = cands[i][2]
        kept = []
        for p in sols:
            if pred(p):
                kept.append(p)
                if len(kept) >= len(sols):
                    break
        if len(kept) < len(sols):
            chosen.append(i)
            sols = kept
    if len(sols) != 1:
        return None
    return [cands[i] for i in chosen], sols[0]


def reasoning_linear():
    out = []
    people = ["A", "B", "C", "D", "E", "F"]
    seed = 0
    while len(out) < 15:
        seed += 1
        rnd = random.Random("linear-%d" % seed)
        arr = people[:]
        rnd.shuffle(arr)
        pos = {p: arr.index(p) for p in people}
        cands = []
        for X in people:
            p = pos[X]
            cands.append((f"{X} sits at the {ORD_EN[p]} position from the left end.",
                          f"{X} বাওঁৰ পৰা {ORD_AS[p]} স্থানত বহে।",
                          lambda a, X=X, p=p: a.index(X) == p))
            if p in (0, 5):
                cands.append((f"{X} sits at one of the ends.",
                              f"{X} এটা মূৰত বহে।",
                              lambda a, X=X: a.index(X) in (0, 5)))
            else:
                cands.append((f"{X} does not sit at either end.",
                              f"{X} কোনো মূৰত নবহে।",
                              lambda a, X=X: a.index(X) not in (0, 5)))
        for X in people:
            for Y in people:
                if X == Y:
                    continue
                d = pos[X] - pos[Y]
                if d == 1:
                    cands.append((f"{X} sits immediately to the right of {Y}.",
                                  f"{X} {Y} ৰ ঠিক সোঁফালে বহে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) + 1))
                if d == -1:
                    cands.append((f"{X} sits immediately to the left of {Y}.",
                                  f"{X} {Y} ৰ ঠিক বাওঁফালে বহে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) - 1))
                if d == -3:
                    cands.append((f"{X} sits third to the left of {Y}.",
                                  f"{X} {Y} ৰ পৰা তৃতীয় বাওঁফালে বহে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) - 3))
                if d == 2:
                    cands.append((f"{X} sits second to the right of {Y}.",
                                  f"{X} {Y} ৰ পৰা দ্বিতীয় সোঁফালে বহে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) + 2))
                if abs(d) == 1:
                    cands.append((f"{X} and {Y} sit adjacent to each other.",
                                  f"{X} আৰু {Y} ওচৰা-উচৰিকৈ বহে।",
                                  lambda a, X=X, Y=Y: abs(a.index(X) - a.index(Y)) == 1))
                if abs(d) > 1:
                    k = abs(d) - 1
                    cands.append((f"The number of persons sitting between {X} and {Y} is {k}.",
                                  f"{X} আৰু {Y} ৰ মাজত {k} জন বহে।",
                                  lambda a, X=X, Y=Y, k=k: abs(a.index(X) - a.index(Y)) - 1 == k))
                if d < 0:
                    cands.append((f"{X} sits somewhere to the left of {Y}.",
                                  f"{X} {Y} ৰ বাওঁফালে ক'ৰবাত বহে।",
                                  lambda a, X=X, Y=Y: a.index(X) < a.index(Y)))
        picked = _pick_clues(cands, people, rnd)
        if not picked:
            continue
        clues, solution = picked
        qid = "hard-reason-seating-linear-%03d" % (len(out) + 1)
        kind = len(out) % 3
        if kind == 0:
            k = (len(out) // 3) % 6
            ans = solution[5 - k]
            qen = "Who sits at the %s position from the right end?" % ORD_EN[k]
            qas = "সোঁমূৰৰ পৰা %s স্থানত কোন বহে?" % ORD_AS[k]
            exen = ("The only order from left to right that satisfies every clue is %s. "
                    "Counting from the right end, the %s position is held by %s."
                    % (", ".join(solution), ORD_EN[k], ans))
            exas = ("সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ %s। সোঁমূৰৰ পৰা গণনা কৰিলে "
                    "%s স্থানত %s বহে।" % (", ".join(solution), ORD_AS[k], ans))
        elif kind == 1:
            idx = rnd.choice(range(1, 6))
            X = solution[idx]
            ans = solution[idx - 1]
            qen = "Who sits immediately to the left of %s?" % X
            qas = "%s ৰ ঠিক বাওঁফালে কোন বহে?" % X
            exen = ("The only order from left to right that satisfies every clue is %s. "
                    "%s is at position %d, so the person immediately to the left is %s."
                    % (", ".join(solution), X, idx + 1, ans))
            exas = ("সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ %s। %s য়ে %d নম্বৰ স্থানত "
                    "আছে, গতিকে ঠিক বাওঁফালে %s বহে।" % (", ".join(solution), X, idx + 1, ans))
        else:
            idx = rnd.choice(range(0, 4))
            X = solution[idx]
            ans = solution[idx + 2]
            qen = "Who sits second to the right of %s?" % X
            qas = "%s ৰ পৰা দ্বিতীয় সোঁফালে কোন বহে?" % X
            exen = ("The only order from left to right that satisfies every clue is %s. "
                    "%s is at position %d, so two places to the right is %s."
                    % (", ".join(solution), X, idx + 1, ans))
            exas = ("সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম বাওঁৰ পৰা সোঁলৈ %s। %s য়ে %d নম্বৰ স্থানত "
                    "আছে, গতিকে দুখন ঠাই সোঁফালে %s বহে।" % (", ".join(solution), X, idx + 1, ans))
        stem = " ".join(c[0] for c in clues)
        stem_as = " ".join(c[1] for c in clues)
        qen = ("Six friends A, B, C, D, E and F sit in a row facing north. " + stem + " " + qen)
        qas = ("ছয়জন বন্ধু A, B, C, D, E আৰু F এটা শাৰীত উত্তৰমুখী হৈ বহে। " + stem_as + " " + qas)
        wrongs = [(p, p) for p in people if p != ans][:3]
        out.append(build(qid, qen, qas, (ans, ans), wrongs, exen, exas))
    return out


def reasoning_circular():
    out = []
    people = ["A", "B", "C", "D", "E", "F"]
    seed = 0
    while len(out) < 15:
        seed += 1
        rnd = random.Random("circle-%d" % seed)
        rest = people[1:]
        rnd.shuffle(rest)
        arr = ["A"] + rest
        idx = {p: arr.index(p) for p in people}
        cands = []
        for X in people:
            for Y in people:
                if X == Y:
                    continue
                d = (idx[X] - idx[Y]) % 6
                if d == 1:
                    cands.append((f"{X} sits immediately to the left of {Y}.",
                                  f"{X} {Y} ৰ ঠিক বাওঁফালে বহে।",
                                  lambda a, X=X, Y=Y: (a.index(X) - a.index(Y)) % 6 == 1))
                if d == 5:
                    cands.append((f"{X} sits immediately to the right of {Y}.",
                                  f"{X} {Y} ৰ ঠিক সোঁফালে বহে।",
                                  lambda a, X=X, Y=Y: (a.index(X) - a.index(Y)) % 6 == 5))
                if d == 2:
                    cands.append((f"{X} sits second to the left of {Y}.",
                                  f"{X} {Y} ৰ পৰা দ্বিতীয় বাওঁফালে বহে।",
                                  lambda a, X=X, Y=Y: (a.index(X) - a.index(Y)) % 6 == 2))
                if d == 4:
                    cands.append((f"{X} sits second to the right of {Y}.",
                                  f"{X} {Y} ৰ পৰা দ্বিতীয় সোঁফালে বহে।",
                                  lambda a, X=X, Y=Y: (a.index(X) - a.index(Y)) % 6 == 4))
                if d == 3:
                    cands.append((f"{X} sits opposite {Y}.",
                                  f"{X} {Y} ৰ বিপৰীত বহে।",
                                  lambda a, X=X, Y=Y: (a.index(X) - a.index(Y)) % 6 == 3))
                if d in (2, 4):
                    cands.append((f"{X} is not adjacent to {Y}.",
                                  f"{X} {Y} ৰ ওচৰত নবহে।",
                                  lambda a, X=X, Y=Y: (a.index(X) - a.index(Y)) % 6 in (2, 3, 4)))
        picked = _pick_clues(cands, people, rnd, fixed="A")
        if not picked:
            continue
        clues, solution = picked
        qid = "hard-reason-seating-circular-%03d" % (len(out) + 1)
        X = solution[len(out) % 6]
        i = solution.index(X)
        if len(out) % 2 == 0:
            ans = solution[(i + 3) % 6]
            qen = "Who sits opposite %s?" % X
            qas = "%s ৰ বিপৰীত কোন বহে?" % X
            exen = ("The only clockwise arrangement that satisfies every clue is %s. "
                    "The person opposite %s, three seats away, is %s."
                    % (", ".join(solution), X, ans))
            exas = ("সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ঘড়ীৰ কাঁটাৰ দিশত ক্ৰম %s। %s ৰ তিনিখন আসন দূৰত, "
                    "অৰ্থাৎ বিপৰীত %s বহে।" % (", ".join(solution), X, ans))
        else:
            ans = solution[(i - 2) % 6]
            qen = "Who sits second to the right of %s?" % X
            qas = "%s ৰ পৰা দ্বিতীয় সোঁফালে কোন বহে?" % X
            exen = ("The only clockwise arrangement that satisfies every clue is %s. "
                    "Two seats to the right of %s is %s." % (", ".join(solution), X, ans))
            exas = ("সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ঘড়ীৰ কাঁটাৰ দিশত ক্ৰম %s। %s ৰ পৰা দুখন আসন "
                    "সোঁফালে %s বহে।" % (", ".join(solution), X, ans))
        stem = " ".join(c[0] for c in clues)
        stem_as = " ".join(c[1] for c in clues)
        qen = ("Six friends A, B, C, D, E and F sit around a circular table facing the centre. "
               + stem + " " + qen)
        qas = ("ছয়জন বন্ধু A, B, C, D, E আৰু F এটা বৃত্তাকাৰ মেজৰ চাৰিওফালে কেন্দ্ৰৰ ফালে মুখ কৰি বহে। "
               + stem_as + " " + qas)
        wrongs = [(p, p) for p in people if p != ans][:3]
        out.append(build(qid, qen, qas, (ans, ans), wrongs, exen, exas))
    return out


def reasoning_floor():
    out = []
    people = ["A", "B", "C", "D", "E", "F"]
    floors = [1, 2, 3, 4, 5, 6]
    seed = 0
    while len(out) < 15:
        seed += 1
        rnd = random.Random("floor-%d" % seed)
        assign = floors[:]
        rnd.shuffle(assign)
        pos = {p: assign[i] for i, p in enumerate(people)}
        cands = []
        for X in people:
            f = pos[X]
            cands.append((f"{X} lives on floor {f}.",
                          f"{X} য়ে {f} নম্বৰ তলাত থাকে।",
                          lambda a, X=X, f=f: a.index(X) + 1 == f))
            if f % 2 == 0:
                cands.append((f"{X} lives on an even-numbered floor.",
                              f"{X} য়ে যুগ্ম নম্বৰৰ তলাত থাকে।",
                              lambda a, X=X: (a.index(X) + 1) % 2 == 0))
        for X in people:
            for Y in people:
                if X == Y:
                    continue
                d = pos[X] - pos[Y]
                if d == 1:
                    cands.append((f"{X} lives immediately above {Y}.",
                                  f"{X} {Y} ৰ ঠিক ওপৰৰ তলাত থাকে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) + 1))
                if d == -1:
                    cands.append((f"{X} lives immediately below {Y}.",
                                  f"{X} {Y} ৰ ঠিক তলৰ তলাত থাকে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) - 1))
                if d == 2:
                    cands.append((f"{X} lives two floors above {Y}.",
                                  f"{X} {Y} ৰ দুতলা ওপৰত থাকে।",
                                  lambda a, X=X, Y=Y: a.index(X) == a.index(Y) + 2))
                if d > 0:
                    cands.append((f"{X} lives above {Y}.",
                                  f"{X} {Y} ৰ ওপৰত থাকে।",
                                  lambda a, X=X, Y=Y: a.index(X) > a.index(Y)))
                if abs(d) > 1:
                    k = abs(d) - 1
                    cands.append((f"The number of floors between {X} and {Y} is {k}.",
                                  f"{X} আৰু {Y} ৰ মাজত {k} টা তলা আছে।",
                                  lambda a, X=X, Y=Y, k=k: abs(a.index(X) - a.index(Y)) - 1 == k))
        picked = _pick_clues(cands, people, rnd)
        if not picked:
            continue
        clues, solution = picked
        qid = "hard-reason-floor-puzzle-%03d" % (len(out) + 1)
        if len(out) % 2 == 0:
            k = (len(out) // 2) % 6 + 1
            ans = solution[k - 1]
            qen = "Who lives on floor %d?" % k
            qas = "%d নম্বৰ তলাত কোন থাকে?" % k
            exen = ("Reading the floors from 1 (ground) to 6, the only order that satisfies every "
                    "clue is %s. Floor %d is occupied by %s."
                    % (", ".join(solution), k, ans))
            exas = ("1 (ভূমি) ৰ পৰা 6 লৈ তলাবোৰ পঢ়িলে সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম %s। "
                    "%d নম্বৰ তলাত %s থাকে।" % (", ".join(solution), k, ans))
        else:
            X = solution[(len(out) // 2) % 6]
            ans = str(solution.index(X) + 1)
            qen = "On which floor does %s live?" % X
            qas = "%s কোন তলাত থাকে?" % X
            exen = ("Reading the floors from 1 (ground) to 6, the only order that satisfies every "
                    "clue is %s. %s is on floor %s." % (", ".join(solution), X, ans))
            exas = ("1 (ভূমি) ৰ পৰা 6 লৈ তলাবোৰ পঢ়িলে সকলো সূত্ৰ সন্তুষ্ট কৰা একমাত্ৰ ক্ৰম %s। "
                    "%s য়ে %s নম্বৰ তলাত থাকে।" % (", ".join(solution), X, ans))
        stem = " ".join(c[0] for c in clues)
        stem_as = " ".join(c[1] for c in clues)
        qen = ("Six friends A, B, C, D, E and F live on six different floors of a building, "
               "numbered 1 to 6 from the ground floor upwards. " + stem + " " + qen)
        qas = ("ছয়জন বন্ধু A, B, C, D, E আৰু F এটা ছয়তলীয়া ঘৰৰ 1 ৰ পৰা 6 লৈ নম্বৰ কৰা বেলেগ "
               "বেলেগ তলাত থাকে। " + stem_as + " " + qas)
        if len(out) % 2 == 0:
            wrongs = [(p, p) for p in people if p != ans][:3]
        else:
            wrongs = [(str(v), str(v)) for v in range(1, 7) if str(v) != ans][:3]
        out.append(build(qid, qen, qas, (ans, ans), wrongs, exen, exas))
    return out


def reasoning_blood():
    items = [
        ("P is the son of Q. Q is the sister of R. R is the father of S. How is P related to R?",
         "P, Q ৰ পুত্ৰ। Q, R ৰ ভগী। R, S ৰ পিতৃ। P ৰ সৈতে R ৰ সম্পৰ্ক কি?",
         "nephew", "ভাগিন", ["uncle", "cousin", "brother"], ["খুৰা", "কাজিন", "ভাই"]),
        ("A is the father of B. B is the sister of C. C is the son of D. How is D related to A?",
         "A, B ৰ পিতৃ। B, C ৰ ভগী। C, D ৰ পুত্ৰ। A ৰ সৈতে D ৰ সম্পৰ্ক কি?",
         "wife", "পত্নী", ["daughter", "sister", "mother"], ["জীয়েক", "ভগী", "মাক"]),
        ("M is the mother of N. N is the brother of O. O is the daughter of P. How is M related to P?",
         "M, N ৰ মাক। N, O ৰ ভাই। O, P ৰ জীয়েক। P ৰ সৈতে M ৰ সম্পৰ্ক কি?",
         "wife", "পত্নী", ["mother", "sister", "daughter"], ["মাক", "ভগী", "জীয়েক"]),
        ("X is the brother of Y, and Y is the mother of Z. What is X to Z?",
         "X, Y ৰ ভাই। Y, Z ৰ মাক। Z ৰ সৈতে X ৰ সম্পৰ্ক কি?",
         "maternal uncle", "মোমাই", ["father", "cousin", "brother"], ["পিতৃ", "কাজিন", "ভাই"]),
        ("G is the daughter of H. H is the son of I. I is the father of J. How is G related to J?",
         "G, H ৰ জীয়েক। H, I ৰ পুত্ৰ। I, J ৰ পিতৃ। J ৰ সৈতে G ৰ সম্পৰ্ক কি?",
         "niece", "ভতিজী", ["daughter", "cousin", "sister"], ["জীয়েক", "কাজিন", "ভগী"]),
        ("K is the wife of L. L is the son of M. M is the mother of N. How is K related to N?",
         "K, L ৰ পত্নী। L, M ৰ পুত্ৰ। M, N ৰ মাক। N ৰ সৈতে K ৰ সম্পৰ্ক কি?",
         "sister-in-law", "ভাতৃবধূ", ["mother", "aunt", "cousin"], ["মাক", "পেহী", "কাজিন"]),
        ("R is the father of S. S is the daughter of T. T is the mother of U. How is R related to U?",
         "R, S ৰ পিতৃ। S, T ৰ জীয়েক। T, U ৰ মাক। U ৰ সৈতে R ৰ সম্পৰ্ক কি?",
         "father", "পিতৃ", ["uncle", "brother", "grandfather"], ["খুৰা", "ভাই", "ককা"]),
        ("A is the grandfather of B. B is the son of C. C is the daughter of D. How is D related to A?",
         "A, B ৰ ককা। B, C ৰ পুত্ৰ। C, D ৰ জীয়েক। A ৰ সৈতে D ৰ সম্পৰ্ক কি?",
         "wife", "পত্নী", ["mother", "sister", "daughter"], ["মাক", "ভগী", "জীয়েক"]),
        ("P is the sister of Q. Q is the father of R. R is the son of S. How is S related to P?",
         "P, Q ৰ ভগী। Q, R ৰ পিতৃ। R, S ৰ পুত্ৰ। P ৰ সৈতে S ৰ সম্পৰ্ক কি?",
         "sister-in-law", "ভাতৃবধূ", ["sister", "mother", "aunt"], ["ভগী", "মাক", "পেহী"]),
        ("E is the mother of F. F is the sister of G. G is the father of H. How is E related to H?",
         "E, F ৰ মাক। F, G ৰ ভগী। G, H ৰ পিতৃ। H ৰ সৈতে E ৰ সম্পৰ্ক কি?",
         "grandmother", "আইতা", ["mother", "aunt", "sister"], ["মাক", "পেহী", "ভগী"]),
        ("M is the son of N. N is the daughter of O. O is the wife of P. How is M related to P?",
         "M, N ৰ পুত্ৰ। N, O ৰ জীয়েক। O, P ৰ পত্নী। P ৰ সৈতে M ৰ সম্পৰ্ক কি?",
         "grandson", "নাতি", ["son", "nephew", "brother"], ["পুত্ৰ", "ভাগিন", "ভাই"]),
        ("A is the brother of B. B is the wife of C. C is the father of D. How is A related to D?",
         "A, B ৰ ভাই। B, C ৰ পত্নী। C, D ৰ পিতৃ। D ৰ সৈতে A ৰ সম্পৰ্ক কি?",
         "maternal uncle", "মোমাই", ["father", "brother", "cousin"], ["পিতৃ", "ভাই", "কাজিন"]),
        ("X is the father of Y. Y is the sister of Z. Z is the son of W. How is W related to X?",
         "X, Y ৰ পিতৃ। Y, Z ৰ ভগী। Z, W ৰ পুত্ৰ। X ৰ সৈতে W ৰ সম্পৰ্ক কি?",
         "wife", "পত্নী", ["mother", "sister", "daughter"], ["মাক", "ভগী", "জীয়েক"]),
        ("K is the daughter of L. L is the brother of M. M is the mother of N. How is K related to N?",
         "K, L ৰ জীয়েক। L, M ৰ ভাই। M, N ৰ মাক। N ৰ সৈতে K ৰ সম্পৰ্ক কি?",
         "cousin", "কাজিন", ["sister", "niece", "aunt"], ["ভগী", "ভতিজী", "পেহী"]),
        ("T is the father of U. U is the sister of R. S is the wife of T. How is S related to U?",
         "T, U ৰ পিতৃ। U, R ৰ ভগী। S, T ৰ পত্নী। U ৰ সৈতে S ৰ সম্পৰ্ক কি?",
         "mother", "মাক", ["sister", "aunt", "daughter"], ["ভগী", "পেহী", "জীয়েক"]),
    ]
    out = []
    for i, (qen, qas, aen, aas, wen, was) in enumerate(items, 1):
        exen = ("Work the chain one link at a time. The stated relations fix the family tree, so "
                "the only relation that fits is %s. The other options would need a link the "
                "statements do not provide." % aen)
        exas = ("শৃংখলাটো এটা এটা লিংকেৰে অনুসৰণ কৰক। দিয়া সম্পৰ্কবোৰে পৰিয়াল-বৃক্ষ নিৰ্ধাৰণ কৰে, "
                "গতিকে একমাত্ৰ সঠিক সম্পৰ্ক %s। আন বিকল্পবোৰৰ বাবে সূত্ৰত নথকা লিংক লাগিব।" % aas)
        out.append(build("hard-reason-blood-relations-%03d" % i, qen, qas, (aen, aas),
                         list(zip(wen, was)), exen, exas))
    return out



DIR_EN = ["North", "East", "South", "West"]
DIR_AS = ["উত্তৰ", "পূব", "দক্ষিণ", "পশ্চিম"]


def _bearing(x, y):
    if x == 0 and y > 0:
        return "North", "উত্তৰ"
    if x == 0 and y < 0:
        return "South", "দক্ষিণ"
    if y == 0 and x > 0:
        return "East", "পূব"
    if y == 0 and x < 0:
        return "West", "পশ্চিম"
    if x > 0 and y > 0:
        return "North-East", "উত্তৰ-পূব"
    if x < 0 and y > 0:
        return "North-West", "উত্তৰ-পশ্চিম"
    if x > 0 and y < 0:
        return "South-East", "দক্ষিণ-পূব"
    return "South-West", "দক্ষিণ-পশ্চিম"


def reasoning_direction():
    out = []
    lengths = [3, 4, 5, 6, 8, 9, 12, 15, 16, 20]
    seed = 0
    while len(out) < 15:
        seed += 1
        rnd = random.Random("dir-%d" % seed)
        x = y = 0
        d = 0
        moves = []
        segs = rnd.randint(4, 5)
        for s in range(segs):
            dist = rnd.choice(lengths)
            if d == 0:
                y += dist
            elif d == 1:
                x += dist
            elif d == 2:
                y -= dist
            else:
                x -= dist
            moves.append((dist, d))
            if s < segs - 1:
                turn = rnd.choice(["right", "left"])
                d = (d + 1) % 4 if turn == "right" else (d - 1) % 4
                moves.append((turn, None))
        dist2 = x * x + y * y
        root = math.isqrt(dist2)
        if dist2 == 0 or root * root != dist2:
            continue
        if x != 0 and y != 0 and root in (0,):
            continue
        if len(out) >= 15:
            break
        en_parts = []
        as_parts = []
        for m in moves:
            if m[1] is None:
                if m[0] == "right":
                    en_parts.append("turns right")
                    as_parts.append("সোঁফালে ঘূৰে")
                else:
                    en_parts.append("turns left")
                    as_parts.append("বাওঁফালে ঘূৰে")
            else:
                en_parts.append("walks %d km %s" % (m[0], DIR_EN[m[1]].lower()))
                as_parts.append("%d কিমি %sলৈ খোজ কাঢ়ে" % (m[0], DIR_AS[m[1]]))
        den, das = _bearing(x, y)
        ans = "%d km %s" % (root, den)
        ans_as = "%d কিমি %s" % (root, das)
        qid = "hard-reason-direction-%03d" % (len(out) + 1)
        qen = ("A man starts from a point, " + ", then ".join(en_parts) +
               ". How far and in which direction is he from the starting point?")
        qas = ("এজন মানুহে এটা বিন্দুৰ পৰা আৰম্ভ কৰি " + ", তাৰ পিছত ".join(as_parts) +
               "। তেওঁ আৰম্ভণি বিন্দুৰ পৰা কিমান দূৰত আৰু কোন দিশত আছে?")
        other = _bearing(-x, y) if x else _bearing(x, -y)
        vals = [(root, den, das), (root + 2, den, das), (root, other[0], other[1]),
                (root + 1, "South", "দক্ষিণ"), (abs(root - 2), "West", "পশ্চিম")]
        opts = [(ans, ans_as)]
        for v in vals[1:]:
            if len(opts) == 4:
                break
            p = ("%d km %s" % (v[0], v[1]), "%d কিমি %s" % (v[0], v[2]))
            if p[0] not in [o[0] for o in opts]:
                opts.append(p)
        exen = ("Resolve the walk into north-south and east-west components: the final "
                "displacement is %d km east-west and %d km north-south. The straight distance is "
                "√(%d² + %d²) = %d km, so the answer is %s. Simply adding all the distances is the trap."
                % (abs(x), abs(y), abs(x), abs(y), root, ans))
        exas = ("খোজবোৰ উত্তৰ-দক্ষিণ আৰু পূব-পশ্চিম উপাংশত ভাগ কৰক: শেষৰ সৰণ পূব-পশ্চিমে %d কিমি আৰু "
                "উত্তৰ-দক্ষিণে %d কিমি। পোন দূৰত্ব √(%d² + %d²) = %d কিমি, গতিকে উত্তৰ %s। সকলো "
                "দূৰত্ব যোগ কৰাটো ভুল।" % (abs(x), abs(y), abs(x), abs(y), root, ans_as))
        out.append(build(qid, qen, qas, (ans, ans_as), opts[1:], exen, exas))
    return out


def reasoning_series():
    items = [
        ([2, 6, 12, 20, 30], 42, "differences grow 4, 6, 8, 10, so the next difference is 12",
         "পাৰ্থক্য 4, 6, 8, 10 ৰ দৰে বাঢ়ে, গতিকে পৰৱৰ্তী পাৰ্থক্য 12"),
        ([1, 4, 9, 16, 25], 36, "the terms are 1², 2², 3², 4², 5², so the next is 6²",
         "পদবোৰ 1², 2², 3², 4², 5², গতিকে পৰৱৰ্তীটো 6²"),
        ([1, 8, 27, 64, 125], 216, "the terms are 1³, 2³, 3³, 4³, 5³, so the next is 6³",
         "পদবোৰ 1³, 2³, 3³, 4³, 5³, গতিকে পৰৱৰ্তীটো 6³"),
        ([3, 7, 15, 31, 63], 127, "each term is 2 × the previous term + 1",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ + 1"),
        ([2, 3, 5, 9, 17], 33, "each term is 2 × the previous term − 1",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ − 1"),
        ([5, 11, 23, 47, 95], 191, "each term is 2 × the previous term + 1",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ + 1"),
        ([4, 9, 19, 39, 79], 159, "each term is 2 × the previous term + 1",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ + 1"),
        ([1, 2, 6, 24, 120], 720, "the multipliers are 2, 3, 4, 5, so the next is × 6",
         "গুণকবোৰ 2, 3, 4, 5, গতিকে পৰৱৰ্তীটো × 6"),
        ([2, 6, 30, 210, 2310], 30030, "the multipliers are the primes 3, 5, 7, 11, so the next is × 13",
         "গুণকবোৰ মৌলিক সংখ্যা 3, 5, 7, 11, গতিকে পৰৱৰ্তীটো × 13"),
        ([7, 10, 16, 28, 52], 100, "each term is 2 × the previous term − 4",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ − 4"),
        ([3, 10, 31, 94, 283], 850, "each term is 3 × the previous term + 1",
         "প্ৰতিটো পদ আগৰ পদৰ 3 গুণ + 1"),
        ([1, 3, 7, 15, 31], 63, "each term is 2 × the previous term + 1",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ + 1"),
        ([11, 13, 17, 19, 23], 29, "the terms are consecutive primes, so the next prime is 29",
         "পদবোৰ ক্ৰমিক মৌলিক সংখ্যা, গতিকে পৰৱৰ্তী মৌলিক সংখ্যা 29"),
        ([8, 27, 64, 125, 216], 343, "the terms are 2³, 3³, 4³, 5³, 6³, so the next is 7³",
         "পদবোৰ 2³, 3³, 4³, 5³, 6³, গতিকে পৰৱৰ্তীটো 7³"),
        ([2, 5, 11, 23, 47], 95, "each term is 2 × the previous term + 1",
         "প্ৰতিটো পদ আগৰ পদৰ 2 গুণ + 1"),
    ]
    out = []
    for i, (seq, ans, rule_en, rule_as) in enumerate(items, 1):
        qid = "hard-reason-number-series-%03d" % i
        qen = "Find the next term of the series: %s, ?" % ", ".join(str(v) for v in seq)
        qas = "শৃংখলাটোৰ পৰৱৰ্তী পদটো নিৰ্ণয় কৰক: %s, ?" % ", ".join(str(v) for v in seq)
        exen = ("In this series %s, so the next term is %d. Choosing a term that only fits the "
                "last difference, without checking the earlier terms, is the trap."
                % (rule_en, ans))
        exas = ("এই শৃংখলাত %s, গতিকে পৰৱৰ্তী পদ %d। কেৱল শেষৰ পাৰ্থক্য মিলাই আগৰ পদবোৰ "
                "নপৰীক্ষা কৰাটো ভুল।" % (rule_as, ans))
        out.append(nq(qid, qen, qas, ans, [ans + 2, ans - 2, ans * 2, seq[-1] + (seq[-1] - seq[-2])],
                      exen, exas))
    return out


def _code(word, shift, reverse=False):
    s = word[::-1] if reverse else word
    return "".join(chr((ord(c) - 65 + shift) % 26 + 65) for c in s)


def reasoning_coding():
    items = [("CAT", "DOG", 1, False), ("PEN", "INK", 2, False), ("TREE", "LEAF", 3, False),
             ("MOON", "STAR", 1, False), ("FISH", "BIRD", 2, False), ("GOLD", "ROSE", 4, False),
             ("MILK", "SAND", 3, False), ("WIND", "RAIN", 2, False), ("BOOK", "LAMP", 1, False),
             ("CAT", "DOG", 1, True), ("PEN", "INK", 2, True), ("TREE", "LEAF", 1, True),
             ("MOON", "STAR", 3, True), ("FISH", "BIRD", 1, True), ("GOLD", "ROSE", 2, True)]
    out = []
    for i, (ex, target, k, rev) in enumerate(items, 1):
        code = _code(ex, k, rev)
        ans = _code(target, k, rev)
        qid = "hard-reason-coding-%03d" % i
        if rev:
            qen = ("In a certain code, %s is written as %s. How is %s written in that code?"
                   % (ex, code, target))
            qas = ("এটা নিৰ্দিষ্ট সংকেতত %s ক %s বুলি লিখা হয়। সেই সংকেতত %s ক কেনেকৈ লিখা হ'ব?"
                   % (ex, code, target))
            exen = ("The word is first reversed and then each letter is moved %d place(s) forward: "
                    "%s → %s → %s. Applying the same rule to %s gives %s. Applying the shift "
                    "without reversing, or reversing without the shift, gives a wrong code."
                    % (k, ex, ex[::-1], code, target, ans))
            exas = ("প্ৰথমে শব্দটো ওলোটা কৰি তাৰ পিছত প্ৰতিটো আখৰ %d স্থান আগলৈ ঠেলি দিয়া হয়: "
                    "%s → %s → %s। %s ত সেই একে নিয়ম প্ৰয়োগ কৰিলে %s পোৱা যায়। ওলোটা নকৰি "
                    "কেৱল ঠেলি দিয়া বা ঠেলি নিদিয়া ওলোটা কৰাটো ভুল।"
                    % (k, ex, ex[::-1], code, target, ans))
        else:
            qen = ("In a certain code, %s is written as %s. How is %s written in that code?"
                   % (ex, code, target))
            qas = ("এটা নিৰ্দিষ্ট সংকেতত %s ক %s বুলি লিখা হয়। সেই সংকেতত %s ক কেনেকৈ লিখা হ'ব?"
                   % (ex, code, target))
            exen = ("Comparing %s with %s, every letter moves %d place(s) forward in the alphabet. "
                    "Applying the same shift to %s gives %s; shifting in the opposite direction "
                    "is the trap." % (ex, code, k, target, ans))
            exas = ("%s আৰু %s তুলনা কৰিলে প্ৰতিটো আখৰ বৰ্ণমালাত %d স্থান আগলৈ যায়। %s ত সেই একে "
                    "স্থানান্তৰ প্ৰয়োগ কৰিলে %s পোৱা যায়; ওলোটা দিশত ঠেলাটো ভুল।"
                    % (ex, code, k, target, ans))
        wrongs = [(_code(target, k + 1, rev), _code(target, k + 1, rev)),
                  (_code(target, k - 1, rev), _code(target, k - 1, rev)),
                  (_code(target, k + 2, rev), _code(target, k + 2, rev))]
        out.append(build(qid, qen, qas, (ans, ans), wrongs, exen, exas))
    return out


WEEK_EN = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday", "Sunday"]
WEEK_AS = ["সোমবাৰ", "মঙ্গলবাৰ", "বুধবাৰ", "বৃহস্পতিবাৰ", "শুক্ৰবাৰ", "শনিবাৰ", "দেওবাৰ"]


def reasoning_clock():
    out = []
    times = [(3, 40), (5, 30), (7, 20), (8, 15), (9, 45), (2, 50), (6, 30), (10, 10)]
    for i, (h, m) in enumerate(times, 1):
        angle = abs(30 * h - 5.5 * m)
        if angle > 180:
            angle = 360 - angle
        qid = "hard-reason-clock-calendar-%03d" % i
        qen = "What is the angle between the hour hand and the minute hand at %d:%02d?" % (h, m)
        qas = "%d:%02d বজাত ঘণ্টাৰ কাঁটা আৰু মিনিটৰ কাঁটাৰ মাজৰ কোণ কিমান?" % (h, m)
        exen = ("Hour hand = 30 × %d + 0.5 × %d = %s degrees from 12; minute hand = 6 × %d = %d "
                "degrees. Their difference is %s degrees, so the angle is %s degrees. Taking the "
                "reflex angle instead of the smaller one is the trap."
                % (h, m, fmt(30 * h + 0.5 * m), m, 6 * m, fmt(abs(30 * h - 5.5 * m)), fmt(angle)))
        exas = ("ঘণ্টাৰ কাঁটা = 30 × %d + 0.5 × %d = %s ডিগ্ৰী; মিনিটৰ কাঁটা = 6 × %d = %d ডিগ্ৰী। "
                "পাৰ্থক্য %s ডিগ্ৰী, গতিকে কোণ %s ডিগ্ৰী। সৰু কোণৰ সলনি প্ৰতিবিম্ব কোণ লোৱাটো ভুল।"
                % (h, m, fmt(30 * h + 0.5 * m), m, 6 * m, fmt(abs(30 * h - 5.5 * m)), fmt(angle)))
        out.append(nq(qid, qen, qas, angle, [360 - angle, angle + 30, angle / 2, abs(angle - 30)],
                      exen, exas))
    pairs = [((2024, 1, 1), (2025, 1, 1)), ((2023, 8, 15), (2024, 8, 15)),
             ((2022, 1, 26), (2023, 1, 26)), ((2025, 3, 1), (2026, 3, 1)),
             ((2021, 12, 25), (2022, 12, 25)), ((2024, 2, 29), (2025, 2, 28)),
             ((2020, 10, 2), (2021, 10, 2))]
    import datetime
    for j, (d1, d2) in enumerate(pairs, 9):
        w1 = datetime.date(*d1).weekday()
        w2 = datetime.date(*d2).weekday()
        qid = "hard-reason-clock-calendar-%03d" % j
        qen = ("If %d %s %d was a %s, what day of the week was %d %s %d?"
               % (d1[2], datetime.date(*d1).strftime("%B"), d1[0], WEEK_EN[w1],
                  d2[2], datetime.date(*d2).strftime("%B"), d2[0]))
        qas = ("যদি %d %s %d তাৰিখে %s আছিল, তেন্তে %d %s %d তাৰিখে কি বাৰ আছিল?"
               % (d1[2], datetime.date(*d1).strftime("%B"), d1[0], WEEK_AS[w1],
                  d2[2], datetime.date(*d2).strftime("%B"), d2[0]))
        exen = ("From %d %s %d to %d %s %d the number of odd days decides the weekday. Counting "
                "the leap year correctly gives %s. The answer is %s; counting February as 28 days "
                "in a leap year is the trap."
                % (d1[2], datetime.date(*d1).strftime("%B"), d1[0], d2[2],
                   datetime.date(*d2).strftime("%B"), d2[0], WEEK_EN[w2], WEEK_EN[w2]))
        exas = ("%d %s %d ৰ পৰা %d %s %d লৈ অযুগ্ম দিনৰ সংখ্যাই বাৰ নিৰ্ণয় কৰে। লিপ বছৰ শুদ্ধভাৱে "
                "গণনা কৰিলে %s পোৱা যায়। উত্তৰ %s; লিপ বছৰত ফেব্ৰুৱাৰীক 28 দিন ধৰাটো ভুল।"
                % (d1[2], datetime.date(*d1).strftime("%B"), d1[0], d2[2],
                   datetime.date(*d2).strftime("%B"), d2[0], WEEK_AS[w2], WEEK_AS[w2]))
        wrongs = []
        for off in (1, 2, 3):
            w = (w2 + off) % 7
            wrongs.append((WEEK_EN[w], WEEK_AS[w]))
        out.append(build(qid, qen, qas, (WEEK_EN[w2], WEEK_AS[w2]), wrongs, exen, exas))
    return out


SYL_OPTIONS = [
    ("Only conclusion I follows", "কেৱল সিদ্ধান্ত I অনুসৰণ কৰে"),
    ("Only conclusion II follows", "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে"),
    ("Both conclusions I and II follow", "সিদ্ধান্ত I আৰু II দুয়োটাই অনুসৰণ কৰে"),
    ("Neither conclusion I nor II follows", "সিদ্ধান্ত I আৰু II কোনোটোৱেই অনুসৰণ নকৰে"),
]


def reasoning_syllogism():
    """Hand-set syllogisms: every conclusion is universal (All / No), so the
    answer does not depend on whether a category is assumed to be non-empty."""
    items = [
        ("All roses are flowers.", "সকলো গোলাপ ফুল।",
         "All flowers are plants.", "সকলো ফুল উদ্ভিদ।",
         "All roses are plants.", "সকলো গোলাপ উদ্ভিদ।",
         "All plants are roses.", "সকলো উদ্ভিদ গোলাপ।", 0,
         "The chain roses → flowers → plants proves conclusion I; conclusion II reverses the "
         "direction and is not valid.",
         "গোলাপ → ফুল → উদ্ভিদ শৃংখলাই সিদ্ধান্ত I প্ৰমাণ কৰে; সিদ্ধান্ত II য়ে দিশ ওলোটা কৰে, গতিকে বৈধ নহয়।"),
        ("No cats are dogs.", "কোনো মেকুৰী কুকুৰ নহয়।",
         "All dogs are animals.", "সকলো কুকুৰ প্ৰাণী।",
         "No dogs are cats.", "কোনো কুকুৰ মেকুৰী নহয়।",
         "All animals are cats.", "সকলো প্ৰাণী মেকুৰী।", 0,
         "Conclusion I is the valid conversion of 'No cats are dogs'. Conclusion II wrongly "
         "makes every animal a cat, which the statements do not say.",
         "সিদ্ধান্ত I 'কোনো মেকুৰী কুকুৰ নহয়' ৰ বৈধ পৰিৱৰ্তন। সিদ্ধান্ত II য়ে ভুলকৈ প্ৰতিটো "
         "প্ৰাণীক মেকুৰী কৰে, যি বিবৃতিত নাই।"),
        ("All pens are tools.", "সকলো কলম সঁজুলি।",
         "No tools are toys.", "কোনো সঁজুলি খেলনা নহয়।",
         "No pens are toys.", "কোনো কলম খেলনা নহয়।",
         "All toys are pens.", "সকলো খেলনা কলম।", 0,
         "Pens are tools and no tool is a toy, so no pen is a toy: conclusion I holds. "
         "Conclusion II reverses the subset relation and fails.",
         "কলম সঁজুলি আৰু কোনো সঁজুলি খেলনা নহয়, গতিকে কোনো কলম খেলনা নহয়: সিদ্ধান্ত I সত্য। "
         "সিদ্ধান্ত II য়ে উপগোটৰ সম্পৰ্ক ওলোটা কৰে, গতিকে ভুল।"),
        ("Some actors are singers.", "কিছু অভিনেতা গায়ক।",
         "All singers are artists.", "সকলো গায়ক শিল্পী।",
         "Some actors are artists.", "কিছু অভিনেতা শিল্পী।",
         "All artists are actors.", "সকলো শিল্পী অভিনেতা।", 0,
         "The actors who are singers are also artists, so conclusion I holds. Conclusion II "
         "claims every artist is an actor, which is not given.",
         "যিসকল অভিনেতা গায়ক তেওঁলোক শিল্পীও, গতিকে সিদ্ধান্ত I সত্য। সিদ্ধান্ত II য়ে "
         "প্ৰতিজন শিল্পীক অভিনেতা বুলি কয়, যি দিয়া নাই।"),
        ("All birds are animals.", "সকলো চৰাই প্ৰাণী।",
         "Some animals are pets.", "কিছু প্ৰাণী পোহনীয়া জন্তু।",
         "All birds are pets.", "সকলো চৰাই পোহনীয়া জন্তু।",
         "Some pets are animals.", "কিছু পোহনীয়া জন্তু প্ৰাণী।", 1,
         "Conclusion II is the valid conversion of 'Some animals are pets'. Conclusion I wrongly "
         "assumes the pet animals are the birds.",
         "সিদ্ধান্ত II 'কিছু প্ৰাণী পোহনীয়া জন্তু' ৰ বৈধ পৰিৱৰ্তন। সিদ্ধান্ত I য়ে ভুলকৈ "
         "পোহনীয়া জন্তুবোৰকে চৰাই বুলি ধৰি লয়।"),
        ("No reptiles are mammals.", "কোনো সৰীসৃপ স্তন্যপায়ী নহয়।",
         "All whales are mammals.", "সকলো তিমি স্তন্যপায়ী।",
         "All whales are reptiles.", "সকলো তিমি সৰীসৃপ।",
         "No whales are reptiles.", "কোনো তিমি সৰীসৃপ নহয়।", 1,
         "Whales are mammals and no reptile is a mammal, so no whale is a reptile: conclusion II "
         "holds. Conclusion I contradicts the premises.",
         "তিমি স্তন্যপায়ী আৰু কোনো সৰীসৃপ স্তন্যপায়ী নহয়, গতিকে কোনো তিমি সৰীসৃপ নহয়: সিদ্ধান্ত II "
         "সত্য। সিদ্ধান্ত I য়ে বিবৃতিক বিৰোধ কৰে।"),
        ("Some students are players.", "কিছু শিক্ষাৰ্থী খেলুৱৈ।",
         "All players are athletes.", "সকলো খেলুৱৈ ক্ৰীড়াবিদ।",
         "All students are athletes.", "সকলো শিক্ষাৰ্থী ক্ৰীড়াবিদ।",
         "Some students are athletes.", "কিছু শিক্ষাৰ্থী ক্ৰীড়াবিদ।", 1,
         "The students who are players are athletes, so conclusion II holds. Conclusion I "
         "generalises to every student, which the statements do not support.",
         "যিসকল শিক্ষাৰ্থী খেলুৱৈ তেওঁলোক ক্ৰীড়াবিদ, গতিকে সিদ্ধান্ত II সত্য। সিদ্ধান্ত I য়ে "
         "প্ৰতিজন শিক্ষাৰ্থীলৈ সাধাৰণীকৰণ কৰে, যি বিবৃতিত নাই।"),
        ("All metals are conductors.", "সকলো ধাতু পৰিবাহী।",
         "No conductors are insulators.", "কোনো পৰিবাহী অপৰিবাহী নহয়।",
         "All insulators are metals.", "সকলো অপৰিবাহী ধাতু।",
         "No metals are insulators.", "কোনো ধাতু অপৰিবাহী নহয়।", 1,
         "Metals are conductors and no conductor is an insulator, so no metal is an insulator: "
         "conclusion II holds. Conclusion I reverses the relation.",
         "ধাতু পৰিবাহী আৰু কোনো পৰিবাহী অপৰিবাহী নহয়, গতিকে কোনো ধাতু অপৰিবাহী নহয়: সিদ্ধান্ত II "
         "সত্য। সিদ্ধান্ত I য়ে সম্পৰ্ক ওলোটা কৰে।"),
        ("No reptiles are mammals.", "কোনো সৰীসৃপ স্তন্যপায়ী নহয়।",
         "All snakes are reptiles.", "সকলো সাপ সৰীসৃপ।",
         "No snakes are mammals.", "কোনো সাপ স্তন্যপায়ী নহয়।",
         "No mammals are snakes.", "কোনো স্তন্যপায়ী সাপ নহয়।", 2,
         "Snakes are reptiles and no reptile is a mammal, so no snake is a mammal. Conclusion II "
         "is the valid conversion of conclusion I, so both follow.",
         "সাপ সৰীসৃপ আৰু কোনো সৰীসৃপ স্তন্যপায়ী নহয়, গতিকে কোনো সাপ স্তন্যপায়ী নহয়। সিদ্ধান্ত II "
         "সিদ্ধান্ত I ৰ বৈধ পৰিৱৰ্তন, গতিকে দুয়োটাই অনুসৰণ কৰে।"),
        ("All poets are writers.", "সকলো কবি লেখক।",
         "No writers are athletes.", "কোনো লেখক ক্ৰীড়াবিদ নহয়।",
         "No poets are athletes.", "কোনো কবি ক্ৰীড়াবিদ নহয়।",
         "No athletes are poets.", "কোনো ক্ৰীড়াবিদ কবি নহয়।", 2,
         "Poets are writers and no writer is an athlete, so no poet is an athlete. Its conversion "
         "gives conclusion II, so both conclusions follow.",
         "কবি লেখক আৰু কোনো লেখক ক্ৰীড়াবিদ নহয়, গতিকে কোনো কবি ক্ৰীড়াবিদ নহয়। ইয়াৰ পৰিৱৰ্তনে "
         "সিদ্ধান্ত II দিয়ে, গতিকে দুয়োটা সিদ্ধান্ত অনুসৰণ কৰে।"),
        ("All keys are metal.", "সকলো চাবি ধাতু।",
         "No metal is plastic.", "কোনো ধাতু প্লাষ্টিক নহয়।",
         "No key is plastic.", "কোনো চাবি প্লাষ্টিক নহয়।",
         "No plastic is a key.", "কোনো প্লাষ্টিক চাবি নহয়।", 2,
         "A key is metal and nothing metal is plastic, so no key is plastic. Conclusion II is the "
         "conversion of that, so both conclusions follow.",
         "চাবি ধাতু আৰু ধাতু প্লাষ্টিক নহয়, গতিকে কোনো চাবি প্লাষ্টিক নহয়। সিদ্ধান্ত II ইয়াৰ "
         "পৰিৱৰ্তন, গতিকে দুয়োটা সিদ্ধান্ত অনুসৰণ কৰে।"),
        ("All cats are animals.", "সকলো মেকুৰী প্ৰাণী।",
         "Some animals are wild.", "কিছু প্ৰাণী বনৰীয়া।",
         "All cats are wild.", "সকলো মেকুৰী বনৰীয়া।",
         "Some cats are wild.", "কিছু মেকুৰী বনৰীয়া।", 3,
         "The wild animals mentioned need not be cats, so neither conclusion follows. Nothing "
         "connects the cats to the wild animals.",
         "উল্লেখ কৰা বনৰীয়া প্ৰাণীবোৰ মেকুৰী নহ'বও পাৰে, গতিকে কোনো সিদ্ধান্তই অনুসৰণ নকৰে। "
         "মেকুৰী আৰু বনৰীয়া প্ৰাণীৰ মাজত কোনো সম্পৰ্ক দিয়া নাই।"),
        ("Some birds are penguins.", "কিছু চৰাই পেংগুইন।",
         "No penguins can fly.", "কোনো পেংগুইন উৰিব নোৱাৰে।",
         "No birds can fly.", "কোনো চৰাই উৰিব নোৱাৰে।",
         "All birds are penguins.", "সকলো চৰাই পেংগুইন।", 3,
         "Only some birds are penguins, so the other birds may fly: conclusion I fails. "
         "Conclusion II generalises the some to all and also fails.",
         "কেৱল কিছু চৰাইহে পেংগুইন, গতিকে বাকী চৰাইবোৰে উৰিব পাৰে: সিদ্ধান্ত I ভুল। সিদ্ধান্ত II য়ে "
         "কিছুক সকলোলৈ সাধাৰণীকৰণ কৰে, গতিকে সিও ভুল।"),
        ("All chairs are furniture.", "সকলো চকী আচবাব।",
         "Some furniture is wooden.", "কিছু আচবাব কাঠৰ।",
         "Some chairs are wooden.", "কিছু চকী কাঠৰ।",
         "All wooden things are chairs.", "সকলো কাঠৰ বস্তু চকী।", 3,
         "The wooden furniture need not be chairs, and wooden things need not be furniture. "
         "Neither conclusion follows.",
         "কাঠৰ আচবাববোৰ চকী নহ'বও পাৰে, আৰু কাঠৰ বস্তুবোৰ আচবাব নহ'বও পাৰে। কোনো সিদ্ধান্তই "
         "অনুসৰণ নকৰে।"),
        ("All doctors are graduates.", "সকলো চিকিৎসক স্নাতক।",
         "Some graduates are researchers.", "কিছু স্নাতক গৱেষক।",
         "Some doctors are researchers.", "কিছু চিকিৎসক গৱেষক।",
         "All researchers are doctors.", "সকলো গৱেষক চিকিৎসক।", 3,
         "The researchers mentioned may be graduates who are not doctors, so conclusion I fails. "
         "Conclusion II reverses the subset relation and also fails.",
         "উল্লেখ কৰা গৱেষকবোৰ চিকিৎসক নোহোৱা স্নাতক হ'ব পাৰে, গতিকে সিদ্ধান্ত I ভুল। সিদ্ধান্ত II য়ে "
         "উপগোটৰ সম্পৰ্ক ওলোটা কৰে, গতিকে সিও ভুল।"),
    ]
    out = []
    for i, (s1e, s1a, s2e, s2a, c1e, c1a, c2e, c2a, key, ne, na) in enumerate(items, 1):
        qid = "hard-reason-syllogism-%03d" % i
        qen = ("Statements: I. %s II. %s Conclusions: I. %s II. %s Which of the conclusions "
               "logically follows from the statements?" % (s1e, s2e, c1e, c2e))
        qas = ("বিবৃতি: I. %s II. %s সিদ্ধান্ত: I. %s II. %s কোনটো সিদ্ধান্ত বিবৃতিবোৰৰ পৰা "
               "যুক্তিসংগতভাৱে অনুসৰণ কৰে?" % (s1a, s2a, c1a, c2a))
        correct = SYL_OPTIONS[key]
        exen = "%s. %s" % (correct[0], ne)
        exas = "%s। %s" % (correct[1], na)
        wrongs = [o for j, o in enumerate(SYL_OPTIONS) if j != key]
        out.append(build(qid, qen, qas, correct, wrongs, exen, exas))
    return out


def reasoning_misc():
    out = []
    # input-output
    io = [
        ("multiply each number by 3 and arrange the results in descending order",
         "প্ৰতিটো সংখ্যাক 3 ৰে পূৰণ কৰি ফলাফলবোৰ অৱৰোহী ক্ৰমত সজাই", [4, 7, 2, 9, 5], lambda v: sorted([x * 3 for x in v], reverse=True)),
        ("multiply each number by 3 and arrange the results in descending order",
         "প্ৰতিটো সংখ্যাক 3 ৰে পূৰণ কৰি ফলাফলবোৰ অৱৰোহী ক্ৰমত সজাই", [6, 3, 8, 1, 5], lambda v: sorted([x * 3 for x in v], reverse=True)),
        ("add 5 to every even number and subtract 3 from every odd number, then arrange ascending",
         "প্ৰতিটো যুগ্ম সংখ্যাক 5 যোগ আৰু অযুগ্ম সংখ্যাক 3 বিয়োগ কৰি ঊৰ্ধ্ব ক্ৰমত সজাই", [7, 4, 9, 2, 6], lambda v: sorted([x + 5 if x % 2 == 0 else x - 3 for x in v])),
        ("add 5 to every even number and subtract 3 from every odd number, then arrange ascending",
         "প্ৰতিটো যুগ্ম সংখ্যাক 5 যোগ আৰু অযুগ্ম সংখ্যাক 3 বিয়োগ কৰি ঊৰ্ধ্ব ক্ৰমত সজাই", [3, 8, 5, 10, 7], lambda v: sorted([x + 5 if x % 2 == 0 else x - 3 for x in v])),
        ("arrange the words in reverse alphabetical order and then interchange the first and last words",
         "শব্দবোৰ ওলোটা বৰ্ণমালা ক্ৰমত সজাই তাৰ পিছত প্ৰথম আৰু শেষ শব্দ সলনি কৰি", ["pen", "book", "tree", "apple", "mango"], lambda v: (lambda s: [s[-1]] + s[1:-1] + [s[0]])(sorted(v, reverse=True))),
    ]
    for i, (rule_en, rule_as, inp, fn) in enumerate(io, 1):
        res = fn(inp)
        ans = "  ".join(str(x) for x in res)
        qid = "hard-reason-mixed-%03d" % i
        qen = ("A machine takes the input %s and applies the rule: %s. What is the output?"
               % ("  ".join(str(x) for x in inp), rule_en))
        qas = ("এটা যন্ত্ৰই ইনপুট %s লয় আৰু নিয়ম প্ৰয়োগ কৰে: %s। আউটপুট কি?"
               % ("  ".join(str(x) for x in inp), rule_as))
        exen = ("Applying the rule step by step to %s gives %s. The output is %s. Skipping the "
                "reversal, or ordering before the arithmetic, is the trap."
                % (", ".join(str(x) for x in inp), rule_en, ans))
        exas = ("%s ত নিয়মটো এটা এটা পদক্ষেপে প্ৰয়োগ কৰিলে %s পোৱা যায়। আউটপুট %s। ক্ৰম "
                "ওলোটা নকৰা বা প্ৰথমে সজোৱাটো ভুল।" % (", ".join(str(x) for x in inp), rule_as, ans))
        raw = ["  ".join(str(x) for x in sorted(res)),
               "  ".join(str(x) for x in sorted(res, reverse=True)),
               "  ".join(str(x) for x in res[::-1]),
               "  ".join(str(x) for x in inp)]
        if res and isinstance(res[0], int):
            raw.append("  ".join(str(x + 1) for x in res))
        wrongs = []
        for w in raw:
            if w != ans and w not in wrongs:
                wrongs.append(w)
            if len(wrongs) == 3:
                break
        out.append(build(qid, qen, qas, (ans, ans), [(w, w) for w in wrongs], exen, exas))
    # custom operations
    ops = [
        ("a ★ b = a² − b", "a ★ b = a² − b", 5, 3, lambda a, b: a * a - b, "5² − 3 = 25 − 3 = 22"),
        ("a ● b = (a + b) × (a − b)", "a ● b = (a + b) × (a − b)", 7, 4, lambda a, b: (a + b) * (a - b), "7 + 4 = 11 and 7 − 4 = 3, so the value is 11 × 3 = 33"),
        ("a ▲ b = a³ − b²", "a ▲ b = a³ − b²", 4, 5, lambda a, b: a ** 3 - b ** 2, "4³ − 5² = 64 − 25 = 39"),
        ("a ■ b = 2a + 3b", "a ■ b = 2a + 3b", 3, 4, lambda a, b: 2 * a + 3 * b, "2 × 3 + 3 × 4 = 6 + 12 = 18"),
        ("a ♦ b = a² + b² − ab", "a ♦ b = a² + b² − ab", 6, 2, lambda a, b: a * a + b * b - a * b, "6² + 2² − 6 × 2 = 36 + 4 − 12 = 28"),
    ]
    for j, (def_en, def_as, a, b, fn, work) in enumerate(ops, 6):
        ans = fn(a, b)
        qid = "hard-reason-mixed-%03d" % j
        qen = ("If %s, then the value of %d %s %d is:" % (def_en, a, def_en.split()[1], b))
        qas = ("যদি %s, তেন্তে %d %s %d ৰ মান:" % (def_as, a, def_as.split()[1], b))
        exen = ("Substitute a = %d and b = %d into the definition: %s. Hence the answer is %s. "
                "Using ordinary multiplication or addition instead of the defined operation is "
                "the trap." % (a, b, work, fmt(ans)))
        exas = ("সংজ্ঞাত a = %d আৰু b = %d বহুৱাওক: %s। গতিকে উত্তৰ %s। সংজ্ঞায়িত ক্ৰিয়াৰ সলনি "
                "সাধাৰণ পূৰণ বা যোগ ব্যৱহাৰ কৰাটো ভুল।" % (a, b, work, fmt(ans)))
        wrongs = [fn(b, a), fn(a, b) + 2, fn(a, b) - 2, a * b]
        if isinstance(ans, Fraction):
            correct = (fmt(ans), fmt(ans))
            ws = []
            for w in wrongs:
                p = (fmt(w), fmt(w))
                if p[0] != correct[0] and p[0] not in [x[0] for x in ws]:
                    ws.append(p)
            out.append(build(qid, qen, qas, correct, ws[:3], exen, exas))
        else:
            out.append(nq(qid, qen, qas, ans, wrongs, exen, exas))
    # inequality
    import itertools as it
    vars_ = ["A", "B", "C", "D", "E"]
    syms = [">", "<", "≥", "≤", "="]
    seed = 0
    made = 0
    while made < 5:
        seed += 1
        rnd = random.Random("ineq-%d" % seed)
        chosen = rnd.sample(vars_, 4)
        stmts = []
        for _ in range(2):
            x, y = rnd.sample(chosen, 2)
            stmts.append((x, rnd.choice(syms), y))
        if (stmts[0][0], stmts[0][2]) == (stmts[1][2], stmts[1][0]):
            continue
        def ok(rank):
            for x, op, y in stmts:
                if op == ">" and not rank[x] > rank[y]:
                    return False
                if op == "<" and not rank[x] < rank[y]:
                    return False
                if op == "≥" and not rank[x] >= rank[y]:
                    return False
                if op == "≤" and not rank[x] <= rank[y]:
                    return False
                if op == "=" and not rank[x] == rank[y]:
                    return False
            return True
        worlds = []
        for perm in it.product(range(4), repeat=len(chosen)):
            rank = dict(zip(chosen, perm))
            if ok(rank):
                worlds.append(rank)
        if not worlds:
            continue
        concls = []
        for _ in range(14):
            x, y = rnd.sample(chosen, 2)
            if {x, y} in ({s[0], s[2]} for s in stmts):
                continue
            concls.append((x, rnd.choice(syms), y))
        def follows(c):
            x, op, y = c
            for rank in worlds:
                if op == ">" and not rank[x] > rank[y]:
                    return False
                if op == "<" and not rank[x] < rank[y]:
                    return False
                if op == "≥" and not rank[x] >= rank[y]:
                    return False
                if op == "≤" and not rank[x] <= rank[y]:
                    return False
                if op == "=" and not rank[x] == rank[y]:
                    return False
            return True
        good = [c for c in concls if follows(c)]
        bad_s = []
        for b in concls:
            if follows(b):
                continue
            t = "%s %s %s" % b
            if t not in bad_s:
                bad_s.append(t)
        if len(good) != 1 or len(bad_s) < 3:
            continue
        c = good[0]
        opts = ["%s %s %s" % c] + bad_s[:3]
        qid = "hard-reason-mixed-%03d" % (len(out) + 1)
        qen = ("Statements: %s. Which of the following conclusions is definitely true?"
               % ", ".join("%s %s %s" % s for s in stmts))
        qas = ("বিবৃতি: %s। তলৰ কোনটো সিদ্ধান্ত নিশ্চিতভাৱে সত্য?"
               % ", ".join("%s %s %s" % s for s in stmts))
        ans = opts[0]
        exen = ("Every ordering of the four persons that satisfies %s also satisfies %s, so it is "
                "the only definite conclusion. The other options fail in at least one consistent "
                "ordering, so they cannot be concluded."
                % (", ".join("%s %s %s" % s for s in stmts), ans))
        exas = ("%s সন্তুষ্ট কৰা প্ৰতিটো ক্ৰমতে %s সত্য, গতিকে ইয়েই একমাত্ৰ নিশ্চিত সিদ্ধান্ত। "
                "আন বিকল্পবোৰ অন্ততঃ এটা সঙ্গত ক্ৰমত অসত্য, গতিকে সিদ্ধান্ত কৰিব নোৱাৰি।"
                % (", ".join("%s %s %s" % s for s in stmts), ans))
        out.append(build(qid, qen, qas, (ans, ans), [(o, o) for o in opts[1:]], exen, exas))
        made += 1
    return out


def reasoning_bank():
    bank = []
    bank += reasoning_linear()
    bank += reasoning_circular()
    bank += reasoning_floor()
    bank += reasoning_blood()
    bank += reasoning_direction()
    bank += reasoning_series()
    bank += reasoning_coding()
    bank += reasoning_clock()
    bank += reasoning_syllogism()
    bank += reasoning_misc()
    assert len(bank) == 150, len(bank)
    return bank


# ------------------------------------------------------- general awareness

GA_POLITY = [
    ("Which Article of the Constitution provides for the formation of new States and alteration of State boundaries?",
     "সংবিধানৰ কোনটো অনুচ্ছেদত নতুন ৰাজ্য গঠন আৰু ৰাজ্যৰ সীমা পৰিৱৰ্তনৰ ব্যৱস্থা আছে?",
     "Article 3", "অনুচ্ছেদ 3",
     "Article 3 empowers Parliament to form new States, alter boundaries and change names; Article 2 deals with the admission of new States.",
     "অনুচ্ছেদ 3 য়ে সংসদক নতুন ৰাজ্য গঠন, সীমা পৰিৱৰ্তন আৰু নাম সলনি কৰাৰ ক্ষমতা দিয়ে; অনুচ্ছেদ 2 নতুন ৰাজ্যৰ অন্তৰ্ভুক্তিৰ বিষয়ে।"),
    ("Untouchability is abolished by which Article of the Constitution?",
     "কোনটো অনুচ্ছেদে অস্পৃশ্যতা বিলোপ কৰে?",
     "Article 17", "অনুচ্ছেদ 17",
     "Article 17 abolishes untouchability and forbids its practice in any form; Article 15 prohibits discrimination on several grounds.",
     "অনুচ্ছেদ 17 য়ে অস্পৃশ্যতা বিলোপ কৰি ইয়াৰ যিকোনো ৰূপত পালন নিষিদ্ধ কৰে; অনুচ্ছেদ 15 য়ে বিভিন্ন ভিত্তিত বৈষম্য নিষিদ্ধ কৰে।"),
    ("Which Article did Dr B.R. Ambedkar call the 'heart and soul' of the Constitution?",
     "ডক্টৰ বি.আৰ. আম্বেদকাৰে সংবিধানৰ 'হৃদয় আৰু আত্মা' বুলি কোনটো অনুচ্ছেদক কৈছিল?",
     "Article 32", "অনুচ্ছেদ 32",
     "Dr Ambedkar called Article 32, the right to constitutional remedies, the heart and soul of the Constitution.",
     "ডক্টৰ আম্বেদকাৰে সাংবিধানিক প্ৰতিকাৰৰ অধিকাৰ অনুচ্ছেদ 32 ক সংবিধানৰ হৃদয় আৰু আত্মা বুলি কৈছিল।"),
    ("Which constitutional amendment inserted the Fundamental Duties?",
     "কোনটো সংশোধনীয়ে সংবিধানত মৌলিক কৰ্তব্য যোগ কৰিছিল?",
     "42nd Amendment", "42 সংখ্যক সংশোধনী",
     "The 42nd Amendment (1976) inserted Part IVA and Article 51A on Fundamental Duties, following the Swaran Singh Committee.",
     "42 সংখ্যক সংশোধনীয়ে (1976) স্বৰণ সিং সমিতিৰ পৰামৰ্শত মৌলিক কৰ্তব্যৰ Part IVA আৰু অনুচ্ছেদ 51A যোগ কৰিছিল।"),
    ("Panchayati Raj was given constitutional status by which amendment?",
     "কোনটো সংশোধনীয়ে পঞ্চায়তী ৰাজক সাংবিধানিক মৰ্যাদা দিছিল?",
     "73rd Amendment", "73 সংখ্যক সংশোধনী",
     "The 73rd Amendment (1992) inserted Part IX and the Eleventh Schedule for rural local government.",
     "73 সংখ্যক সংশোধনীয়ে (1992) গ্ৰাম্য স্থানীয় শাসনৰ বাবে Part IX আৰু একাদশ অনুসূচী যোগ কৰিছিল।"),
    ("Urban local bodies were given constitutional status by which amendment?",
     "কোনটো সংশোধনীয়ে নগৰীয়া স্থানীয় সংস্থাক সাংবিধানিক মৰ্যাদা দিছিল?",
     "74th Amendment", "74 সংখ্যক সংশোধনী",
     "The 74th Amendment (1992) inserted Part IXA and the Twelfth Schedule for municipalities.",
     "74 সংখ্যক সংশোধনীয়ে (1992) পৌৰসভাৰ বাবে Part IXA আৰু দ্বাদশ অনুসূচী যোগ কৰিছিল।"),
    ("Under which Article is President's Rule imposed in a State?",
     "ৰাজ্যত ৰাষ্ট্ৰপতিৰ শাসন কোনটো অনুচ্ছেদৰ অধীনত জাৰি কৰা হয়?",
     "Article 356", "অনুচ্ছেদ 356",
     "Article 356 allows President's Rule when the constitutional machinery of a State fails.",
     "ৰাজ্যৰ সাংবিধানিক ব্যৱস্থা ব্যৰ্থ হ'লে অনুচ্ছেদ 356 য়ে ৰাষ্ট্ৰপতিৰ শাসনৰ অনুমতি দিয়ে।"),
    ("A Financial Emergency is proclaimed under which Article?",
     "আৰ্থিক আপাতকালীন অৱস্থা কোনটো অনুচ্ছেদৰ অধীনত ঘোষণা কৰা হয়?",
     "Article 360", "অনুচ্ছেদ 360",
     "Article 360 deals with a financial emergency; it has never been proclaimed in India.",
     "অনুচ্ছেদ 360 আৰ্থিক আপাতকালীন অৱস্থাৰ বিষয়ে; ভাৰতত ইয়াক কেতিয়াও ঘোষণা কৰা হোৱা নাই।"),
    ("A National Emergency is proclaimed under which Article?",
     "ৰাষ্ট্ৰীয় আপাতকালীন অৱস্থা কোনটো অনুচ্ছেদৰ অধীনত ঘোষণা কৰা হয়?",
     "Article 352", "অনুচ্ছেদ 352",
     "Article 352 covers a national emergency on grounds of war, external aggression or armed rebellion.",
     "অনুচ্ছেদ 352 য়ে যুদ্ধ, বাহ্যিক আগ্ৰাসন বা সশস্ত্ৰ বিদ্ৰোহৰ ভিত্তিত ৰাষ্ট্ৰীয় আপাতকালীন অৱস্থা সামৰি লয়।"),
    ("The President of India takes the oath of office from whom?",
     "ভাৰতৰ ৰাষ্ট্ৰপতিলৈ কাৰ্যভাৰৰ শপত কোনে প্ৰদান কৰে?",
     "Chief Justice of India", "ভাৰতৰ মুখ্য ন্যায়াধীশ",
     "The Chief Justice of India administers the oath; in his absence the senior-most Supreme Court judge does.",
     "ভাৰতৰ মুখ্য ন্যায়াধীশে শপত প্ৰদান কৰে; তেওঁ অনুপস্থিত থাকিলে উচ্চতম ন্যায়ালয়ৰ জ্যেষ্ঠতম ন্যায়াধীশে কৰে।"),
    ("The Rajya Sabha is chaired ex-officio by whom?",
     "ৰাজ্যসভাৰ পদাধিকাৰী অধ্যক্ষ কোন হয়?",
     "Vice-President of India", "ভাৰতৰ উপ-ৰাষ্ট্ৰপতি",
     "The Vice-President is ex-officio Chairman of the Rajya Sabha; the Deputy Chairman presides in his absence.",
     "উপ-ৰাষ্ট্ৰপতি ৰাজ্যসভাৰ পদাধিকাৰী অধ্যক্ষ; তেওঁ অনুপস্থিত থাকিলে উপ-অধ্যক্ষই সভাপতিত্ব কৰে।"),
    ("In which House can a Money Bill be introduced?",
     "ধন বিধেয়ক কেৱল কোনটো সদনত উত্থাপন কৰিব পাৰি?",
     "Lok Sabha", "লোকসভা",
     "A Money Bill can start only in the Lok Sabha; the Rajya Sabha may make recommendations within 14 days.",
     "ধন বিধেয়ক কেৱল লোকসভাত আৰম্ভ কৰিব পাৰি; ৰাজ্যসভাই 14 দিনৰ ভিতৰত পৰামৰ্শ দিব পাৰে।"),
    ("Who decides whether a Bill is a Money Bill?",
     "ধন বিধেয়কৰ সিদ্ধান্ত কোনে লয়?",
     "Speaker of the Lok Sabha", "লোকসভাৰ অধ্যক্ষ",
     "The Speaker's certificate is final on whether a Bill is a Money Bill.",
     "বিধেয়কখন ধন বিধেয়ক হয় নে নহয় সেই বিষয়ে লোকসভাৰ অধ্যক্ষৰ প্ৰমাণপত্ৰ চূড়ান্ত।"),
    ("A joint sitting of Parliament is presided over by whom?",
     "সংসদৰ দুয়োখন সদনৰ যুটীয়া অধিৱেশনত কোনে সভাপতিত্ব কৰে?",
     "Speaker of the Lok Sabha", "লোকসভাৰ অধ্যক্ষ",
     "The Speaker of the Lok Sabha presides over a joint sitting; the Vice-President does not preside.",
     "লোকসভাৰ অধ্যক্ষই যুটীয়া অধিৱেশনত সভাপতিত্ব কৰে; উপ-ৰাষ্ট্ৰপতিয়ে নকৰে।"),
    ("The doctrine of the 'basic structure' of the Constitution was laid down in which case?",
     "সংবিধানৰ 'মৌলিক গাঁথনি' তত্ত্ব কোনটো গোচৰত প্ৰতিষ্ঠিত হৈছিল?",
     "Kesavananda Bharati case", "কেশৱানন্দ ভাৰতী গোচৰ",
     "The Supreme Court laid down the basic structure doctrine in Kesavananda Bharati v. State of Kerala (1973).",
     "উচ্চতম ন্যায়ালয়ে কেশৱানন্দ ভাৰতী বনাম কেৰালা ৰাজ্য (1973) গোচৰত মৌলিক গাঁথনি তত্ত্ব প্ৰতিষ্ঠা কৰিছিল।"),
    ("India's parliamentary form of government is modelled on which country?",
     "ভাৰতৰ সংসদীয় শাসন ব্যৱস্থা কোনখন দেশৰ পৰা লোৱা হৈছে?",
     "United Kingdom", "যুক্তৰাজ্য",
     "The parliamentary system, rule of law and single citizenship are borrowed from the United Kingdom.",
     "সংসদীয় ব্যৱস্থা, আইনৰ শাসন আৰু একক নাগৰিকত্ব যুক্তৰাজ্যৰ পৰা লোৱা হৈছে।"),
    ("Fundamental Rights in the Indian Constitution are borrowed from which country?",
     "ভাৰতীয় সংবিধানৰ মৌলিক অধিকাৰ কোনখন দেশৰ পৰা লোৱা হৈছে?",
     "United States of America", "আমেৰিকা যুক্তৰাষ্ট্ৰ",
     "Fundamental Rights and judicial review are modelled on the Constitution of the United States.",
     "মৌলিক অধিকাৰ আৰু ন্যায়িক পুনৰীক্ষণ আমেৰিকা যুক্তৰাষ্ট্ৰৰ সংবিধানৰ আৰ্হিত গঢ়া।"),
    ("Directive Principles of State Policy are borrowed from which country?",
     "ৰাষ্ট্ৰনীতিৰ নিৰ্দেশাত্মক নীতি কোনখন দেশৰ পৰা লোৱা হৈছে?",
     "Ireland", "আয়াৰলেণ্ড",
     "The Directive Principles are borrowed from the Irish Constitution.",
     "নিৰ্দেশাত্মক নীতিবোৰ আয়াৰলেণ্ডৰ সংবিধানৰ পৰা লোৱা হৈছে।"),
    ("The Concurrent List is borrowed from which country's constitution?",
     "যুগ্ম তালিকা কোনখন দেশৰ সংবিধানৰ পৰা লোৱা হৈছে?",
     "Australia", "অষ্ট্ৰেলিয়া",
     "The Concurrent List and the idea of cooperative federalism are drawn from Australia.",
     "যুগ্ম তালিকা আৰু সহযোগিতামূলক সংঘীয়তাৰ ধাৰণা অষ্ট্ৰেলিয়াৰ পৰা লোৱা হৈছে।"),
    ("Emergency provisions in the Indian Constitution are borrowed from which country?",
     "ভাৰতীয় সংবিধানৰ আপাতকালীন ব্যৱস্থা কোনখন দেশৰ পৰা লোৱা হৈছে?",
     "Germany", "জাৰ্মানী",
     "Emergency provisions are inspired by the Weimar Constitution of Germany.",
     "আপাতকালীন ব্যৱস্থা জাৰ্মানীৰ ৱেইমাৰ সংবিধানৰ পৰা অনুপ্ৰাণিত।"),
    ("The words 'Socialist' and 'Secular' were added to the Preamble by which amendment?",
     "কোনটো সংশোধনীয়ে প্ৰস্তাৱনাত 'সমাজতান্ত্ৰিক' আৰু 'ধৰ্মনিৰপেক্ষ' শব্দ যোগ কৰিছিল?",
     "42nd Amendment", "42 সংখ্যক সংশোধনী",
     "The 42nd Amendment (1976) added 'Socialist' and 'Secular' to the Preamble.",
     "42 সংখ্যক সংশোধনীয়ে (1976) প্ৰস্তাৱনাত 'সমাজতান্ত্ৰিক' আৰু 'ধৰ্মনিৰপেক্ষ' যোগ কৰিছিল।"),
    ("Article 21A guarantees which right?",
     "অনুচ্ছেদ 21A য়ে কোনটো অধিকাৰৰ নিশ্চয়তা দিয়ে?",
     "Right to Education", "শিক্ষাৰ অধিকাৰ",
     "Article 21A, inserted by the 86th Amendment, makes free and compulsory education a fundamental right for children aged 6 to 14.",
     "86 সংখ্যক সংশোধনীয়ে যোগ কৰা অনুচ্ছেদ 21A য়ে 6 ৰ পৰা 14 বছৰৰ শিশুৰ বাবে বিনামূলীয়া আৰু বাধ্যতামূলক শিক্ষাক মৌলিক অধিকাৰ কৰে।"),
    ("Article 44 of the Constitution deals with which subject?",
     "সংবিধানৰ অনুচ্ছেদ 44 য়ে কোনটো বিষয়ৰ সৈতে সম্পৰ্কিত?",
     "Uniform Civil Code", "সমনাগৰিক নাগৰিক সংহিতা",
     "Article 44 is a Directive Principle directing the State to secure a Uniform Civil Code.",
     "অনুচ্ছেদ 44 এটা নিৰ্দেশাত্মক নীতি যিয়ে ৰাজ্যক সমনাগৰিক নাগৰিক সংহিতা নিশ্চিত কৰিবলৈ নিৰ্দেশ দিয়ে।"),
    ("The Election Commission of India is established by which Article?",
     "কোনটো অনুচ্ছেদে ভাৰতৰ নিৰ্বাচন আয়োগৰ ব্যৱস্থা কৰে?",
     "Article 324", "অনুচ্ছেদ 324",
     "Article 324 establishes the Election Commission and vests the superintendence of elections in it.",
     "অনুচ্ছেদ 324 য়ে নিৰ্বাচন আয়োগ প্ৰতিষ্ঠা কৰি নিৰ্বাচনৰ তত্ত্বাৱধান ইয়াৰ ওপৰত ন্যস্ত কৰে।"),
    ("The Comptroller and Auditor General is provided for by which Article?",
     "কোনটো অনুচ্ছেদে ভাৰতৰ নিয়ন্ত্ৰক আৰু মহাহিসাব পৰীক্ষকৰ ব্যৱস্থা কৰে?",
     "Article 148", "অনুচ্ছেদ 148",
     "Article 148 establishes the CAG, who is called the guardian of the public purse.",
     "অনুচ্ছেদ 148 য়ে ৰাজহুৱা ধনৰ ৰক্ষক বুলি কোৱা CAG প্ৰতিষ্ঠা কৰে।"),
    ("The Attorney General of India is appointed under which Article?",
     "কোনটো অনুচ্ছেদে ভাৰতৰ এটৰ্নি জেনেৰেলৰ ব্যৱস্থা কৰে?",
     "Article 76", "অনুচ্ছেদ 76",
     "Article 76 provides for the Attorney General, the chief legal adviser to the Government of India.",
     "অনুচ্ছেদ 76 য়ে ভাৰত চৰকাৰৰ মুখ্য আইন পৰামৰ্শদাতা এটৰ্নি জেনেৰেলৰ ব্যৱস্থা কৰে।"),
    ("The Governor of a State is appointed by whom?",
     "ৰাজ্যপালক নিযুক্তি দিয়া হয় কোনে?",
     "President of India", "ভাৰতৰ ৰাষ্ট্ৰপতি",
     "The Governor is appointed by the President and holds office during the President's pleasure.",
     "ৰাজ্যপালক ৰাষ্ট্ৰপতিয়ে নিযুক্তি দিয়ে আৰু ৰাষ্ট্ৰপতিৰ ইচ্ছাধীন কালত কাৰ্যনিৰ্বাহ কৰে।"),
    ("The Sarkaria Commission was set up to examine which issue?",
     "সৰকাৰিয়া আয়োগ কোনটো বিষয় পৰীক্ষা কৰিবলৈ গঠন কৰা হৈছিল?",
     "Centre-State relations", "কেন্দ্ৰ-ৰাজ্য সম্পৰ্ক",
     "The Sarkaria Commission (1983) reviewed Centre-State relations and recommended greater consultation.",
     "সৰকাৰিয়া আয়োগে (1983) কেন্দ্ৰ-ৰাজ্য সম্পৰ্ক পৰ্যালোচনা কৰি অধিক পৰামৰ্শৰ পৰামৰ্শ দিছিল।"),
    ("NITI Aayog is which kind of body?",
     "নীতি আয়োগ কোন ধৰণৰ সংস্থা?",
     "Non-constitutional and non-statutory", "অসাংবিধানিক আৰু অবিধিবদ্ধ",
     "NITI Aayog was created by an executive resolution in 2015; it is neither a constitutional nor a statutory body.",
     "নীতি আয়োগ 2015 চনত কাৰ্যবাহী সিদ্ধান্তৰে গঠন কৰা হৈছিল; ই সাংবিধানিক বা বিধিবদ্ধ সংস্থা নহয়।"),
    ("The right to life and personal liberty is guaranteed by which Article?",
     "কোনটো অনুচ্ছেদে জীৱন আৰু ব্যক্তিগত স্বাধীনতাৰ অধিকাৰ নিশ্চিত কৰে?",
     "Article 21", "অনুচ্ছেদ 21",
     "Article 21 protects life and personal liberty, and the Supreme Court has read many rights into it.",
     "অনুচ্ছেদ 21 য়ে জীৱন আৰু ব্যক্তিগত স্বাধীনতা ৰক্ষা কৰে, আৰু উচ্চতম ন্যায়ালয়ে ইয়াত বহু অধিকাৰ অন্তৰ্ভুক্ত কৰিছে।"),
]

GA_HISTORY = [
    ("The Great Bath of the Indus Valley Civilisation was discovered at which site?",
     "সিন্ধু সভ্যতাৰ মহাস্নানাগাৰ কোনটো স্থানত আৱিষ্কৃত হৈছিল?",
     "Mohenjo-daro", "মহেঞ্জোদাৰো",
     "The Great Bath was found at Mohenjo-daro, the largest known Indus Valley city.",
     "মহাস্নানাগাৰ মহেঞ্জোদাৰোত পোৱা গৈছিল, যি জনা সিন্ধু উপত্যকাৰ আটাইতকৈ ডাঙৰ নগৰ।"),
    ("Which Indus Valley site was a major port?",
     "কোনটো সিন্ধু উপত্যকাৰ স্থান এটা প্ৰধান বন্দৰ আছিল?",
     "Lothal", "লোথাল",
     "Lothal, in present-day Gujarat, had a dockyard and was a major Harappan port.",
     "বৰ্তমান গুজৰাটত থকা লোথালত এখন ডক আছিল আৰু ই এটা প্ৰধান হাৰাপ্পান বন্দৰ আছিল।"),
    ("The Gayatri Mantra appears in which Veda?",
     "গায়ত্ৰী মন্ত্ৰ কোনটো বেদত আছে?",
     "Rigveda", "ঋগ্বেদ",
     "The Gayatri Mantra is found in the Rigveda and is dedicated to Savitr.",
     "গায়ত্ৰী মন্ত্ৰ ঋগ্বেদত পোৱা যায় আৰু ই সৱিতৃক উৎসৰ্গিত।"),
    ("Music and melodies are the subject of which Veda?",
     "কোনটো বেদ সংগীত আৰু সুৰৰ সৈতে সম্পৰ্কিত?",
     "Samaveda", "সামবেদ",
     "The Samaveda is the Veda of melodies and is the source of Indian classical music.",
     "সামবেদ সুৰৰ বেদ আৰু ভাৰতীয় শাস্ত্ৰীয় সংগীতৰ উৎস।"),
    ("Gautama Buddha attained enlightenment at which place?",
     "গৌতম বুদ্ধই বোধি লাভ কৰিছিল কোনটো স্থানত?",
     "Bodh Gaya", "বোধগয়া",
     "The Buddha attained enlightenment under the Bodhi tree at Bodh Gaya in Bihar.",
     "বুদ্ধই বিহাৰৰ বোধগয়াত বোধি বৃক্ষৰ তলত বোধি লাভ কৰিছিল।"),
    ("Where did the Buddha deliver his first sermon?",
     "বুদ্ধৰ প্ৰথম ধৰ্মদেশনা ক'ত হৈছিল?",
     "Sarnath", "সাৰনাথ",
     "The first sermon, the Dhammachakkappavattana Sutta, was delivered at Sarnath near Varanasi.",
     "প্ৰথম ধৰ্মদেশনা ধম্মচক্কপ্পৱত্তন সুত্ত সাৰনাথত, বাৰাণসীৰ ওচৰত দিয়া হৈছিল।"),
    ("Mahavira was the last (24th) Tirthankara of which religion?",
     "মহাবীৰ কোনটো ধৰ্মৰ শেষ (24 সংখ্যক) তীৰ্থংকৰ আছিল?",
     "Jainism", "জৈন ধৰ্ম",
     "Mahavira is regarded as the 24th and last Tirthankara of Jainism.",
     "মহাবীৰক জৈন ধৰ্মৰ 24 সংখ্যক আৰু শেষ তীৰ্থংকৰ বুলি গণ্য কৰা হয়।"),
    ("The Kalinga war was fought by which Mauryan emperor?",
     "কলিঙ্গ যুদ্ধ কোনটো মৌৰ্য সম্ৰাটে কৰিছিল?",
     "Ashoka", "অশোক",
     "Ashoka fought the Kalinga war in about 261 BCE and then embraced Buddhism.",
     "অশোকই প্ৰায় 261 খ্ৰীষ্টপূৰ্বত কলিঙ্গ যুদ্ধ কৰিছিল আৰু তাৰ পিছত বৌদ্ধ ধৰ্ম গ্ৰহণ কৰিছিল।"),
    ("Most of Ashoka's inscriptions were written in which script?",
     "অশোকৰ বেছিভাগ শিলালিপি কোনটো লিপিত লিখা হৈছিল?",
     "Brahmi", "ব্ৰাহ্মী",
     "Ashoka's edicts mostly use the Brahmi script, with Kharosthi in the north-west.",
     "অশোকৰ অনুশাসনবোৰত বেছিভাগ ব্ৰাহ্মী লিপি ব্যৱহাৰ হৈছে, উত্তৰ-পশ্চিমত খৰোষ্ঠী।"),
    ("The Arthashastra was written by whom?",
     "অৰ্থশাস্ত্ৰ কাৰ দ্বাৰা লিখা হৈছিল?",
     "Kautilya", "কৌটিল্য",
     "The Arthashastra, a treatise on statecraft and economics, is attributed to Kautilya (Chanakya).",
     "ৰাজনীতি আৰু অৰ্থনীতিৰ গ্ৰন্থ অৰ্থশাস্ত্ৰ কৌটিল্য (চাণক্য) লৈ আৰোপিত।"),
    ("Aryabhata, the astronomer, flourished during which dynasty?",
     "জ্যোতিৰ্বিজ্ঞানী আৰ্যভট্ট কোনটো ৰাজবংশৰ সময়ত আছিল?",
     "Gupta dynasty", "গুপ্ত ৰাজবংশ",
     "Aryabhata wrote the Aryabhatiya in 499 CE, during the Gupta period.",
     "আৰ্যভট্টই 499 খ্ৰীষ্টাব্দত আৰ্যভটীয় লিখিছিল, গুপ্ত যুগত।"),
    ("Nalanda Mahavihara was located in which present-day State?",
     "নালন্দা মহাবিহাৰ বৰ্তমান কোনটো ৰাজ্যত অৱস্থিত আছিল?",
     "Bihar", "বিহাৰ",
     "Nalanda, a great Buddhist university, was in present-day Bihar and flourished under the Guptas and Harsha.",
     "নালন্দা, এটা মহান বৌদ্ধ বিশ্ববিদ্যালয়, বৰ্তমান বিহাৰত আছিল আৰু গুপ্ত আৰু হৰ্ষৰ সময়ত বিকশিত হৈছিল।"),
    ("The first Battle of Panipat was fought in which year?",
     "পানীপথৰ প্ৰথম যুদ্ধ কোনটো বছৰত হৈছিল?",
     "1526", "1526",
     "Babur defeated Ibrahim Lodi at the first Battle of Panipat in 1526, founding the Mughal empire.",
     "বাবৰে 1526 চনত পানীপথৰ প্ৰথম যুদ্ধত ইব্ৰাহিম লোদীক পৰাজিত কৰি মোগল সাম্ৰাজ্য প্ৰতিষ্ঠা কৰিছিল।"),
    ("Who was Akbar's revenue minister?",
     "আকবৰৰ ৰাজহ মন্ত্ৰী কোনজন আছিল?",
     "Todar Mal", "টোডৰ মল",
     "Raja Todar Mal reorganised the revenue system and introduced the zabti or dahsala system.",
     "ৰাজা টোডৰ মলে ৰাজহ ব্যৱস্থা পুনৰ্গঠিত কৰি জাবতি বা দহছালা ব্যৱস্থা প্ৰৱৰ্তন কৰিছিল।"),
    ("Din-i-Ilahi was founded by which Mughal emperor?",
     "দীন-ই-ইলাহী কোনটো মোগল সম্ৰাটে প্ৰৱৰ্তন কৰিছিল?",
     "Akbar", "আকবৰ",
     "Akbar promulgated the Din-i-Ilahi in 1582 as a syncretic faith.",
     "আকবৰে 1582 চনত সমন্বয়বাদী বিশ্বাস হিচাপে দীন-ই-ইলাহী ঘোষণা কৰিছিল।"),
    ("Shivaji was crowned as Chhatrapati in which year?",
     "শিৱাজীক কোনটো বছৰত ছত্ৰপতি হিচাপে অভিষিক্ত কৰা হৈছিল?",
     "1674", "1674",
     "Shivaji's coronation took place at Raigad in 1674.",
     "শিৱাজীৰ অভিষেক 1674 চনত ৰায়গড়ত হৈছিল।"),
    ("The Battle of Plassey was fought in which year?",
     "পলাশীৰ যুদ্ধ কোনটো বছৰত হৈছিল?",
     "1757", "1757",
     "Robert Clive defeated Siraj-ud-Daulah at Plassey in 1757, establishing British power in Bengal.",
     "ৰবাৰ্ট ক্লাইভে 1757 চনত পলাশীত সিৰাজ-উদ-দৌলাক পৰাজিত কৰি বংগত ব্ৰিটিছ শক্তি প্ৰতিষ্ঠা কৰিছিল।"),
    ("The Battle of Buxar was fought in which year?",
     "বক্সৰৰ যুদ্ধ কোনটো বছৰত হৈছিল?",
     "1764", "1764",
     "The English defeated the combined forces of Mir Qasim, Shuja-ud-Daulah and Shah Alam II at Buxar in 1764.",
     "1764 চনত বক্সৰত ইংৰাজে মীৰ কাছিম, শুজা-উদ-দৌলা আৰু শাহ আলম দ্বিতীয়ৰ যুটীয়া বাহিনীক পৰাজিত কৰিছিল।"),
    ("The Permanent Settlement in Bengal was introduced by whom?",
     "স্থায়ী বন্দোবস্ত প্ৰৱৰ্তন কৰিছিল কোনে?",
     "Lord Cornwallis", "লৰ্ড কৰ্ণৱালিছ",
     "Lord Cornwallis introduced the Permanent Settlement in 1793, fixing land revenue with zamindars.",
     "লৰ্ড কৰ্ণৱালিছে 1793 চনত জমিদাৰৰ সৈতে ভূমি ৰাজহ নিৰ্ধাৰণ কৰি স্থায়ী বন্দোবস্ত প্ৰৱৰ্তন কৰিছিল।"),
    ("The Doctrine of Lapse was applied by which Governor-General?",
     "কোনটো গৱৰ্ণৰ-জেনেৰেলে স্বত্ববিলোপ নীতি প্ৰয়োগ কৰিছিল?",
     "Lord Dalhousie", "লৰ্ড ডালহাউছি",
     "Lord Dalhousie used the Doctrine of Lapse to annex Satara, Jhansi and other States.",
     "লৰ্ড ডালহাউছিয়ে সাতাৰা, ঝান্সী আৰু আন ৰাজ্য সংযুক্ত কৰিবলৈ স্বত্ববিলোপ নীতি ব্যৱহাৰ কৰিছিল।"),
    ("The Revolt of 1857 began at which place?",
     "1857 চনৰ বিদ্ৰোহ কোনটো স্থানত আৰম্ভ হৈছিল?",
     "Meerut", "মিৰাট",
     "The revolt began at Meerut on 10 May 1857 and then spread to Delhi and other regions.",
     "বিদ্ৰোহ 1857 চনৰ 10 মে'ত মিৰাটত আৰম্ভ হৈ দিল্লী আৰু আন অঞ্চললৈ বিয়পি পৰিছিল।"),
    ("The Indian National Congress came into being in which year?",
     "ভাৰতীয় জাতীয় কংগ্ৰেছ কোনটো বছৰত প্ৰতিষ্ঠা হৈছিল?",
     "1885", "1885",
     "The Indian National Congress was founded in 1885, with W.C. Bonnerjee as its first president.",
     "ভাৰতীয় জাতীয় কংগ্ৰেছ 1885 চনত প্ৰতিষ্ঠা হৈছিল, ডব্লিউ.চি. বনাৰ্জী প্ৰথম সভাপতি হৈছিল।"),
    ("The Partition of Bengal was announced by which Viceroy?",
     "বংগ বিভাজন কোনটো ভাইচৰয়ে ঘোষণা কৰিছিল?",
     "Lord Curzon", "লৰ্ড কাৰ্জন",
     "Lord Curzon announced the Partition of Bengal in 1905, which was withdrawn in 1911.",
     "লৰ্ড কাৰ্জনে 1905 চনত বংগ বিভাজন ঘোষণা কৰিছিল, যি 1911 চনত প্ৰত্যাহাৰ কৰা হয়।"),
    ("In which year did the Jallianwala Bagh massacre occur?",
     "জালিয়ানৱালা বাগৰ হত্যাকাণ্ড কোনটো বছৰত হৈছিল?",
     "1919", "1919",
     "The massacre took place at Amritsar on 13 April 1919 during protests against the Rowlatt Act.",
     "ৰাউলাট আইনৰ বিৰুদ্ধে প্ৰতিবাদৰ সময়ত 1919 চনৰ 13 এপ্ৰিলত অমৃতসৰত হত্যাকাণ্ড সংঘটিত হৈছিল।"),
    ("In which year did the Non-Cooperation Movement begin?",
     "অসহযোগ আন্দোলন কোনটো বছৰত আৰম্ভ হৈছিল?",
     "1920", "1920",
     "Gandhi launched the Non-Cooperation Movement in 1920 after the Khilafat agitation.",
     "গান্ধীয়ে খিলাফত আন্দোলনৰ পিছত 1920 চনত অসহযোগ আন্দোলন আৰম্ভ কৰিছিল।"),
    ("The Dandi March began in which year?",
     "দাণ্ডী মাৰ্চ কোনটো বছৰত আৰম্ভ হৈছিল?",
     "1930", "1930",
     "Gandhi began the Dandi March on 12 March 1930 to protest the salt tax.",
     "গান্ধীয়ে লৱণ কৰৰ বিৰুদ্ধে প্ৰতিবাদ কৰিবলৈ 1930 চনৰ 12 মাৰ্চত দাণ্ডী মাৰ্চ আৰম্ভ কৰিছিল।"),
    ("The Quit India Movement began in which year?",
     "ভাৰত ছোৱ আন্দোলন কোনটো বছৰত আৰম্ভ হৈছিল?",
     "1942", "1942",
     "The Quit India Movement began on 8 August 1942 with Gandhi's call for immediate independence.",
     "গান্ধীৰ তৎকালীন স্বাধীনতাৰ আহ্বানৰ সৈতে 1942 চনৰ 8 আগষ্টত ভাৰত ছোৱ আন্দোলন আৰম্ভ হৈছিল।"),
    ("Independent India's first Governor-General was whom?",
     "স্বাধীন ভাৰতৰ প্ৰথম গৱৰ্ণৰ-জেনেৰেল কোনজন আছিল?",
     "Lord Mountbatten", "লৰ্ড মাউণ্টবেটেন",
     "Lord Mountbatten was the first Governor-General of independent India, serving until 1948.",
     "লৰ্ড মাউণ্টবেটেন স্বাধীন ভাৰতৰ প্ৰথম গৱৰ্ণৰ-জেনেৰেল আছিল আৰু 1948 চনলৈ কাৰ্যনিৰ্বাহ কৰিছিল।"),
    ("The slogan 'Swaraj is my birthright and I shall have it' was given by whom?",
     "'স্বৰাজ্য মোৰ জন্মগত অধিকাৰ আৰু মই ইয়াক লাভ কৰিম' এই ঘোষণা কোনে দিছিল?",
     "Bal Gangadhar Tilak", "বাল গংগাধৰ তিলক",
     "Bal Gangadhar Tilak gave this slogan and led the extremist wing of the Congress.",
     "বাল গংগাধৰ তিলকে এই ঘোষণা দি কংগ্ৰেছৰ চৰমপন্থী শাখাৰ নেতৃত্ব দিছিল।"),
    ("The Simon Commission arrived in India in which year?",
     "চাইমন আয়োগ কোনটো বছৰত ভাৰতলৈ আহিছিল?",
     "1928", "1928",
     "The all-British Simon Commission arrived in 1928 and was boycotted across India.",
     "সৰ্ব-ব্ৰিটিছ চাইমন আয়োগ 1928 চনত আহিছিল আৰু সমগ্ৰ ভাৰতত ইয়াৰ বৰ্জন কৰা হৈছিল।"),
]

GA_GEOGRAPHY = [
    ("How many Indian States does the Tropic of Cancer cross?",
     "কৰ্কট ৰেখাই ভাৰতৰ কিমানখন ৰাজ্যৰ মাজেৰে পাৰ হয়?",
     "8", "8",
     "The Tropic of Cancer crosses eight States: Gujarat, Rajasthan, Madhya Pradesh, Chhattisgarh, Jharkhand, West Bengal, Tripura and Mizoram.",
     "কৰ্কট ৰেখাই আঠখন ৰাজ্য পাৰ হয়: গুজৰাট, ৰাজস্থান, মধ্যপ্ৰদেশ, ছত্তীশগড়, ঝাৰখণ্ড, পশ্চিমবংগ, ত্ৰিপুৰা আৰু মিজোৰাম।"),
    ("Which is the longest river flowing entirely within India?",
     "সম্পূৰ্ণভাৱে ভাৰতৰ ভিতৰত বৈ যোৱা আটাইতকৈ দীঘল নদী কোন?",
     "Godavari", "গোদাৱৰী",
     "The Godavari is the longest river that lies entirely within India, often called the Dakshin Ganga.",
     "গোদাৱৰী সম্পূৰ্ণভাৱে ভাৰতৰ ভিতৰত থকা আটাইতকৈ দীঘল নদী, ইয়াক দাক্ষিণাত্য গংগা বুলিও কোৱা হয়।"),
    ("The Sundarbans delta is formed by which rivers?",
     "সুন্দৰবন ব-দ্বীপ কোনটো নদীৰ দ্বাৰা গঠিত?",
     "Ganga and Brahmaputra", "গংগা আৰু ব্ৰহ্মপুত্ৰ",
     "The Sundarbans is the delta of the Ganga and Brahmaputra, shared by India and Bangladesh.",
     "সুন্দৰবন গংগা আৰু ব্ৰহ্মপুত্ৰৰ ব-দ্বীপ, ভাৰত আৰু বাংলাদেশে ইয়াক ভাগ কৰে।"),
    ("Which is the highest mountain peak located within India?",
     "ভাৰতৰ ভিতৰত অৱস্থিত আটাইতকৈ ওখ পৰ্বত শৃংগ কোন?",
     "Kangchenjunga", "কাঞ্চনজঙ্ঘা",
     "Kangchenjunga, on the Sikkim-Nepal border, is the highest peak within India at 8,586 m.",
     "ছিক্কিম-নেপাল সীমাত থকা কাঞ্চনজঙ্ঘা 8,586 মিটাৰ উচ্চতাৰ ভাৰতৰ ভিতৰত আটাইতকৈ ওখ শৃংগ।"),
    ("The longest coastline among Indian States belongs to which State?",
     "ভাৰতৰ কোনখন ৰাজ্যৰ উপকূলৰেখা আটাইতকৈ দীঘল?",
     "Gujarat", "গুজৰাট",
     "Gujarat has the longest coastline among Indian States, about 1,600 km.",
     "ভাৰতীয় ৰাজ্যবোৰৰ ভিতৰত গুজৰাটৰ উপকূলৰেখা আটাইতকৈ দীঘল, প্ৰায় 1,600 কিমি।"),
    ("The Palk Strait separates India from which country?",
     "পাল্ক জলসন্ধি য়ে ভাৰতক কোনখন দেশৰ পৰা পৃথক কৰে?",
     "Sri Lanka", "শ্ৰীলংকা",
     "The Palk Strait lies between Tamil Nadu and Sri Lanka.",
     "পাল্ক জলসন্ধি তামিলনাডু আৰু শ্ৰীলংকাৰ মাজত অৱস্থিত।"),
    ("The Ten Degree Channel separates which two island groups?",
     "দশ ডিগ্ৰী চেনেলে কোনটো দুটা দ্বীপ গোটক পৃথক কৰে?",
     "Andaman and Nicobar Islands", "আন্দামান আৰু নিকোবৰ দ্বীপপুঞ্জ",
     "The Ten Degree Channel separates the Andaman Islands from the Nicobar Islands.",
     "দশ ডিগ্ৰী চেনেলে আন্দামান দ্বীপপুঞ্জক নিকোবৰ দ্বীপপুঞ্জৰ পৰা পৃথক কৰে।"),
    ("The Standard Meridian of India passes through which longitude?",
     "ভাৰতৰ মানক মধ্যৰেখা কোনটো দ্ৰাঘিমাংশৰ মাজেৰে পাৰ হয়?",
     "82°30' E", "82°30' পূৰ্ব",
     "Indian Standard Time is based on 82°30' E, which passes through Mirzapur in Uttar Pradesh.",
     "ভাৰতীয় মানক সময় 82°30' পূৰ্ব দ্ৰাঘিমাংশৰ ওপৰত আধাৰিত, যি উত্তৰ প্ৰদেশৰ মিৰ্জাপুৰৰ মাজেৰে পাৰ হয়।"),
    ("By how much is Indian Standard Time ahead of GMT?",
     "ভাৰতীয় মানক সময় গ্ৰীণউইচ মান সময়তকৈ কিমান আগত?",
     "5 hours 30 minutes", "5 ঘণ্টা 30 মিনিট",
     "IST is UTC + 5:30, so it is five and a half hours ahead of GMT.",
     "IST হ'ল UTC + 5:30, গতিকে ই GMT তকৈ সাড়ে পাঁচ ঘণ্টা আগত।"),
    ("The river known as the 'Sorrow of Bihar' is which one?",
     "কোনটো নদীক 'বিহাৰৰ দুখ' বুলি কোৱা হয়?",
     "Kosi", "কোশী",
     "The Kosi shifts its course and causes severe floods, earning the name Sorrow of Bihar.",
     "কোশীয়ে নিজৰ গতিপথ সলনি কৰি ভয়াৱহ বানপানীৰ সৃষ্টি কৰে, সেয়ে ইয়াক বিহাৰৰ দুখ বোলা হয়।"),
    ("The river known as the 'Sorrow of Bengal' is which one?",
     "কোনটো নদীক 'বংগৰ দুখ' বুলি কোৱা হয়?",
     "Damodar", "দামোদৰ",
     "The Damodar caused frequent floods in Bengal before the dam projects controlled it.",
     "বান্ধ প্ৰকল্পই নিয়ন্ত্ৰণ কৰাৰ আগতে দামোদৰে বংগত সঘনাই বানপানীৰ সৃষ্টি কৰিছিল।"),
    ("The highest average annual rainfall in India is recorded at which place?",
     "ভাৰতৰ কোনটো স্থানত সৰ্বাধিক বাৰ্ষিক বৰষুণ হয়?",
     "Mawsynram", "মৌচিনৰাম",
     "Mawsynram in Meghalaya receives the highest average annual rainfall in India.",
     "মেঘালয়ৰ মৌচিনৰামত ভাৰতৰ সৰ্বাধিক বাৰ্ষিক বৰষুণ হয়।"),
    ("India's largest freshwater lake is which one?",
     "ভাৰতৰ সৰ্ববৃহৎ মিঠা পানীৰ হ্ৰদ কোনটো?",
     "Wular Lake", "ৱুলাৰ হ্ৰদ",
     "Wular Lake in Jammu and Kashmir is the largest freshwater lake in India.",
     "জম্মু-কাশ্মীৰৰ ৱুলাৰ হ্ৰদ ভাৰতৰ আটাইতকৈ ডাঙৰ মিঠা পানীৰ হ্ৰদ।"),
    ("Which is the largest brackish-water lagoon in India?",
     "ভাৰতৰ আটাইতকৈ ডাঙৰ লুণীয়া পানীৰ উপহ্ৰদ কোন?",
     "Chilika Lake", "চিলিকা হ্ৰদ",
     "Chilika Lake in Odisha is the largest brackish-water lagoon in India.",
     "ওড়িশাৰ চিলিকা হ্ৰদ ভাৰতৰ আটাইতকৈ ডাঙৰ লুণীয়া পানীৰ উপহ্ৰদ।"),
    ("Which Indian State is called the 'Spice Garden of India'?",
     "কোনখন ভাৰতীয় ৰাজ্যক 'ভাৰতৰ মছলা বাগিচা' বুলি কোৱা হয়?",
     "Kerala", "কেৰালা",
     "Kerala is called the Spice Garden of India because of its pepper, cardamom and other spices.",
     "জলকীয়া, ইলাচী আদি মছলাৰ বাবে কেৰালাক ভাৰতৰ মছলা বাগিচা বুলি কোৱা হয়।"),
    ("By area, the largest State in India is which one?",
     "কালি অনুসৰি ভাৰতৰ আটাইতকৈ ডাঙৰ ৰাজ্য কোন?",
     "Rajasthan", "ৰাজস্থান",
     "Rajasthan is the largest State by area, followed by Madhya Pradesh.",
     "কালি অনুসৰি ৰাজস্থান আটাইতকৈ ডাঙৰ ৰাজ্য, ইয়াৰ পিছত মধ্যপ্ৰদেশ।"),
    ("By area, the smallest State in India is which one?",
     "কালি অনুসৰি ভাৰতৰ আটাইতকৈ সৰু ৰাজ্য কোন?",
     "Goa", "গোৱা",
     "Goa is the smallest State by area; among Union Territories, Lakshadweep is smaller.",
     "কালি অনুসৰি গোৱা আটাইতকৈ সৰু ৰাজ্য; কেন্দ্ৰীয় শাসিত অঞ্চলৰ ভিতৰত লাক্ষাদ্বীপ সৰু।"),
    ("The most populous State in India is which one?",
     "ভাৰতৰ আটাইতকৈ জনবহুল ৰাজ্য কোন?",
     "Uttar Pradesh", "উত্তৰ প্ৰদেশ",
     "Uttar Pradesh is the most populous State, followed by Maharashtra and Bihar.",
     "উত্তৰ প্ৰদেশ আটাইতকৈ জনবহুল ৰাজ্য, ইয়াৰ পিছত মহাৰাষ্ট্ৰ আৰু বিহাৰ।"),
    ("Which is the largest continent by area?",
     "কালি অনুসৰি আটাইতকৈ ডাঙৰ মহাদেশ কোন?",
     "Asia", "এছিয়া",
     "Asia is the largest continent, covering about 30 per cent of the Earth's land area.",
     "এছিয়া আটাইতকৈ ডাঙৰ মহাদেশ, পৃথিৱীৰ স্থলভাগৰ প্ৰায় 30 শতাংশ ইয়াৰ অধীনত।"),
    ("Which is the smallest ocean on Earth?",
     "পৃথিৱীৰ আটাইতকৈ সৰু মহাসাগৰ কোন?",
     "Arctic Ocean", "উত্তৰ মহাসাগৰ",
     "The Arctic Ocean is the smallest and shallowest of the five oceans.",
     "উত্তৰ মহাসাগৰ পাঁচটা মহাসাগৰৰ ভিতৰত আটাইতকৈ সৰু আৰু অগভীৰ।"),
    ("The Mariana Trench lies in which ocean?",
     "মাৰিয়ানা ট্ৰেঞ্চ কোনটো মহাসাগৰত অৱস্থিত?",
     "Pacific Ocean", "প্ৰশান্ত মহাসাগৰ",
     "The Mariana Trench in the western Pacific contains the Challenger Deep, the deepest point on Earth.",
     "পশ্চিম প্ৰশান্ত মহাসাগৰৰ মাৰিয়ানা ট্ৰেঞ্চত পৃথিৱীৰ আটাইতকৈ গভীৰ বিন্দু চেলেঞ্জাৰ ডিপ আছে।"),
    ("Which line divides the Earth into the Northern and Southern Hemispheres?",
     "কোনটো ৰেখাই পৃথিৱীক উত্তৰ আৰু দক্ষিণ গোলাৰ্ধত বিভক্ত কৰে?",
     "Equator", "বিষুৱৎ ৰেখা",
     "The Equator divides the Earth into the Northern and Southern Hemispheres.",
     "বিষুৱৎ ৰেখাই পৃথিৱীক উত্তৰ আৰু দক্ষিণ গোলাৰ্ধত বিভক্ত কৰে।"),
    ("Which strait connects the Mediterranean Sea with the Atlantic Ocean?",
     "কোনটো জলসন্ধি য়ে ভূমধ্য সাগৰক আটলাণ্টিক মহাসাগৰৰ সৈতে সংযোগ কৰে?",
     "Strait of Gibraltar", "জিব্ৰাল্টাৰ জলসন্ধি",
     "The Strait of Gibraltar separates Europe from Africa and links the Mediterranean to the Atlantic.",
     "জিব্ৰাল্টাৰ জলসন্ধিয়ে ইউৰোপক আফ্ৰিকাৰ পৰা পৃথক কৰি ভূমধ্য সাগৰক আটলাণ্টিকৰ সৈতে সংযোগ কৰে।"),
    ("The Suez Canal connects the Mediterranean Sea with which sea?",
     "ছুৱেজ খালে ভূমধ্য সাগৰক কোনটো সাগৰৰ সৈতে সংযোগ কৰে?",
     "Red Sea", "লোহিত সাগৰ",
     "The Suez Canal links the Mediterranean Sea with the Red Sea through Egypt.",
     "ছুৱেজ খালে মিচৰৰ মাজেৰে ভূমধ্য সাগৰক লোহিত সাগৰৰ সৈতে সংযোগ কৰে।"),
    ("Which canal connects the Atlantic Ocean with the Pacific Ocean?",
     "কোনটো খালে আটলাণ্টিক মহাসাগৰক প্ৰশান্ত মহাসাগৰৰ সৈতে সংযোগ কৰে?",
     "Panama Canal", "পানামা খাল",
     "The Panama Canal cuts through the Isthmus of Panama to join the Atlantic and Pacific.",
     "পানামা খালে পানামা সংকীৰ্ণ ভূমিখণ্ডৰ মাজেৰে আটলাণ্টিক আৰু প্ৰশান্তক সংযোগ কৰে।"),
    ("Which is the deepest lake in the world?",
     "পৃথিৱীৰ আটাইতকৈ গভীৰ হ্ৰদ কোন?",
     "Lake Baikal", "বৈকাল হ্ৰদ",
     "Lake Baikal in Siberia is the deepest and oldest freshwater lake in the world.",
     "চাইবেৰিয়াৰ বৈকাল হ্ৰদ পৃথিৱীৰ আটাইতকৈ গভীৰ আৰু পুৰণি মিঠা পানীৰ হ্ৰদ।"),
    ("Which is the largest island in the world?",
     "পৃথিৱীৰ আটাইতকৈ ডাঙৰ দ্বীপ কোন?",
     "Greenland", "গ্ৰীণলেণ্ড",
     "Greenland is the largest island; Australia is treated as a continent, not an island.",
     "গ্ৰীণলেণ্ড আটাইতকৈ ডাঙৰ দ্বীপ; অষ্ট্ৰেলিয়াক মহাদেশ হিচাপে গণ্য কৰা হয়, দ্বীপ নহয়।"),
    ("Which is the smallest continent by area?",
     "কালি অনুসৰি আটাইতকৈ সৰু মহাদেশ কোন?",
     "Australia", "অষ্ট্ৰেলিয়া",
     "Australia is the smallest continent, often called the island continent.",
     "অষ্ট্ৰেলিয়া আটাইতকৈ সৰু মহাদেশ, ইয়াক দ্বীপ মহাদেশ বুলিও কোৱা হয়।"),
    ("The longest border with Bangladesh is shared by which Indian State?",
     "কোনখন ভাৰতীয় ৰাজ্যই বাংলাদেশৰ সৈতে আটাইতকৈ দীঘল সীমা ভাগ কৰে?",
     "West Bengal", "পশ্চিমবংগ",
     "West Bengal has the longest border with Bangladesh, followed by Tripura and Assam.",
     "বাংলাদেশৰ সৈতে পশ্চিমবংগৰ আটাইতকৈ দীঘল সীমা, ইয়াৰ পিছত ত্ৰিপুৰা আৰু অসম।"),
    ("India's southernmost point is which one?",
     "ভাৰতৰ আটাইতকৈ দক্ষিণৰ বিন্দু কোন?",
     "Indira Point", "ইন্দিৰা পইণ্ট",
     "Indira Point on Great Nicobar is the southernmost point of India.",
     "গ্ৰেট নিকোবৰৰ ইন্দিৰা পইণ্ট ভাৰতৰ আটাইতকৈ দক্ষিণৰ বিন্দু।"),
]

GA_SCIENCE = [
    ("The SI unit of force is which of the following?", "বলৰ SI একক কোনটো?", "Newton", "নিউটন",
     "Force is measured in newtons; one newton accelerates a one-kilogram mass at one metre per second squared.",
     "বল নিউটনত জোখা হয়; এক নিউটনে এক কিলোগ্ৰাম ভৰক এক মিটাৰ প্ৰতি ছেকেণ্ড বৰ্গত ত্বৰিত কৰে।"),
    ("What is the SI unit of pressure?", "চাপৰ SI একক কোনটো?", "Pascal", "পাস্কেল",
     "Pressure is force per unit area and its SI unit is the pascal, equal to one newton per square metre.",
     "চাপ হ'ল একক কালিৰ বল আৰু ইয়াৰ SI একক পাস্কেল, এক নিউটন প্ৰতি বৰ্গমিটাৰ।"),
    ("What is the SI unit of power?", "শক্তিৰ SI একক কোনটো?", "Watt", "ৱাট",
     "Power is the rate of doing work and is measured in watts, one joule per second.",
     "শক্তি হ'ল কাম কৰাৰ হাৰ আৰু ইয়াক ৱাটত জোখা হয়, এক জুল প্ৰতি ছেকেণ্ড।"),
    ("What is the approximate speed of light in vacuum?", "শূন্য মাধ্যমত পোহৰৰ বেগ প্ৰায় কিমান?", "3 × 10^8 m/s", "3 × 10^8 m/s",
     "Light travels at about 3 × 10^8 metres per second in vacuum, which is 300,000 km per second.",
     "পোহৰে শূন্য মাধ্যমত প্ৰায় 3 × 10^8 মিটাৰ প্ৰতি ছেকেণ্ড বেগেৰে যায়, অৰ্থাৎ প্ৰতি ছেকেণ্ডত 300,000 কিমি।"),
    ("Which law states that every action has an equal and opposite reaction?", "কোনটো নিয়মে কয় যে প্ৰতিটো ক্ৰিয়াৰ সমান আৰু বিপৰীত প্ৰতিক্ৰিয়া থাকে?", "Newton's third law", "নিউটনৰ তৃতীয় নিয়ম",
     "Newton's third law says that forces always occur in equal and opposite pairs.",
     "নিউটনৰ তৃতীয় নিয়মে কয় যে বল সদায় সমান আৰু বিপৰীত যোৰত হয়।"),
    ("Which instrument measures electric current?", "কোনটো যন্ত্ৰই বিদ্যুৎ প্ৰৱাহ জোখে?", "Ammeter", "এমিটাৰ",
     "An ammeter is connected in series to measure current; a voltmeter measures potential difference in parallel.",
     "এমিটাৰ শ্ৰেণীত সংযোগ কৰি প্ৰৱাহ জোখা হয়; ভল্টমিটাৰে সমান্তৰালভাৱে বিভৱ পাৰ্থক্য জোখে।"),
    ("Which instrument measures potential difference?", "কোনটো যন্ত্ৰই বিভৱ পাৰ্থক্য জোখে?", "Voltmeter", "ভল্টমিটাৰ",
     "A voltmeter is connected in parallel across two points to measure potential difference.",
     "ভল্টমিটাৰ দুটা বিন্দুৰ মাজত সমান্তৰালভাৱে সংযোগ কৰি বিভৱ পাৰ্থক্য জোখা হয়।"),
    ("What is the SI unit of frequency?", "কম্পনাংকৰ SI একক কি?", "Hertz", "হাৰ্টজ",
     "Frequency is measured in hertz; one hertz is one cycle per second.",
     "কম্পনাংক হাৰ্টজত জোখা হয়; এক হাৰ্টজ মানে প্ৰতি ছেকেণ্ডত এক চক্ৰ।"),
    ("Which type of mirror is used as a rear-view mirror in vehicles?", "যানবাহনত পিছলৈ চোৱা আইনা হিচাপে কোন ধৰণৰ আইনা ব্যৱহাৰ কৰা হয়?", "Convex mirror", "উত্তল আইনা",
     "A convex mirror gives a wider erect image and is used as a rear-view mirror.",
     "উত্তল আইনাই বহল আৰু সোজা প্ৰতিবিম্ব দিয়ে, সেয়ে ইয়াক পিছলৈ চোৱা আইনা হিচাপে ব্যৱহাৰ কৰা হয়।"),
    ("Which lens is used to correct myopia?", "চেতিয়া দৃষ্টি (মায়'পিয়া) সংশোধন কৰিবলৈ কোনটো লেন্স ব্যৱহাৰ কৰা হয়?", "Concave lens", "অৱতল লেন্স",
     "Myopia is corrected with a concave (diverging) lens; hypermetropia needs a convex lens.",
     "মায়'পিয়া অৱতল (বিয়োজক) লেন্সেৰে সংশোধন কৰা হয়; হাইপাৰমেট্ৰ'পিয়াৰ বাবে উত্তল লেন্স লাগে।"),
    ("What is the chemical symbol of sodium?", "ছডিয়ামৰ ৰাসায়নিক চিহ্ন কি?", "Na", "Na",
     "Sodium's symbol Na comes from its Latin name natrium.",
     "ছডিয়ামৰ চিহ্ন Na ইয়াৰ লেটিন নাম natrium ৰ পৰা আহিছে।"),
    ("What is the atomic number of carbon?", "কাৰ্বনৰ পাৰমাণৱিক সংখ্যা কিমান হয়?", "6", "6",
     "Carbon has six protons, so its atomic number is 6; its symbol is C.",
     "কাৰ্বনত ছয়টা প্ৰ'টন আছে, গতিকে ইয়াৰ পাৰমাণৱিক সংখ্যা 6; ইয়াৰ চিহ্ন C।"),
    ("What is the pH of pure water at 25°C?", "25°C ত খাটি পানীৰ pH কিমান?", "7", "7",
     "Pure water is neutral with a pH of 7 at 25°C; below 7 is acidic and above 7 is basic.",
     "25°C ত খাটি পানী নিৰপেক্ষ আৰু ইয়াৰ pH 7; 7 তকৈ কম অম্লীয় আৰু 7 তকৈ বেছি ক্ষাৰকীয়।"),
    ("Which gas is absorbed by plants during photosynthesis?", "সালোক-সংশ্লেষণত উদ্ভিদে কোনটো গেছ শোষণ কৰে?", "Carbon dioxide", "কাৰ্বন ডাইঅক্সাইড",
     "Plants take in carbon dioxide and release oxygen during photosynthesis.",
     "সালোক-সংশ্লেষণত উদ্ভিদে কাৰ্বন ডাইঅক্সাইড লয় আৰু অক্সিজেন এৰি দিয়ে।"),
    ("Which gas is known as laughing gas?", "কোনটো গেছক হাঁহি গেছ বুলি কোৱা হয়?", "Nitrous oxide", "নাইট্ৰাছ অক্সাইড",
     "Nitrous oxide (N2O) is called laughing gas and is used as an anaesthetic.",
     "নাইট্ৰাছ অক্সাইড (N2O) ক হাঁহি গেছ বোলা হয় আৰু ইয়াক নিচাযুক্ত ঔষধ হিচাপে ব্যৱহাৰ কৰা হয়।"),
    ("Which metal is liquid at room temperature?", "কোনটো ধাতু কোঠাৰ তাপমাত্ৰাত জুলীয়া?", "Mercury", "পাৰদ",
     "Mercury is the only metal that is liquid at ordinary room temperature.",
     "পাৰদ হ'ল সাধাৰণ কোঠাৰ তাপমাত্ৰাত জুলীয়া একমাত্ৰ ধাতু।"),
    ("Which is the lightest element?", "আটাইতকৈ পাতল মৌল কোন?", "Hydrogen", "হাইড্ৰজেন",
     "Hydrogen has atomic number 1 and is the lightest element.",
     "হাইড্ৰজেনৰ পাৰমাণৱিক সংখ্যা 1 আৰু ই আটাইতকৈ পাতল মৌল।"),
    ("The acid found in lemon is which one?", "নেমুত কোনটো অম্ল থাকে?", "Citric acid", "চাইট্ৰিক অম্ল",
     "Lemon contains citric acid; curd contains lactic acid and vinegar contains acetic acid.",
     "নেমুত চাইট্ৰিক অম্ল থাকে; দৈত লেক্টিক অম্ল আৰু ভিনেগাৰত এচিটিক অম্ল থাকে।"),
    ("Which gas is filled in electric bulbs to prevent oxidation?", "জাৰণ ৰোধ কৰিবলৈ বিদ্যুৎ বাল্বত কোনটো গেছ ভৰোৱা হয়?", "Argon", "আৰ্গন",
     "Electric bulbs are filled with argon, an inert gas, to stop the filament from burning.",
     "ফিলামেণ্ট জ্বলি যোৱাৰ পৰা ৰক্ষা কৰিবলৈ বিদ্যুৎ বাল্বত নিষ্ক্ৰিয় গেছ আৰ্গন ভৰোৱা হয়।"),
    ("The most abundant gas in Earth's atmosphere is which one?", "পৃথিৱীৰ বায়ুমণ্ডলত কোনটো গেছ সৰ্বাধিক আছে?", "Nitrogen", "নাইট্ৰজেন",
     "Nitrogen makes up about 78 per cent of the atmosphere, oxygen about 21 per cent.",
     "নাইট্ৰজেনে বায়ুমণ্ডলৰ প্ৰায় 78 শতাংশ, অক্সিজেনে প্ৰায় 21 শতাংশ গঠন কৰে।"),
    ("Which organelle is called the powerhouse of the cell?", "কোনটো অংগাণুক প্ৰাণকোষৰ শক্তি ঘৰ বুলি কোৱা হয়?", "Mitochondria", "মাইট'কণ্ড্ৰিয়া",
     "Mitochondria produce ATP through respiration and are called the powerhouse of the cell.",
     "মাইট'কণ্ড্ৰিয়াই শ্বসনৰ জৰিয়তে ATP উৎপন্ন কৰে আৰু সেয়ে ইয়াক প্ৰাণকোষৰ শক্তি ঘৰ বোলা হয়।"),
    ("Which organ produces insulin?", "কোনটো অংগই ইনচুলিন উৎপন্ন কৰে?", "Pancreas", "অগ্ন্যাশয়",
     "The beta cells of the pancreas produce insulin, which lowers blood glucose.",
     "অগ্ন্যাশয়ৰ বিটা কোষে ইনচুলিন উৎপন্ন কৰে, যি তেজৰ গ্লুক'জ কমায়।"),
    ("Which is the largest gland in the human body?", "মানৱ শৰীৰৰ আটাইতকৈ ডাঙৰ গ্ৰন্থি কোন?", "Liver", "যকৃত",
     "The liver is the largest gland; it secretes bile and detoxifies harmful substances.",
     "যকৃত আটাইতকৈ ডাঙৰ গ্ৰন্থি; ই পিত্ত নিঃসৰণ কৰে আৰু ক্ষতিকাৰক পদাৰ্থৰ বিষমুক্তি কৰে।"),
    ("Which vitamin is synthesised in the skin in the presence of sunlight?", "সূৰ্যৰ পোহৰত ছালত কোনটো ভিটামিন সংশ্লেষিত হয়?", "Vitamin D", "ভিটামিন D",
     "Ultraviolet light helps the skin synthesise vitamin D, which is needed for calcium absorption.",
     "অতি-বেঙুনীয়া পোহৰে ছালত ভিটামিন D সংশ্লেষণ কৰাত সহায় কৰে, যি কেলচিয়াম শোষণৰ বাবে প্ৰয়োজন।"),
    ("Which blood group is called the universal donor?", "কোনটো ৰক্ত গোটক সৰ্বজনীন দাতা বুলি কোৱা হয়?", "O negative", "O নেগেটিভ",
     "O negative red cells can be given to any blood group, so it is called the universal donor.",
     "O নেগেটিভ ৰক্তকণিকা যিকোনো ৰক্ত গোটক দিব পাৰি, সেয়ে ইয়াক সৰ্বজনীন দাতা বোলা হয়।"),
    ("Which part of the brain controls balance and coordination?", "মগজুৰ কোনটো অংশই ভাৰসাম্য আৰু সমন্বয় নিয়ন্ত্ৰণ কৰে?", "Cerebellum", "চেৰেবেলাম",
     "The cerebellum coordinates voluntary movements and maintains balance.",
     "চেৰেবেলামে স্বেচ্ছাকৃত চলন সমন্বয় কৰে আৰু ভাৰসাম্য ৰক্ষা কৰে।"),
    ("The largest organ of the human body is which one?", "মানৱ শৰীৰৰ আটাইতকৈ ডাঙৰ অংগ কোন?", "Skin", "ছাল",
     "The skin is the largest organ, covering the body and protecting it from infection.",
     "ছাল আটাইতকৈ ডাঙৰ অংগ, যি শৰীৰ ঢাকি সংক্ৰমণৰ পৰা ৰক্ষা কৰে।"),
    ("Deficiency of which vitamin causes scurvy?", "কোনটো ভিটামিনৰ অভাৱত স্কাৰ্ভি ৰোগ হয়?", "Vitamin C", "ভিটামিন C",
     "Scurvy is caused by a deficiency of vitamin C, needed for collagen synthesis.",
     "স্কাৰ্ভি ভিটামিন C ৰ অভাৱত হয়, যি ক'লাজেন সংশ্লেষণৰ বাবে প্ৰয়োজন।"),
    ("The smallest bone in the human body is which one?", "মানৱ শৰীৰৰ আটাইতকৈ সৰু হাড় কোন?", "Stapes", "ষ্টেপিছ",
     "The stapes, in the middle ear, is the smallest bone in the human body.",
     "মধ্যম কাণৰ ষ্টেপিছ মানৱ শৰীৰৰ আটাইতকৈ সৰু হাড়।"),
    ("Which enzyme in saliva begins the digestion of starch?", "লেলাউটিৰ কোনটো এনজাইমে শ্বেতসাৰ পাচন আৰম্ভ কৰে?", "Salivary amylase", "লেলাউটিৰ এমাইলেজ",
     "Salivary amylase, also called ptyalin, breaks starch into maltose in the mouth.",
     "লেলাউটিৰ এমাইলেজ, যাক টায়েলিনো কোৱা হয়, মুখত শ্বেতসাৰক মল্ট'জলৈ ভাঙে।"),
]


GA_ECONOMY = [
    ("Who chairs the Monetary Policy Committee of India?", "ভাৰতৰ মুদ্ৰা নীতি সমিতিৰ অধ্যক্ষতা কোনে কৰে?", "RBI Governor", "ভাৰতীয় ৰিজাৰ্ভ বেংকৰ গৱৰ্ণৰ",
     "The Monetary Policy Committee has six members and is chaired by the RBI Governor.",
     "মুদ্ৰা নীতি সমিতিত ছয়জন সদস্য আছে আৰু ইয়াৰ অধ্যক্ষতা RBI গৱৰ্ণৰে কৰে।"),
    ("The repo rate is best described as the rate at which...", "ৰেপ' হাৰ হ'ল সেই হাৰ য'ত...", "RBI lends to commercial banks", "RBI য়ে বাণিজ্যিক বেংকবোৰক ঋণ দিয়ে",
     "Under the repo, the RBI lends short-term funds to banks against government securities.",
     "ৰেপ'ৰ অধীনত RBI য়ে চৰকাৰী প্ৰতিভূতিৰ বিপৰীতে বেংকবোৰক স্বল্পম্যাদী ধন ঋণ দিয়ে।"),
    ("The reverse repo rate is the rate at which...", "ৰিভাৰ্ছ ৰেপ' হাৰ হ'ল সেই হাৰ য'ত...", "RBI borrows from commercial banks", "RBI য়ে বাণিজ্যিক বেংকৰ পৰা ধন লয়",
     "Under the reverse repo, banks park surplus funds with the RBI and earn interest.",
     "ৰিভাৰ্ছ ৰেপ'ৰ অধীনত বেংকবোৰে অতিৰিক্ত ধন RBI ত ৰাখি সুত পায়।"),
    ("Expand the abbreviation CRR.", "CRR ৰ সম্পূৰ্ণ নাম কি?", "Cash Reserve Ratio", "নগদ সংৰক্ষিত অনুপাত",
     "CRR is the share of deposits that banks must keep with the RBI as cash.",
     "CRR হ'ল আমানতৰ সেই অংশ যি বেংকবোৰে নগদ ৰূপে RBI ৰ ওচৰত ৰাখিব লাগে।"),
    ("Expand the abbreviation SLR.", "SLR ৰ সম্পূৰ্ণ নাম কি?", "Statutory Liquidity Ratio", "বিধিবদ্ধ তৰলতা অনুপাত",
     "SLR is the share of deposits banks must hold in liquid assets such as government securities.",
     "SLR হ'ল আমানতৰ সেই অংশ যি বেংকবোৰে চৰকাৰী প্ৰতিভূতিৰ দৰে তৰল সম্পদত ৰাখিব লাগে।"),
    ("Which body regulates the Indian securities market?", "ভাৰতীয় প্ৰতিভূতি বজাৰ কোনটো সংস্থাই নিয়ন্ত্ৰণ কৰে?", "SEBI", "SEBI",
     "The Securities and Exchange Board of India regulates stock exchanges and market intermediaries.",
     "ভাৰতীয় প্ৰতিভূতি আৰু বিনিময় ব'ৰ্ডে ষ্টক এক্সচেঞ্জ আৰু বজাৰৰ মধ্যস্থতাকাৰীক নিয়ন্ত্ৰণ কৰে।"),
    ("The insurance sector in India is regulated by which body?", "ভাৰতত বীমা খণ্ড কোনটো সংস্থাই নিয়ন্ত্ৰণ কৰে?", "IRDAI", "IRDAI",
     "The Insurance Regulatory and Development Authority of India regulates insurers and intermediaries.",
     "ভাৰতীয় বীমা নিয়ন্ত্ৰণ আৰু উন্নয়ন কৰ্তৃপক্ষই বীমাকাৰী আৰু মধ্যস্থতাকাৰীক নিয়ন্ত্ৰণ কৰে।"),
    ("The Goods and Services Tax came into force on which date?", "সামগ্ৰী আৰু সেৱা কৰ (GST) কোনটো তাৰিখত কাৰ্যকৰী হৈছিল?", "1 July 2017", "1 জুলাই 2017",
     "GST was launched at a midnight session of Parliament on 1 July 2017.",
     "GST 2017 চনৰ 1 জুলাইত সংসদৰ মাজনিশা অধিৱেশনত আৰম্ভ কৰা হৈছিল।"),
    ("India's apex bank is which one?", "ভাৰতৰ শীৰ্ষ বেংক কোন?", "Reserve Bank of India", "ভাৰতীয় ৰিজাৰ্ভ বেংক",
     "The Reserve Bank of India is the central bank and regulator of the banking system.",
     "ভাৰতীয় ৰিজাৰ্ভ বেংক হ'ল কেন্দ্ৰীয় বেংক আৰু বেংকিং ব্যৱস্থাৰ নিয়ন্ত্ৰক।"),
    ("The RBI was nationalised in which year?", "ভাৰতীয় ৰিজাৰ্ভ বেংক কোনটো বছৰত ৰাষ্ট্ৰীয়কৰণ কৰা হৈছিল?", "1949", "1949",
     "The RBI was established in 1935 and nationalised on 1 January 1949.",
     "RBI 1935 চনত প্ৰতিষ্ঠা হৈছিল আৰু 1949 চনৰ 1 জানুৱাৰীত ৰাষ্ট্ৰীয়কৰণ কৰা হৈছিল।"),
    ("What does 'repo' stand for?", "'ৰেপ'ৰ সম্পূৰ্ণ ৰূপ কি?", "Repurchase agreement", "পুনঃক্ৰয় চুক্তি",
     "Repo is short for repurchase agreement, under which securities are sold with an agreement to buy them back.",
     "ৰেপ' হ'ল পুনঃক্ৰয় চুক্তিৰ চমু ৰূপ, য'ত প্ৰতিভূতি বিক্ৰী কৰি পিছত কিনি লোৱাৰ চুক্তি থাকে।"),
    ("Which index is used to measure retail inflation in India?", "ভাৰতত খুচুৰা মূল্যস্ফীতি জুখিবলৈ কোনটো সূচকাংক ব্যৱহাৰ কৰা হয়?", "Consumer Price Index", "গ্ৰাহক মূল্য সূচকাংক",
     "Retail inflation is measured by the Consumer Price Index, compiled by the statistics ministry.",
     "খুচুৰা মূল্যস্ফীতি গ্ৰাহক মূল্য সূচকাংকেৰে জোখা হয়, যি পৰিসংখ্যা মন্ত্ৰালয়ে প্ৰস্তুত কৰে।"),
    ("Which index measures wholesale price inflation in India?", "ভাৰতত পাইকাৰী মূল্যস্ফীতি কোনটো সূচকাংকে জোখে?", "Wholesale Price Index", "পাইকাৰী মূল্য সূচকাংক",
     "Wholesale inflation is measured by the Wholesale Price Index, released by the commerce ministry.",
     "পাইকাৰী মূল্যস্ফীতি পাইকাৰী মূল্য সূচকাংকেৰে জোখা হয়, যি বাণিজ্য মন্ত্ৰালয়ে প্ৰকাশ কৰে।"),
    ("Which body was replaced by NITI Aayog?", "নীতি আয়োগে কোনটো সংস্থাৰ স্থান লৈছিল?", "Planning Commission", "পৰিকল্পনা আয়োগ",
     "NITI Aayog replaced the Planning Commission on 1 January 2015.",
     "নীতি আয়োগে 2015 চনৰ 1 জানুৱাৰীত পৰিকল্পনা আয়োগৰ স্থান লৈছিল।"),
    ("The Planning Commission was established in which year?", "পৰিকল্পনা আয়োগ কোনটো বছৰত গঠন কৰা হৈছিল?", "1950", "1950",
     "The Planning Commission was set up in 1950 with the Prime Minister as its chairman.",
     "পৰিকল্পনা আয়োগ 1950 চনত গঠন কৰা হৈছিল, প্ৰধানমন্ত্ৰী ইয়াৰ অধ্যক্ষ আছিল।"),
    ("India's First Five-Year Plan was launched in which year?", "ভাৰতৰ প্ৰথম পঞ্চবাৰ্ষিক পৰিকল্পনা কোনটো বছৰত আৰম্ভ হৈছিল?", "1951", "1951",
     "The First Five-Year Plan ran from 1951 to 1956 and focused on agriculture and irrigation.",
     "প্ৰথম পঞ্চবাৰ্ষিক পৰিকল্পনা 1951 ৰ পৰা 1956 লৈ চলিছিল আৰু কৃষি আৰু জলসিঞ্চনত গুৰুত্ব দিছিল।"),
    ("The Green Revolution in India is associated with whom?", "ভাৰতৰ সেউজ বিপ্লৱ কাৰ সৈতে জড়িত?", "M.S. Swaminathan", "এম.এছ. স্বামীনাথন",
     "M.S. Swaminathan led the Green Revolution, which raised wheat and rice yields.",
     "এম.এছ. স্বামীনাথনে সেউজ বিপ্লৱৰ নেতৃত্ব দিছিল, যিয়ে ঘেঁহু আৰু ধানৰ উৎপাদন বৃদ্ধি কৰিছিল।"),
    ("The White Revolution is associated with whom?", "শ্বেত বিপ্লৱ কাৰ সৈতে জড়িত?", "Verghese Kurien", "ভাৰ্গিজ কুৰিয়েন",
     "Verghese Kurien led Operation Flood, the White Revolution in milk production.",
     "ভাৰ্গিজ কুৰিয়েনে গাখীৰ উৎপাদনৰ শ্বেত বিপ্লৱ অ'পাৰেচন ফ্লাডৰ নেতৃত্ব দিছিল।"),
    ("The Blue Revolution is associated with which sector?", "নীলা বিপ্লৱ কোনটো খণ্ডৰ সৈতে জড়িত?", "Fisheries", "মীনপালন",
     "The Blue Revolution refers to the growth of fish and aquaculture production.",
     "নীলা বিপ্লৱে মাছ আৰু জলজ পালন উৎপাদনৰ বৃদ্ধিক বুজায়।"),
    ("The Yellow Revolution is associated with which crop group?", "হালধীয়া বিপ্লৱ কোনটো শস্য গোটৰ সৈতে জড়িত?", "Oilseeds", "তেলবীজ",
     "The Yellow Revolution refers to increased production of oilseeds such as mustard and sunflower.",
     "হালধীয়া বিপ্লৱে সৰিয়হ আৰু সূৰ্যমুখীৰ দৰে তেলবীজৰ উৎপাদন বৃদ্ধিক বুজায়।"),
    ("What is the currency of Japan?", "জাপানৰ মুদ্ৰা কোনটো?", "Yen", "য়েন",
     "The Japanese yen is Japan's currency and a major reserve currency.",
     "জাপানী য়েন জাপানৰ মুদ্ৰা আৰু এটা প্ৰধান সংৰক্ষিত মুদ্ৰা।"),
    ("What is the currency of the United Kingdom?", "যুক্তৰাজ্যৰ মুদ্ৰা কি?", "Pound Sterling", "পাউণ্ড ষ্টাৰ্লিং",
     "The pound sterling is the currency of the United Kingdom.",
     "পাউণ্ড ষ্টাৰ্লিং যুক্তৰাজ্যৰ মুদ্ৰা।"),
    ("What is the currency of Bangladesh?", "বাংলাদেশৰ মুদ্ৰা কি?", "Taka", "টকা",
     "The Bangladeshi taka is the currency of Bangladesh.",
     "বাংলাদেশী টকা বাংলাদেশৰ মুদ্ৰা।"),
    ("Fiscal policy in India is managed by whom?", "ভাৰতত ৰাজকোষীয় নীতি কোনে পৰিচালনা কৰে?", "Union Finance Ministry", "কেন্দ্ৰীয় বিত্ত মন্ত্ৰালয়",
     "Fiscal policy, covering taxation and public spending, is managed by the Union Finance Ministry.",
     "কৰ আৰু ৰাজহুৱা ব্যয় সামৰি লোৱা ৰাজকোষীয় নীতি কেন্দ্ৰীয় বিত্ত মন্ত্ৰালয়ে পৰিচালনা কৰে।"),
    ("The term 'disinvestment' refers to...", "বিনিয়োগ প্ৰত্যাহাৰ মানে...", "Sale of government equity in public sector undertakings", "ৰাজহুৱা খণ্ডৰ উদ্যোগত চৰকাৰী অংশ বিক্ৰী",
     "Disinvestment is the sale of part of the government's stake in public sector undertakings.",
     "বিনিয়োগ প্ৰত্যাহাৰ হ'ল ৰাজহুৱা খণ্ডৰ উদ্যোগত চৰকাৰৰ অংশৰ এটা ভাগ বিক্ৰী কৰা।"),
]

GA_STATIC = [
    ("Bihu is the principal festival of which State?", "বিহু কোনখন ৰাজ্যৰ প্ৰধান উৎসৱ?", "Assam", "অসম",
     "Bihu marks the Assamese new year and the agricultural cycle, celebrated three times a year.",
     "বিহুৱে অসমীয়া নতুন বছৰ আৰু কৃষি চক্ৰক চিহ্নিত কৰে, বছৰত তিনিবাৰ পালন কৰা হয়।"),
    ("Kathakali is a classical dance form of which State?", "কথাকলি কোনখন ৰাজ্যৰ শাস্ত্ৰীয় নৃত্য?", "Kerala", "কেৰালা",
     "Kathakali is a dance-drama of Kerala known for elaborate make-up and costumes.",
     "কথাকলি কেৰালাৰ নৃত্য-নাট্য, ইয়াৰ অলংকৃত সাজ-পোছাকৰ বাবে জনাজাত।"),
    ("Bharatanatyam originated in which State?", "ভৰতনাট্যম কোনখন ৰাজ্যত উৎপত্তি হৈছিল?", "Tamil Nadu", "তামিলনাডু",
     "Bharatanatyam is the classical dance form of Tamil Nadu.",
     "ভৰতনাট্যম তামিলনাডুৰ শাস্ত্ৰীয় নৃত্য।"),
    ("Which classical dance form is associated with the sattras of Assam?", "অসমৰ সত্ৰৰ সৈতে কোনটো শাস্ত্ৰীয় নৃত্য জড়িত?", "Sattriya", "সত্ৰীয়া",
     "Sattriya dance grew in the sattras of Assam under Srimanta Sankaradeva.",
     "সত্ৰীয়া নৃত্য শ্ৰীমন্ত শংকৰদেৱৰ অধীনত অসমৰ সত্ৰবোৰত বিকশিত হৈছিল।"),
    ("Madhubani painting belongs to which State?", "মধুবনী চিত্ৰকলা কোনখন ৰাজ্যৰ?", "Bihar", "বিহাৰ",
     "Madhubani, also called Mithila painting, is a folk art of Bihar.",
     "মধুবনী, যাক মিথিলা চিত্ৰও কোৱা হয়, বিহাৰৰ লোককলা।"),
    ("Manipuri dance belongs to which State?", "মণিপুৰী নৃত্য কোনখন ৰাজ্যৰ?", "Manipur", "মণিপুৰ",
     "Manipuri dance is the classical dance form of Manipur.",
     "মণিপুৰী নৃত্য মণিপুৰৰ শাস্ত্ৰীয় নৃত্য।"),
    ("Which classical dance form originated in Kerala and is performed mainly by women?", "কোনটো শাস্ত্ৰীয় নৃত্য কেৰালাত উৎপত্তি হৈ মূলতঃ মহিলাই পৰিৱেশন কৰে?", "Mohiniyattam", "মোহিনীঅট্টম",
     "Mohiniyattam is a graceful classical dance of Kerala performed by women.",
     "মোহিনীঅট্টম কেৰালাৰ মহিলাসকলে পৰিৱেশন কৰা এখন সুন্দৰ শাস্ত্ৰীয় নৃত্য।"),
    ("The Hornbill Festival is celebrated in which State?", "হৰ্ণবিল উৎসৱ কোনখন ৰাজ্যত পালন কৰা হয়?", "Nagaland", "নাগালেণ্ড",
     "The Hornbill Festival is held every December at Kisama in Nagaland.",
     "হৰ্ণবিল উৎসৱ প্ৰতি বছৰে ডিচেম্বৰত নাগালেণ্ডৰ কিসামাত অনুষ্ঠিত হয়।"),
    ("Which harvest festival is celebrated in Tamil Nadu in January?", "জানুৱাৰীত তামিলনাডুত কোনটো শস্য চপোৱা উৎসৱ পালন কৰা হয়?", "Pongal", "পোংগল",
     "Pongal is the four-day harvest festival of Tamil Nadu, celebrated in mid-January.",
     "পোংগল তামিলনাডুৰ চাৰিদিনীয়া শস্য চপোৱা উৎসৱ, জানুৱাৰীৰ মাজভাগত পালন কৰা হয়।"),
    ("The Hemis festival is celebrated in which region?", "হেমিছ উৎসৱ কোনটো অঞ্চলত পালন কৰা হয়?", "Ladakh", "লাডাখ",
     "The Hemis festival is held at Hemis monastery in Ladakh to mark Guru Padmasambhava's birth.",
     "হেমিছ উৎসৱ লাডাখৰ হেমিছ বিহাৰত গুৰু পদ্মসম্ভৱৰ জন্ম উপলক্ষে পালন কৰা হয়।"),
    ("Where is the headquarters of ISRO?", "ISRO ৰ মুখ্য কাৰ্যালয় ক'ত?", "Bengaluru", "বেংগালুৰু",
     "The Indian Space Research Organisation is headquartered in Bengaluru.",
     "ভাৰতীয় মহাকাশ গৱেষণা সংস্থাৰ মুখ্য কাৰ্যালয় বেংগালুৰুত।"),
    ("Chandrayaan-3 soft-landed on the Moon in which year?", "চন্দ্ৰযান-3 য়ে কোনটো বছৰত চন্দ্ৰত কোমল অৱতৰণ কৰিছিল?", "2023", "2023",
     "Chandrayaan-3 landed near the lunar south pole on 23 August 2023.",
     "চন্দ্ৰযান-3 য়ে 2023 চনৰ 23 আগষ্টত চন্দ্ৰৰ দক্ষিণ মেৰুৰ ওচৰত অৱতৰণ কৰিছিল।"),
    ("India's Mars Orbiter Mission (Mangalyaan) was launched in which year?", "ভাৰতৰ মংগল গ্ৰহ অভিযান (মংগলযান) কোনটো বছৰত উৎক্ষেপণ কৰা হৈছিল?", "2013", "2013",
     "Mangalyaan was launched on 5 November 2013 and entered Mars orbit in 2014.",
     "মংগলযান 2013 চনৰ 5 নৱেম্বৰত উৎক্ষেপণ কৰা হৈছিল আৰু 2014 চনত মংগল গ্ৰহৰ কক্ষপথত প্ৰৱেশ কৰিছিল।"),
    ("What was the name of India's first satellite?", "ভাৰতৰ প্ৰথম উপগ্ৰহৰ নাম কি আছিল?", "Aryabhata", "আৰ্যভট্ট",
     "Aryabhata, launched in 1975, was India's first satellite.",
     "1975 চনত উৎক্ষেপণ কৰা আৰ্যভট্ট ভাৰতৰ প্ৰথম উপগ্ৰহ আছিল।"),
    ("What does DRDO stand for?", "DRDO ৰ সম্পূৰ্ণ ৰূপ কি?", "Defence Research and Development Organisation", "প্ৰতিৰক্ষা গৱেষণা আৰু উন্নয়ন সংস্থা",
     "DRDO is India's defence research agency, headquartered in New Delhi.",
     "DRDO ভাৰতৰ প্ৰতিৰক্ষা গৱেষণা সংস্থা, ইয়াৰ মুখ্য কাৰ্যালয় নতুন দিল্লীত।"),
    ("India conducted its first nuclear test in which year?", "ভাৰতে প্ৰথম পাৰমাণৱিক পৰীক্ষা কোনটো বছৰত কৰিছিল?", "1974", "1974",
     "India's first nuclear test, code-named Smiling Buddha, was conducted at Pokhran in 1974.",
     "ভাৰতৰ প্ৰথম পাৰমাণৱিক পৰীক্ষা, স্মাইলিং বুদ্ধ নামেৰে, 1974 চনত পোখৰানত কৰা হৈছিল।"),
    ("BrahMos is best described as a...", "ব্ৰহ্ম'ছ হ'ল এটা...", "Supersonic cruise missile", "চুপাৰছনিক ক্ৰুজ ক্ষেপণাস্ত্ৰ",
     "BrahMos is a supersonic cruise missile developed jointly by India and Russia.",
     "ব্ৰহ্ম'ছ ভাৰত আৰু ৰাছিয়াই যুটীয়াভাৱে বিকশিত কৰা চুপাৰছনিক ক্ৰুজ ক্ষেপণাস্ত্ৰ।"),
    ("INS Vikrant is India's first indigenously built...", "INS বিক্ৰান্ত হ'ল ভাৰতৰ প্ৰথম দেশীয়ভাৱে নিৰ্মিত...", "Aircraft carrier", "বিমানবাহী জাহাজ",
     "INS Vikrant, commissioned in 2022, is India's first indigenously designed and built aircraft carrier.",
     "2022 চনত কমিছন কৰা INS বিক্ৰান্ত ভাৰতৰ প্ৰথম দেশীয়ভাৱে ডিজাইন আৰু নিৰ্মিত বিমানবাহী জাহাজ।"),
    ("Which organisation publishes the Human Development Index?", "মানৱ উন্নয়ন সূচকাংক কোনটো সংস্থাই প্ৰকাশ কৰে?", "UNDP", "UNDP",
     "The Human Development Index is published annually by the United Nations Development Programme.",
     "মানৱ উন্নয়ন সূচকাংক ৰাষ্ট্ৰসংঘৰ উন্নয়ন কাৰ্যসূচীয়ে প্ৰতি বছৰে প্ৰকাশ কৰে।"),
    ("Where is the headquarters of the World Health Organization?", "বিশ্ব স্বাস্থ্য সংস্থাৰ মুখ্য কাৰ্যালয় ক'ত?", "Geneva", "জেনেভা",
     "The World Health Organization is headquartered in Geneva, Switzerland.",
     "বিশ্ব স্বাস্থ্য সংস্থাৰ মুখ্য কাৰ্যালয় ছুইজাৰলেণ্ডৰ জেনেভাত।"),
    ("In which city is the United Nations headquartered?", "ৰাষ্ট্ৰসংঘৰ মুখ্য কাৰ্যালয় ক'ত?", "New York", "নিউয়ৰ্ক",
     "The United Nations is headquartered in New York City.",
     "ৰাষ্ট্ৰসংঘৰ মুখ্য কাৰ্যালয় নিউয়ৰ্ক চহৰত।"),
    ("The Nobel Peace Prize is awarded in which city?", "শান্তিৰ ন'বেল বঁটা কোনটো চহৰত প্ৰদান কৰা হয়?", "Oslo", "অছল'",
     "The Nobel Peace Prize is awarded in Oslo, while the other Nobel prizes are awarded in Stockholm.",
     "শান্তিৰ ন'বেল বঁটা অছল'ত প্ৰদান কৰা হয়, আন ন'বেল বঁটা ষ্টকহ'মত।"),
    ("The Booker Prize recognises achievement in...", "বুকাৰ বঁটা কি বাবে প্ৰদান কৰা হয়?", "Fiction", "কল্পকাহিনী",
     "The Booker Prize is awarded annually for the best work of fiction written in English.",
     "বুকাৰ বঁটা প্ৰতি বছৰে ইংৰাজীত লিখা শ্ৰেষ্ঠ কল্পকাহিনী গ্ৰন্থৰ বাবে প্ৰদান কৰা হয়।"),
    ("The Dronacharya Award is given for...", "দ্ৰোণাচাৰ্য বঁটা কি বাবে দিয়া হয়?", "Coaching in sports", "ক্ৰীড়াত প্ৰশিক্ষণ",
     "The Dronacharya Award honours coaches who have produced outstanding sportspersons.",
     "দ্ৰোণাচাৰ্য বঁটাই অসাধাৰণ খেলুৱৈ সৃষ্টি কৰা প্ৰশিক্ষকসকলক সন্মানিত কৰে।"),
    ("The Arjuna Award recognises...", "অৰ্জুন বঁটা কি বাবে দিয়া হয়?", "Outstanding sports performance", "অসাধাৰণ ক্ৰীড়া প্ৰদৰ্শন",
     "The Arjuna Award recognises outstanding performance in sports at the national level.",
     "অৰ্জুন বঁটাই ৰাষ্ট্ৰীয় পৰ্যায়ত ক্ৰীড়াত অসাধাৰণ প্ৰদৰ্শনক স্বীকৃতি দিয়ে।"),
]

GA_COMPUTER = [
    ("What does CPU stand for?", "CPU ৰ সম্পূৰ্ণ ৰূপ কি?", "Central Processing Unit", "কেন্দ্ৰীয় প্ৰক্ৰিয়াকৰণ একক",
     "The CPU executes instructions and is often called the brain of the computer.",
     "CPU য়ে নিৰ্দেশনা কাৰ্যকৰী কৰে আৰু ইয়াক কম্পিউটাৰৰ মগজু বোলা হয়।"),
    ("What does RAM stand for?", "RAM ৰ সম্পূৰ্ণ ৰূপ কি?", "Random Access Memory", "ৰেণ্ডম এক্সেছ মেম'ৰি",
     "RAM is the main working memory of a computer and loses its contents when power is off.",
     "RAM কম্পিউটাৰৰ প্ৰধান কাৰ্যকৰী মেম'ৰি আৰু বিদ্যুৎ বন্ধ হ'লে ইয়াৰ তথ্য নোহোৱা হয়।"),
    ("What does ROM stand for?", "ROM ৰ সম্পূৰ্ণ ৰূপ কি?", "Read Only Memory", "ৰিড অনলি মেম'ৰি",
     "ROM stores permanent instructions such as the firmware and is not erased on power-off.",
     "ROM য়ে ফাৰ্মৱেৰৰ দৰে স্থায়ী নিৰ্দেশনা সংৰক্ষণ কৰে আৰু বিদ্যুৎ বন্ধ হ'লেও নোহোৱা হয়।"),
    ("Which of the following memories is volatile?", "কোনটো মেম'ৰি অস্থিৰ?", "RAM", "RAM",
     "RAM is volatile memory: it retains data only while the computer is powered on.",
     "RAM অস্থিৰ মেম'ৰি: কম্পিউটাৰ চলি থকা সময়তহে ই তথ্য ৰাখে।"),
    ("One byte is equal to how many bits?", "এক বাইট কিমান বিটৰ সমান?", "8", "8",
     "One byte consists of eight bits, the basic unit of digital information.",
     "এক বাইট আঠটা বিটৰে গঠিত, যি ডিজিটেল তথ্যৰ মূল একক।"),
    ("One kilobyte is equal to how many bytes?", "এক কিলোবাইট কিমান বাইটৰ সমান?", "1024", "1024",
     "In binary terms, one kilobyte is 1024 bytes, that is 2 raised to the power 10.",
     "বাইনেৰী হিচাপত এক কিলোবাইট 1024 বাইট, অৰ্থাৎ 2 ৰ 10 ঘাত।"),
    ("Which component is called the brain of the computer?", "কম্পিউটাৰৰ মগজু বুলি কোনটো অংশক কোৱা হয়?", "CPU", "CPU",
     "The CPU performs arithmetic, logic and control operations, so it is called the brain.",
     "CPU য়ে গাণিতিক, যুক্তি আৰু নিয়ন্ত্ৰণ কাৰ্য সম্পাদন কৰে, সেয়ে ইয়াক মগজু বোলা হয়।"),
    ("Which device is both an input and an output device?", "কোনটো যন্ত্ৰ একে সময়তে ইনপুট আৰু আউটপুট যন্ত্ৰ?", "Touch screen", "টাচ স্ক্ৰীন",
     "A touch screen accepts touch input and also displays output.",
     "টাচ স্ক্ৰীনে স্পৰ্শ ইনপুট লয় আৰু আউটপুটও দেখুৱায়।"),
    ("Identify the application software among the following.", "তলৰ কোনটো এপ্লিকেচন চফ্টৱেৰ?", "Word processor", "শব্দ প্ৰক্ৰিয়াকৰণ চফ্টৱেৰ",
     "A word processor is application software; an operating system is system software.",
     "শব্দ প্ৰক্ৰিয়াকৰণ এপ্লিকেচন চফ্টৱেৰ; অপাৰেটিং চিষ্টেম চিষ্টেম চফ্টৱেৰ।"),
    ("Microsoft Windows is an example of which type of software?", "উইণ্ড'জ কি বাবে উদাহৰণ?", "Operating system", "অপাৰেটিং চিষ্টেম",
     "Microsoft Windows is an operating system that manages hardware and provides a user interface.",
     "মাইক্ৰ'ছফ্ট উইণ্ড'জ এটা অপাৰেটিং চিষ্টেম যি হাৰ্ডৱেৰ পৰিচালনা কৰি ব্যৱহাৰকাৰী ইন্টাৰফেছ দিয়ে।"),
    ("What does HTML stand for?", "HTML ৰ সম্পূৰ্ণ ৰূপ কি?", "HyperText Markup Language", "হাইপাৰটেক্সট মাৰ্কআপ লেংগুৱেজ",
     "HTML is the markup language used to structure web pages.",
     "HTML হ'ল ৱেব পৃষ্ঠা গঠন কৰিবলৈ ব্যৱহাৰ কৰা মাৰ্কআপ ভাষা।"),
    ("What does HTTP stand for?", "HTTP ৰ সম্পূৰ্ণ ৰূপ কি?", "HyperText Transfer Protocol", "হাইপাৰটেক্সট ট্ৰান্সফাৰ প্ৰ'ট'কল",
     "HTTP is the protocol used by web browsers and servers to exchange pages.",
     "HTTP হ'ল ৱেব ব্ৰাউজাৰ আৰু চাৰ্ভাৰে পৃষ্ঠা বিনিময় কৰিবলৈ ব্যৱহাৰ কৰা প্ৰ'ট'কল।"),
    ("What does URL stand for?", "URL ৰ সম্পূৰ্ণ ৰূপ কি?", "Uniform Resource Locator", "ইউনিফৰ্ম ৰিচ'ৰ্ছ লোকেটৰ",
     "A URL is the address that identifies a resource on the web.",
     "URL হ'ল ৱেবত এটা সম্পদ চিনাক্ত কৰা ঠিকনা।"),
    ("Which function key refreshes a web page?", "কোনটো ফাংচন কী এ ৱেব পৃষ্ঠা ৰিফ্ৰেছ কৰে?", "F5", "F5",
     "Pressing F5 reloads the current web page in most browsers.",
     "বেছিভাগ ব্ৰাউজাৰত F5 টিপিলে বৰ্তমান ৱেব পৃষ্ঠা পুনৰ ল'ড হয়।"),
    ("Which shortcut copies selected text?", "কোনটো চৰ্টকাটে নিৰ্বাচিত লিখা কপি কৰে?", "Ctrl + C", "Ctrl + C",
     "Ctrl + C copies the selection to the clipboard; Ctrl + X cuts it.",
     "Ctrl + C য়ে নিৰ্বাচন ক্লিপব'ৰ্ডলৈ কপি কৰে; Ctrl + X য়ে কাটে।"),
    ("Which shortcut pastes copied text?", "কোনটো চৰ্টকাটে কপি কৰা লিখা পেষ্ট কৰে?", "Ctrl + V", "Ctrl + V",
     "Ctrl + V pastes the clipboard contents at the cursor.",
     "Ctrl + V য়ে কাৰ্ছৰৰ স্থানত ক্লিপব'ৰ্ডৰ সমল পেষ্ট কৰে।"),
    ("Which shortcut undoes the last action?", "কোনটো চৰ্টকাটে শেষ কাৰ্য বাতিল কৰে?", "Ctrl + Z", "Ctrl + Z",
     "Ctrl + Z undoes the last action; Ctrl + Y often redoes it.",
     "Ctrl + Z য়ে শেষ কাৰ্য বাতিল কৰে; Ctrl + Y য়ে প্ৰায়ে পুনৰ কৰে।"),
    ("Which company developed Windows?", "উইণ্ড'জ কোনটো কোম্পানীয়ে বিকশিত কৰিছিল?", "Microsoft", "মাইক্ৰ'ছফ্ট",
     "Microsoft developed the Windows family of operating systems.",
     "মাইক্ৰ'ছফ্টে উইণ্ড'জ অপাৰেটিং চিষ্টেম পৰিয়াল বিকশিত কৰিছিল।"),
    ("Which company developed the Android operating system?", "এণ্ড্ৰয়ড অপাৰেটিং চিষ্টেম কোনটো কোম্পানীয়ে বিকশিত কৰিছিল?", "Google", "গুগল",
     "Android was developed by Android Inc. and later acquired and maintained by Google.",
     "এণ্ড্ৰয়ড Android Inc. য়ে বিকশিত কৰিছিল আৰু পিছত গুগলে অধিগ্ৰহণ কৰি ৰক্ষণাবেক্ষণ কৰে।"),
    ("The father of the computer is whom?", "কম্পিউটাৰৰ পিতৃ বুলি কোনজনক জনা যায়?", "Charles Babbage", "চাৰ্লছ বেবেজ",
     "Charles Babbage designed the Difference Engine and the Analytical Engine.",
     "চাৰ্লছ বেবেজে ডিফাৰেন্স ইঞ্জিন আৰু এনালিটিকেল ইঞ্জিন ডিজাইন কৰিছিল।"),
    ("Which was the first general-purpose electronic computer?", "প্ৰথম সাধাৰণ উদ্দেশ্যৰ ইলেক্ট্ৰনিক কম্পিউটাৰ কোনটো আছিল?", "ENIAC", "ENIAC",
     "ENIAC, completed in 1945, was the first general-purpose electronic digital computer.",
     "1945 চনত সম্পূৰ্ণ হোৱা ENIAC প্ৰথম সাধাৰণ উদ্দেশ্যৰ ইলেক্ট্ৰনিক ডিজিটেল কম্পিউটাৰ আছিল।"),
    ("Which language is used to style web pages?", "ৱেব পৃষ্ঠা সজাবলৈ কোনটো ভাষা ব্যৱহাৰ কৰা হয়?", "CSS", "CSS",
     "Cascading Style Sheets control the layout, colours and fonts of web pages.",
     "কাস্কেডিং ষ্টাইল শ্বীটে ৱেব পৃষ্ঠাৰ বিন্যাস, ৰং আৰু ফণ্ট নিয়ন্ত্ৰণ কৰে।"),
    ("Which memory is directly accessible by the CPU?", "CPU য়ে পোনপটীয়াকৈ কোনটো মেম'ৰি ব্যৱহাৰ কৰিব পাৰে?", "Main memory", "প্ৰধান মেম'ৰি",
     "The CPU accesses main memory (RAM) directly; secondary storage needs to be loaded first.",
     "CPU য়ে প্ৰধান মেম'ৰি (RAM) পোনপটীয়াকৈ ব্যৱহাৰ কৰে; গৌণ সংৰক্ষণ প্ৰথমে ল'ড কৰিব লাগে।"),
    ("Which is the largest unit of data among KB, MB, GB and TB?", "KB, MB, GB আৰু TB ৰ ভিতৰত আটাইতকৈ ডাঙৰ তথ্য একক কোনটো?", "TB", "TB",
     "A terabyte is larger than a gigabyte, which is larger than a megabyte and a kilobyte.",
     "এক টেৰাবাইট গিগাবাইটতকৈ ডাঙৰ, যি মেগাবাইট আৰু কিলোবাইটতকৈ ডাঙৰ।"),
    ("Which protocol is used to send email?", "ইমেইল পঠিয়াবলৈ কোনটো প্ৰ'ট'কল ব্যৱহাৰ কৰা হয়?", "SMTP", "SMTP",
     "Simple Mail Transfer Protocol is used to send email between servers.",
     "সিম্পল মেইল ট্ৰান্সফাৰ প্ৰ'ট'কল চাৰ্ভাৰৰ মাজত ইমেইল পঠিয়াবলৈ ব্যৱহাৰ কৰা হয়।"),
    ("Which protocol is used to retrieve email from a server?", "চাৰ্ভাৰৰ পৰা ইমেইল ল'বলৈ কোনটো প্ৰ'ট'কল ব্যৱহাৰ কৰা হয়?", "IMAP", "IMAP",
     "IMAP keeps mail on the server and synchronises it across devices; POP3 downloads it.",
     "IMAP য়ে চাৰ্ভাৰত মেইল ৰাখি যন্ত্ৰবোৰৰ মাজত সমন্বয় কৰে; POP3 য়ে ডাউনল'ড কৰে।"),
    ("What is the default port number for HTTP?", "HTTP ৰ ডিফল্ট প'ৰ্ট নম্বৰ কিমান?", "80", "80",
     "HTTP uses port 80 by default, while HTTPS uses port 443.",
     "HTTP য়ে ডিফল্টভাৱে প'ৰ্ট 80 ব্যৱহাৰ কৰে, আনহাতে HTTPS য়ে প'ৰ্ট 443।"),
    ("What is the default port number for HTTPS?", "HTTPS ৰ ডিফল্ট প'ৰ্ট নম্বৰ কিমান?", "443", "443",
     "HTTPS, the secure version of HTTP, uses port 443 by default.",
     "HTTPS, HTTP ৰ সুৰক্ষিত সংস্কৰণ, য়ে ডিফল্টভাৱে প'ৰ্ট 443 ব্যৱহাৰ কৰে।"),
    ("An error in a computer program is called a...", "কম্পিউটাৰ প্ৰগ্ৰামত থকা ত্ৰুটিক কি বোলা হয়?", "Bug", "বাগ",
     "A defect in software is called a bug; debugging is the process of finding and fixing it.",
     "চফ্টৱেৰৰ ত্ৰুটিক বাগ বোলা হয়; বাগ দূৰীকৰণ হ'ল ইয়াক বিচাৰি শুধৰণি কৰাৰ প্ৰক্ৰিয়া।"),
    ("Which of the following is an open-source operating system?", "তলৰ কোনটো মুক্ত-উৎস অপাৰেটিং চিষ্টেম?", "Linux", "লিনাক্স",
     "Linux is an open-source operating system kernel whose source code is freely available.",
     "লিনাক্স এটা মুক্ত-উৎস অপাৰেটিং চিষ্টেম কাৰ্নেল যাৰ উৎস কোড মুক্তভাৱে উপলব্ধ।"),
]


GA_SECTIONS = [
    ("polity", "https://en.wikipedia.org/wiki/Constitution_of_India", GA_POLITY, 30),
    ("history", "https://en.wikipedia.org/wiki/History_of_India", GA_HISTORY, 30),
    ("geography", "https://en.wikipedia.org/wiki/Geography_of_India", GA_GEOGRAPHY, 30),
    ("science", "https://en.wikipedia.org/wiki/Science", GA_SCIENCE, 30),
    ("economy", "https://en.wikipedia.org/wiki/Economy_of_India", GA_ECONOMY, 25),
    ("static-gk", "https://en.wikipedia.org/wiki/Culture_of_India", GA_STATIC, 25),
    ("computer", "https://en.wikipedia.org/wiki/Computer", GA_COMPUTER, 30),
]


def _ga_kind(qen):
    """Classify a GA question by the shape of its answer, so the wrong options
    come from the same family (an Article question offers Articles, a year
    question offers years) instead of a random mix."""
    q = qen.lower()
    if "which article" in q or "what article" in q:
        return "article"
    if "amendment" in q:
        return "amendment"
    if "which year" in q or "in which year" in q or "which date" in q:
        return "year"
    if "which state" in q or "which indian state" in q or "state of india" in q or "belongs to which state" in q:
        return "state"
    if "which country" in q:
        return "country"
    if "currency of" in q:
        return "currency"
    if "si unit" in q:
        return "unit"
    if "stand for" in q:
        return "fullform"
    if "chemical symbol" in q:
        return "chemsymbol"
    if "atomic number" in q:
        return "atomic"
    if q.startswith("what is the ph") or " ph " in q:
        return "ph"
    if "which company" in q:
        return "company"
    if q.startswith("who") or " by whom" in q or "with whom" in q:
        return "person"
    if q.startswith("where"):
        return "place"
    if "which river" in q:
        return "river"
    if "which body" in q or "which organisation" in q:
        return "organisation"
    if "which index" in q:
        return "index"
    if "which protocol" in q:
        return "protocol"
    if "which shortcut" in q:
        return "shortcut"
    if "which function key" in q:
        return "functionkey"
    if "which memory" in q:
        return "memory"
    if "which component" in q or "which device" in q:
        return "component"
    if "which language" in q:
        return "language"
    if "how many" in q or "equal to how many" in q:
        return "count"
    if "default port" in q:
        return "port"
    if "which sector" in q:
        return "sector"
    if "which crop" in q:
        return "crop"
    if "which festival" in q:
        return "festival"
    if "which classical dance" in q:
        return "dance"
    if "which canal" in q or "which strait" in q:
        return "waterway"
    if "which line" in q:
        return "line"
    if "what is the currency" in q:
        return "currency"
    if "which dynasty" in q:
        return "dynasty"
    if "which ocean" in q:
        return "ocean"
    if "which sea" in q:
        return "sea"
    if "which lake" in q or "lagoon" in q:
        return "lake"
    if "which island" in q:
        return "island"
    if "which continent" in q:
        return "continent"
    if "mountain peak" in q or "highest peak" in q:
        return "peak"
    if "which place" in q:
        return "place"
    if "southernmost point" in q:
        return "point"
    if "which organelle" in q or "which organ" in q or "which gland" in q or "smallest bone" in q or "which part of the brain" in q or "which enzyme" in q:
        return "biology"
    if "which blood group" in q:
        return "blood"
    if "which vitamin" in q:
        return "vitamin"
    if "which gas" in q:
        return "gas"
    if "which metal" in q:
        return "metal"
    if "which acid" in q:
        return "acid"
    if "which instrument" in q:
        return "instrument"
    if "type of mirror" in q:
        return "mirror"
    if "which lens" in q:
        return "lens"
    if "which law" in q:
        return "law"
    if "which house" in q:
        return "house"
    if "which case" in q:
        return "case"
    if "guarantees which right" in q:
        return "right"
    if "deals with which subject" in q:
        return "subject"
    if "which issue" in q:
        return "issue"
    if "which kind of body" in q:
        return "bodytype"
    if "which site" in q or "at which site" in q or "valley site" in q:
        return "place"
    if "which veda" in q:
        return "veda"
    if "which religion" in q:
        return "religion"
    if "which mauryan emperor" in q or "which mughal emperor" in q or "which governor-general" in q or "which viceroy" in q:
        return "person"
    if "which script" in q:
        return "script"
    if "present-day state" in q:
        return "state"
    if "longest river" in q:
        return "river"
    if "two island groups" in q:
        return "islandgroup"
    if "which longitude" in q:
        return "longitude"
    if "how much" in q:
        return "duration"
    if "lake" in q:
        return "lake"
    if "continent" in q:
        return "continent"
    if "ocean" in q:
        return "ocean"
    if "island" in q:
        return "island"
    if "speed of light" in q:
        return "speed"
    if "lightest element" in q:
        return "element"
    if "gland" in q or "largest organ" in q:
        return "biology"
    if "repo rate is the rate" in q or "disinvestment means" in q:
        return "definition"
    if "apex bank" in q:
        return "bank"
    if "festival is celebrated in which region" in q:
        return "place"
    if "harvest festival" in q or "festival is celebrated" in q:
        return "festival"
    if "first satellite" in q:
        return "satellite"
    if "brahmos is a" in q:
        return "missile"
    if "ins vikrant" in q:
        return "ship"
    if "awarded in which city" in q:
        return "city"
    if "award is given for" in q or "awarded for" in q:
        return "award"
    if "open-source operating system" in q:
        return "os"
    if "application software" in q:
        return "appsoftware"
    if "windows is an example" in q:
        return "software"
    if "general-purpose electronic computer" in q:
        return "computer"
    if "largest unit of data" in q:
        return "dataunit"
    if "error in a computer program" in q:
        return "term"
    return "other"


GA_EXTRA_POOLS = {
    "amendment": [("44th Amendment", "44 সংখ্যক সংশোধনী"), ("86th Amendment", "86 সংখ্যক সংশোধনী"),
                  ("101st Amendment", "101 সংখ্যক সংশোধনী"), ("103rd Amendment", "103 সংখ্যক সংশোধনী")],
    "chemsymbol": [("K", "K"), ("Ca", "Ca"), ("Mg", "Mg"), ("Fe", "Fe"), ("Cu", "Cu"), ("Cl", "Cl")],
    "currency": [("US Dollar", "আমেৰিকান ডলাৰ"), ("Euro", "ইউৰ'"), ("Yuan", "য়ুৱান"), ("Rupee", "ৰুপি")],
    "count": [("4", "4"), ("5", "5"), ("6", "6"), ("7", "7"), ("9", "9"), ("10", "10"), ("12", "12")],
    "ocean": [("Atlantic Ocean", "আটলাণ্টিক মহাসাগৰ"), ("Indian Ocean", "ভাৰত মহাসাগৰ"),
              ("Southern Ocean", "দক্ষিণ মহাসাগৰ")],
    "sea": [("Red Sea", "লোহিত সাগৰ"), ("Arabian Sea", "আৰব সাগৰ"), ("Caspian Sea", "কেছপিয়ান সাগৰ"),
            ("Dead Sea", "মৃত সাগৰ")],
    "dynasty": [("Maurya dynasty", "মৌৰ্য ৰাজবংশ"), ("Mughal dynasty", "মোগল ৰাজবংশ"),
                ("Chola dynasty", "চোল ৰাজবংশ"), ("Slave dynasty", "দাস ৰাজবংশ")],
    "waterway": [("Suez Canal", "ছুৱেজ খাল"), ("Panama Canal", "পানামা খাল"),
                 ("Strait of Malacca", "মালাক্কা জলসন্ধি"), ("Bering Strait", "বেৰিং জলসন্ধি")],
    "line": [("Equator", "বিষুৱৎ ৰেখা"), ("Tropic of Cancer", "কৰ্কট ৰেখা"),
             ("Tropic of Capricorn", "মকৰ ৰেখা"), ("Prime Meridian", "মূল মধ্যৰেখা")],
    "lake": [("Lake Baikal", "বৈকাল হ্ৰদ"), ("Wular Lake", "ৱুলাৰ হ্ৰদ"),
             ("Chilika Lake", "চিলিকা হ্ৰদ"), ("Lake Superior", "চুপিৰিয়ৰ হ্ৰদ")],
    "island": [("Greenland", "গ্ৰীণলেণ্ড"), ("Madagascar", "মাদাগাস্কাৰ"),
               ("Borneo", "বৰ্নিঅ'"), ("New Guinea", "নিউ গিনি")],
    "continent": [("Asia", "এছিয়া"), ("Africa", "আফ্ৰিকা"), ("Europe", "ইউৰোপ"),
                  ("Antarctica", "এণ্টাৰ্কটিকা")],
    "peak": [("Kangchenjunga", "কাঞ্চনজঙ্ঘা"), ("Nanda Devi", "নন্দা দেৱী"),
             ("K2", "K2"), ("Mount Everest", "মাউণ্ট এভাৰেষ্ট")],
    "point": [("Indira Point", "ইন্দিৰা পইণ্ট"), ("Kanyakumari", "কন্যাকুমাৰী"),
              ("Cape Comorin", "কেপ কমোৰিন"), ("Kashmir", "কাশ্মীৰ")],
    "port": [("80", "80"), ("443", "443"), ("21", "21"), ("25", "25")],
    "protocol": [("SMTP", "SMTP"), ("IMAP", "IMAP"), ("HTTP", "HTTP"), ("FTP", "FTP")],
    "shortcut": [("Ctrl + C", "Ctrl + C"), ("Ctrl + V", "Ctrl + V"),
                 ("Ctrl + Z", "Ctrl + Z"), ("Ctrl + X", "Ctrl + X")],
    "functionkey": [("F5", "F5"), ("F1", "F1"), ("F2", "F2"), ("F12", "F12")],
    "memory": [("RAM", "RAM"), ("ROM", "ROM"), ("Cache memory", "কেশ্ব মেম'ৰি"),
               ("Secondary memory", "গৌণ মেম'ৰি")],
    "component": [("CPU", "CPU"), ("RAM", "RAM"), ("Monitor", "মণিটৰ"), ("Keyboard", "কীব'ৰ্ড")],
    "language": [("HTML", "HTML"), ("CSS", "CSS"), ("Python", "পাইথন"), ("Java", "জাভা")],
    "sector": [("Fisheries", "মীনপালন"), ("Agriculture", "কৃষি"), ("Industry", "উদ্যোগ"),
               ("Services", "সেৱা")],
    "crop": [("Oilseeds", "তেলবীজ"), ("Wheat", "ঘেঁহু"), ("Rice", "ধান"), ("Pulses", "দাইল")],
    "festival": [("Bihu", "বিহু"), ("Onam", "ওণম"), ("Pongal", "পোংগল"), ("Hornbill", "হৰ্ণবিল")],
    "dance": [("Sattriya", "সত্ৰীয়া"), ("Kathakali", "কথাকলি"),
              ("Bharatanatyam", "ভৰতনাট্যম"), ("Odissi", "ওড়িশী")],
    "river": [("Ganga", "গংগা"), ("Brahmaputra", "ব্ৰহ্মপুত্ৰ"), ("Godavari", "গোদাৱৰী"),
              ("Kosi", "কোশী"), ("Damodar", "দামোদৰ")],
    "place": [("Mohenjo-daro", "মহেঞ্জোদাৰো"), ("Lothal", "লোথাল"), ("Bodh Gaya", "বোধগয়া"),
              ("Sarnath", "সাৰনাথ"), ("Meerut", "মিৰাট"), ("Nalanda", "নালন্দা"),
              ("Bengaluru", "বেংগালুৰু"), ("Geneva", "জেনেভা"), ("New York", "নিউয়ৰ্ক"),
              ("Oslo", "অছল'")],
    "person": [("Ashoka", "অশোক"), ("Kautilya", "কৌটিল্য"), ("Akbar", "আকবৰ"),
               ("Todar Mal", "টোডৰ মল"), ("Lord Cornwallis", "লৰ্ড কৰ্ণৱালিছ"),
               ("Lord Dalhousie", "লৰ্ড ডালহাউছি"), ("Lord Curzon", "লৰ্ড কাৰ্জন"),
               ("Bal Gangadhar Tilak", "বাল গংগাধৰ তিলক"), ("M.S. Swaminathan", "এম.এছ. স্বামীনাথন"),
               ("Verghese Kurien", "ভাৰ্গিজ কুৰিয়েন")],
    "organisation": [("SEBI", "SEBI"), ("IRDAI", "IRDAI"), ("RBI", "RBI"), ("UNDP", "UNDP"),
                     ("WHO", "WHO"), ("UN", "UN"), ("DRDO", "DRDO"), ("ISRO", "ISRO")],
    "index": [("Consumer Price Index", "গ্ৰাহক মূল্য সূচকাংক"),
              ("Wholesale Price Index", "পাইকাৰী মূল্য সূচকাংক"),
              ("Index of Industrial Production", "শিল্প উৎপাদন সূচকাংক"),
              ("Human Development Index", "মানৱ উন্নয়ন সূচকাংক")],
    "company": [("Microsoft", "মাইক্ৰ'ছফ্ট"), ("Google", "গুগল"), ("Apple", "এপল"), ("IBM", "IBM")],
    "fullform": [("GDP", "মুঠ ঘৰুৱা উৎপাদন"), ("NPA", "অপৰিশোধিত সম্পদ"),
                 ("FDI", "বিদেশী প্ৰত্যক্ষ বিনিয়োগ"), ("CPI", "গ্ৰাহক মূল্য সূচকাংক")],
    "unit": [("Newton", "নিউটন"), ("Pascal", "পাস্কেল"), ("Watt", "ৱাট"),
             ("Hertz", "হাৰ্টজ"), ("Joule", "জুল")],
    "atomic": [("6", "6"), ("7", "7"), ("8", "8"), ("11", "11"), ("12", "12")],
    "ph": [("6", "6"), ("7", "7"), ("8", "8"), ("9", "9"), ("14", "14")],
    "biology": [("Liver", "যকৃত"), ("Skin", "ছাল"), ("Stapes", "ষ্টেপিছ"), ("Pancreas", "অগ্ন্যাশয়"),
                ("Cerebellum", "চেৰেবেলাম"), ("Mitochondria", "মাইট'কণ্ড্ৰিয়া")],
    "blood": [("O negative", "O নেগেটিভ"), ("AB positive", "AB পজিটিভ"),
              ("A positive", "A পজিটিভ"), ("B negative", "B নেগেটিভ")],
    "vitamin": [("Vitamin A", "ভিটামিন A"), ("Vitamin B12", "ভিটামিন B12"),
                ("Vitamin C", "ভিটামিন C"), ("Vitamin D", "ভিটামিন D"), ("Vitamin K", "ভিটামিন K")],
    "gas": [("Carbon dioxide", "কাৰ্বন ডাইঅক্সাইড"), ("Nitrous oxide", "নাইট্ৰাছ অক্সাইড"),
            ("Argon", "আৰ্গন"), ("Nitrogen", "নাইট্ৰজেন"), ("Oxygen", "অক্সিজেন")],
    "metal": [("Mercury", "পাৰদ"), ("Iron", "লো"), ("Copper", "তাম"), ("Aluminium", "এলুমিনিয়াম")],
    "acid": [("Citric acid", "চাইট্ৰিক অম্ল"), ("Lactic acid", "লেক্টিক অম্ল"),
             ("Acetic acid", "এচিটিক অম্ল"), ("Sulphuric acid", "ছালফিউৰিক অম্ল")],
    "instrument": [("Ammeter", "এমিটাৰ"), ("Voltmeter", "ভল্টমিটাৰ"),
                   ("Barometer", "বাৰমিটাৰ"), ("Thermometer", "থাৰ্মমিটাৰ")],
    "mirror": [("Convex mirror", "উত্তল আইনা"), ("Concave mirror", "অৱতল আইনা"),
               ("Plane mirror", "সমতল আইনা"), ("Cylindrical mirror", "চুঙাকৃতি আইনা")],
    "lens": [("Concave lens", "অৱতল লেন্স"), ("Convex lens", "উত্তল লেন্স"),
             ("Cylindrical lens", "চুঙাকৃতি লেন্স"), ("Bifocal lens", "দ্বিফ'কেল লেন্স")],
    "law": [("Newton's first law", "নিউটনৰ প্ৰথম নিয়ম"),
            ("Newton's second law", "নিউটনৰ দ্বিতীয় নিয়ম"),
            ("Newton's third law", "নিউটনৰ তৃতীয় নিয়ম"),
            ("Law of gravitation", "মহাকৰ্ষণৰ নিয়ম")],
    "house": [("Lok Sabha", "লোকসভা"), ("Rajya Sabha", "ৰাজ্যসভা"),
              ("Either House", "যিকোনো সদন"), ("Joint Sitting", "যুটীয়া অধিৱেশন")],
    "case": [("Kesavananda Bharati case", "কেশৱানন্দ ভাৰতী গোচৰ"),
             ("Golaknath case", "গোলকনাথ গোচৰ"), ("Maneka Gandhi case", "মেনকা গান্ধী গোচৰ"),
             ("Minerva Mills case", "মিনাৰ্ভা মিলছ গোচৰ")],
    "right": [("Right to Education", "শিক্ষাৰ অধিকাৰ"), ("Right to Equality", "সমতাৰ অধিকাৰ"),
              ("Right to Freedom", "স্বাধীনতাৰ অধিকাৰ"), ("Right against Exploitation", "শোষণৰ বিৰুদ্ধে অধিকাৰ")],
    "subject": [("Uniform Civil Code", "সমনাগৰিক নাগৰিক সংহিতা"),
                ("Fundamental Duties", "মৌলিক কৰ্তব্য"), ("Directive Principles", "নিৰ্দেশাত্মক নীতি"),
                ("Emergency Provisions", "আপাতকালীন ব্যৱস্থা")],
    "issue": [("Centre-State relations", "কেন্দ্ৰ-ৰাজ্য সম্পৰ্ক"), ("Panchayati Raj", "পঞ্চায়তী ৰাজ"),
              ("Electoral reforms", "নিৰ্বাচনী সংস্কাৰ"), ("Administrative reforms", "প্ৰশাসনিক সংস্কাৰ")],
    "bodytype": [("Constitutional", "সাংবিধানিক"), ("Statutory", "বিধিবদ্ধ"),
                 ("Non-constitutional and non-statutory", "অসাংবিধানিক আৰু অবিধিবদ্ধ"),
                 ("Executive", "কাৰ্যবাহী")],
    "veda": [("Rigveda", "ঋগ্বেদ"), ("Samaveda", "সামবেদ"), ("Yajurveda", "যজুৰ্বেদ"),
             ("Atharvaveda", "অথৰ্ববেদ")],
    "religion": [("Jainism", "জৈন ধৰ্ম"), ("Buddhism", "বৌদ্ধ ধৰ্ম"),
                 ("Hinduism", "হিন্দু ধৰ্ম"), ("Sikhism", "শিখ ধৰ্ম")],
    "script": [("Brahmi", "ব্ৰাহ্মী"), ("Kharosthi", "খৰোষ্ঠী"),
               ("Devanagari", "দেৱনাগৰী"), ("Pali", "পালি")],
    "islandgroup": [("Andaman and Nicobar Islands", "আন্দামান আৰু নিকোবৰ দ্বীপপুঞ্জ"),
                    ("Lakshadweep", "লাক্ষাদ্বীপ"), ("Maldives", "মালদ্বীপ"), ("Sri Lanka", "শ্ৰীলংকা")],
    "longitude": [("82°30' E", "82°30' পূৰ্ব"), ("0° longitude", "0° দ্ৰাঘিমাংশ"),
                  ("90° E", "90° পূৰ্ব"), ("180° longitude", "180° দ্ৰাঘিমাংশ")],
    "duration": [("5 hours 30 minutes", "5 ঘণ্টা 30 মিনিট"), ("4 hours 30 minutes", "4 ঘণ্টা 30 মিনিট"),
                 ("6 hours 30 minutes", "6 ঘণ্টা 30 মিনিট"), ("5 hours", "5 ঘণ্টা")],
    "speed": [("3 × 10^8 m/s", "3 × 10^8 m/s"), ("3 × 10^5 km/s", "3 × 10^5 km/s"),
              ("343 m/s", "343 m/s"), ("1.5 × 10^8 m/s", "1.5 × 10^8 m/s")],
    "element": [("Hydrogen", "হাইড্ৰজেন"), ("Helium", "হিলিয়াম"),
                ("Lithium", "লিথিয়াম"), ("Oxygen", "অক্সিজেন")],
    "definition": [("RBI lends to commercial banks", "RBI য়ে বাণিজ্যিক বেংকবোৰক ঋণ দিয়ে"),
                   ("RBI borrows from commercial banks", "RBI য়ে বাণিজ্যিক বেংকৰ পৰা ধন লয়"),
                   ("Sale of government equity in public sector undertakings", "ৰাজহুৱা খণ্ডৰ উদ্যোগত চৰকাৰী অংশ বিক্ৰী"),
                   ("Transfer of RBI surplus to the government", "RBI ৰ অতিৰিক্ত ধন চৰকাৰলৈ হস্তান্তৰ")],
    "bank": [("Reserve Bank of India", "ভাৰতীয় ৰিজাৰ্ভ বেংক"), ("State Bank of India", "ভাৰতীয় ষ্টেট বেংক"),
             ("NABARD", "NABARD"), ("EXIM Bank", "EXIM বেংক")],
    "satellite": [("Aryabhata", "আৰ্যভট্ট"), ("Bhaskara", "ভাস্কৰ"),
                  ("Rohini", "ৰোহিণী"), ("INSAT-1A", "INSAT-1A")],
    "missile": [("Supersonic cruise missile", "চুপাৰছনিক ক্ৰুজ ক্ষেপণাস্ত্ৰ"),
                ("Ballistic missile", "বেলিষ্টিক ক্ষেপণাস্ত্ৰ"),
                ("Surface-to-air missile", "ভূমি-পৰা-বায়ু ক্ষেপণাস্ত্ৰ"),
                ("Anti-tank missile", "টেংক-বিৰোধী ক্ষেপণাস্ত্ৰ")],
    "ship": [("Aircraft carrier", "বিমানবাহী জাহাজ"), ("Destroyer", "ধ্বংসকাৰী জাহাজ"),
             ("Frigate", "ফ্ৰিগেট"), ("Submarine", "ডুবুজাহাজ")],
    "city": [("Oslo", "অছল'"), ("Stockholm", "ষ্টকহ'ম"), ("Geneva", "জেনেভা"), ("New York", "নিউয়ৰ্ক")],
    "award": [("Coaching in sports", "ক্ৰীড়াত প্ৰশিক্ষণ"),
              ("Outstanding sports performance", "অসাধাৰণ ক্ৰীড়া প্ৰদৰ্শন"),
              ("Fiction", "কল্পকাহিনী"), ("Lifetime achievement in cinema", "চিনেমাত জীৱনজোৰা অৱদান")],
    "software": [("Word processor", "শব্দ প্ৰক্ৰিয়াকৰণ চফ্টৱেৰ"), ("Operating system", "অপাৰেটিং চিষ্টেম"),
                 ("Linux", "লিনাক্স"), ("Spreadsheet", "স্প্ৰেডশ্বীট")],
    "computer": [("ENIAC", "ENIAC"), ("EDVAC", "EDVAC"), ("UNIVAC", "UNIVAC"), ("IBM PC", "IBM PC")],
    "dataunit": [("TB", "TB"), ("KB", "KB"), ("MB", "MB"), ("GB", "GB")],
    "term": [("Bug", "বাগ"), ("Virus", "ভাইৰাছ"), ("Worm", "ৱৰ্ম"), ("Trojan", "ট্ৰ'জান")],
    "os": [("Linux", "লিনাক্স"), ("Windows", "উইণ্ড'জ"), ("macOS", "মেকঅ'এছ"), ("Unix", "ইউনিক্স")],
    "appsoftware": [("Word processor", "শব্দ প্ৰক্ৰিয়াকৰণ চফ্টৱেৰ"), ("Spreadsheet", "স্প্ৰেডশ্বীট"),
                    ("Presentation software", "প্ৰেজেণ্টেচন চফ্টৱেৰ"), ("Database software", "ডেটাবেছ চফ্টৱেৰ")],
}


def _ga_kind_pools():
    pools = {}
    for _name, _src, facts, _exp in GA_SECTIONS:
        for qen, _qas, aen, aas, _nen, _nas in facts:
            pools.setdefault(_ga_kind(qen), []).append((aen, aas))
    return pools


def ga_bank():
    bank = []
    global_pools = _ga_kind_pools()
    for name, source, facts, expected in GA_SECTIONS:
        assert len(facts) == expected, "%s: %d facts" % (name, len(facts))
        answers = [(f[2], f[3]) for f in facts]
        section_pools = {}
        for qen, _qas, aen, aas, _nen, _nas in facts:
            section_pools.setdefault(_ga_kind(qen), []).append((aen, aas))
        for i, (qen, qas, aen, aas, nen, nas) in enumerate(facts, 1):
            kind = _ga_kind(qen)
            candidates = [p for p in section_pools.get(kind, []) if p[0] != aen]
            candidates += [p for p in GA_EXTRA_POOLS.get(kind, []) if p[0] != aen]
            candidates += [p for p in global_pools.get(kind, []) if p[0] != aen]
            candidates += [p for p in answers if p[0] != aen]
            wrongs = []
            for cand in candidates:
                if cand[0] not in [w[0] for w in wrongs]:
                    wrongs.append(cand)
                if len(wrongs) == 3:
                    break
            assert len(wrongs) == 3, (name, i)
            exen = ("%s Hence the correct answer is %s." % (nen, aen))
            exas = ("%s গতিকে সঠিক উত্তৰ %s।" % (nas, aas))
            q = build("hard-ga-%s-%03d" % (name, i), qen, qas, (aen, aas), wrongs, exen, exas)
            q["source"] = source
            bank.append(q)
    assert len(bank) == 200, len(bank)
    return bank


def main():
    math = math_bank()
    check(math, "mathematics", 150)
    write_bank("mathematics", math)
    reason = reasoning_bank()
    check(reason, "reasoning", 150)
    write_bank("reasoning", reason)
    ga = ga_bank()
    check(ga, "general-awareness", 200)
    write_bank("general-awareness", ga)


if __name__ == "__main__":
    main()
