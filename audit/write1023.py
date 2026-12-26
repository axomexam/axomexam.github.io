#!/usr/bin/env python3
"""Batch 1023: rebuild every problems-on-ages explanation from the row's own figures.

Each kind is solved again in exact fractions; the working line stays language-neutral so the Assamese side
carries no English, and every "N years" option gets its Assamese reading.
"""
import json
import re
import sys
from fractions import Fraction

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/elementary-mathematics/problems-on-ages/question-001.json'


def show(v):
    v = Fraction(v)
    if v.denominator == 1:
        return str(v.numerator)
    return ('%.2f' % float(v)).rstrip('0').rstrip('.')


def calc(kind, a):
    if kind == 'age_father_twice':
        old, after, gap = a
        return Fraction(gap * (after - 1), old - after)
    if kind == 'age_ratio_sum':
        p, q, total = a
        return Fraction(total * p, p + q)
    if kind == 'age_ratio_after':
        p, q, np_, nq, add = a
        # (pk+add)/(qk+add) = np/nq  ->  k = add(np - nq) / (q*np - p*nq)
        return Fraction(add * (nq - np_), q * np_ - p * nq) * q
    if kind == 'age_ratio_before':
        p, q, np_, nq, sub = a
        return Fraction(sub * (nq - np_), p * nq - q * np_) * q
    if kind == 'age_diff_ratio':
        p, q, diff = a
        return Fraction(diff * q, q - p)
    if kind == 'age_sum_diff':
        total, diff = a
        return Fraction(total + diff, 2)
    if kind == 'age_three_ratio':
        p, q, r, total = a
        return Fraction(total * q, p + q + r)
    if kind == 'age_average':
        avg, p, q = a
        return Fraction(2 * avg * p, p + q)
    if kind == 'age_father_sum':
        factor, total = a
        return Fraction(total, factor + 1)
    if kind == 'age_mother_daughter':
        factor, total, add = a
        return Fraction(total - 2 * add, factor + 1)
    if kind == 'age_ratio_change':
        p, q, np_, nq, add = a
        k = Fraction(add * (nq - np_), q * np_ - p * nq)
        return k * (p + q)
    if kind == 'age_years_ago':
        now, was, sub = a
        return Fraction(sub * (was - 1), was - now)
    if kind == 'age_future_sum':
        total, add = a
        return Fraction(total + 2 * add)
    if kind == 'age_ratio_after_sum':
        p, q, total, add = a
        return Fraction((total - 2 * add) * p, p + q)
    if kind == 'age_father_after':
        factor, father_after, add = a
        return Fraction(father_after - add, factor)
    if kind == 'age_reverse':
        diff, factor, add = a
        return Fraction(diff + add - factor * add, factor - 1)
    if kind == 'age_teacher_student':
        factor, diff = a
        return Fraction(diff, factor - 1)
    if kind == 'age_percent':
        pct, total = a
        return Fraction(total * pct, 100 + pct)
    if kind == 'age_years_since':
        now, was, son = a
        return Fraction(son * (now - 1), now - 1) * 0 + Fraction(son * (was - now), was - 1)
    if kind == 'age_sum_ratio_diff':
        total, p, q = a
        return Fraction(total * abs(q - p), p + q)
    raise SystemExit('unknown kind %s' % kind)


def build(kind, a, key):
    if kind == 'age_father_twice':
        old, after, gap = a
        v = Fraction(gap * (after - 1), old - after)
        return ('Both ages move by the same years, so the future condition is written with the same added years.',
                'দুয়োটা বয়সতে একেই বছৰ যোগ হয়, গতিকে ভৱিষ্যতৰ চৰ্তত একেই যোগ কৰা বছৰ লিখা হয়।',
                '%d x + %d = %d (x + %d); x = %s' % (old, gap, after, gap, show(v)),
                'Leaving the son at x instead of x + %d compares a future father with a present son.' % gap,
                'পুত্ৰক x ধৰি ৰাখিলে ভৱিষ্যতৰ পিতাক বৰ্তমানৰ পুত্ৰৰ লগত তুলনা কৰা হয়।',
                '%d x %s + %d = %d x (%s + %d)' % (old, show(v), gap, after, show(v), gap))
    if kind == 'age_ratio_sum':
        p, q, total = a
        v = Fraction(total * p, p + q)
        return ('A ratio splits the total into equal parts, and each person takes the number of parts named.',
                'অনুপাতে মুঠক সমান ভাগত ভাগ কৰে, আৰু প্ৰত্যেকে নিজৰ নামৰ ভাগ লয়।',
                '%d + %d = %d; %d / %d x %d = %s' % (p, q, p + q, p, p + q, total, show(v)),
                'Taking %d parts for A instead of %d would give B’s age.' % (q, p),
                'A ৰ বাবে %d ভাগৰ সলনি %d ভাগ ললে B ৰ বয়স আহে।' % (p, q),
                '%s + %s = %d' % (show(v), show(Fraction(total * q, p + q)), total))
    if kind == 'age_ratio_after':
        p, q, np_, nq, add = a
        k = Fraction(add * (nq - np_), q * np_ - p * nq)
        v = k * q
        return ('Writing the ages as pk and qk keeps the ratio, and the later ratio then fixes k.',
                'বয়স k ৰ গুণিতক হিচাপে লিখিলে অনুপাত থাকে, আৰু পিছৰ অনুপাতে k নিৰ্ধাৰণ কৰে।',
                '(%d k + %d) / (%d k + %d) = %d/%d; k = %s; B = %d x %s = %s' % (
                    p, add, q, add, np_, nq, show(k), q, show(k), show(v)),
                'Scaling the later ratio by the present parts would make both ages grow by different amounts.',
                'পিছৰ অনুপাতক বৰ্তমানৰ ভাগেৰে স্কেল কৰিলে দুয়োটা বয়স বেলেগ বেলেগকৈ বাঢ়ি যায়।',
                '(%d x %s + %d) / (%d x %s + %d) = %d/%d' % (
                    p, show(k), add, q, show(k), add, np_, nq))
    if kind == 'age_ratio_before':
        p, q, np_, nq, sub = a
        k = Fraction(sub * (nq - np_), p * nq - q * np_)
        v = k * q
        return ('The past ratio is written with the same k and the years taken away from both ages.',
                'অতীতৰ অনুপাতো একেই k ৰে লিখা হয়, আৰু দুয়োটা বয়সৰ পৰা বছৰ বাদ দিয়া হয়।',
                '(%d k - %d) / (%d k - %d) = %d/%d; k = %s; B = %d x %s = %s' % (
                    p, sub, q, sub, np_, nq, show(k), q, show(k), show(v)),
                'Using the present ratio for the past years would keep the ages as they are today.',
                'অতীতৰ বাবে বৰ্তমানৰ অনুপাত ললে আজিৰ বয়সকে ধৰি ৰখা হয়।',
                '(%d x %s - %d) / (%d x %s - %d) = %d/%d' % (
                    p, show(k), sub, q, show(k), sub, np_, nq))
    if kind == 'age_diff_ratio':
        p, q, diff = a
        v = Fraction(diff * q, q - p)
        return ('The difference of the ages is the difference of the parts, so one part is the difference over it.',
                'বয়সৰ পাৰ্থক্য = ভাগৰ পাৰ্থক্য, গতিকে এটা ভাগ = পাৰ্থক্য ÷ ভাগৰ পাৰ্থক্য।',
                '(%d - %d) = %d; %d / %d = %d; %d x %d = %s' % (
                    q, p, q - p, diff, q - p, diff // (q - p), q, diff // (q - p), show(v)),
                'Dividing the difference by the larger part %d would understate one part.' % q,
                'পাৰ্থক্যক ডাঙৰ ভাগ %d ৰে হৰণ কৰিলে এটা ভাগ কমি যায়।' % q,
                '%s - %s = %d' % (show(v), show(Fraction(diff * p, q - p)), diff))
    if kind == 'age_sum_diff':
        total, diff = a
        v = Fraction(total + diff, 2)
        return ('With a sum and a difference, half the sum plus half the difference is the older age.',
                'যোগফল আৰু পাৰ্থক্য থাকিলে যোগফলৰ আধা যোগ পাৰ্থক্যৰ আধা = ডাঙৰ বয়স।',
                '(%d + %d) / 2 = %s' % (total, diff, show(v)),
                'Halving the sum alone (%s) would give the same age to both, which the difference forbids.' % show(
                    Fraction(total, 2)),
                'কেৱল যোগফলৰ আধা (%s) ললে দুয়োকে সমান বয়স দিয়া হয়, যি পাৰ্থক্যৰ বিৰোধী।' % show(
                    Fraction(total, 2)),
                '%s + %s = %d' % (show(v), show(Fraction(total - diff, 2)), total))
    if kind == 'age_three_ratio':
        p, q, r, total = a
        v = Fraction(total * q, p + q + r)
        return ('Three parts of a ratio still share one total, and B takes the middle block.',
                'তিনি ভাগৰ অনুপাতেও একেই মুঠ ভাগ হয়, আৰু B মাজৰ ভাগ লয়।',
                '%d + %d + %d = %d; %d / %d x %d = %s' % (p, q, r, p + q + r, q, p + q + r, total, show(v)),
                'Using only %d + %d as the parts would leave C out of the total.' % (p, q),
                'কেৱল %d + %d ভাগ ধৰিলে C মুঠৰ পৰা বাদ পৰে।' % (p, q),
                '%s + %s + %s = %d' % (show(Fraction(total * p, p + q + r)), show(v),
                                       show(Fraction(total * r, p + q + r)), total))
    if kind == 'age_average':
        avg, p, q = a
        v = Fraction(2 * avg * p, p + q)
        return ('An average of two ages doubles into their sum, and the ratio then splits that sum.',
                'দুই বয়সৰ মাধ্য দুগুণ কৰিলে যোগফল হয়, আৰু অনুপাতে সেই যোগফল ভাগ কৰে।',
                '2 x %d = %d; %d / %d x %d = %s' % (avg, 2 * avg, p, p + q, 2 * avg, show(v)),
                'Splitting the average itself instead of the sum (%s) understates A by half.' % show(
                    Fraction(avg * p, p + q)),
                'যোগফলৰ সলনি মাধ্যই ভাগ কৰিলে (%s) A আধা হৈ কমি যায়।' % show(Fraction(avg * p, p + q)),
                '%s + %s = %d' % (show(v), show(Fraction(2 * avg * q, p + q)), 2 * avg))
    if kind == 'age_father_sum':
        factor, total = a
        v = Fraction(total, factor + 1)
        return ('The son is one part and the father is the named number of parts, so the total has that many plus one.',
                'পুত্ৰ এটা ভাগ আৰু পিতা নিৰ্দিষ্ট সংখ্যক ভাগ, গতিকে মুঠত সিমান যোগ এটা ভাগ হয়।',
                '%d / (%d + 1) = %s' % (total, factor, show(v)),
                'Dividing by %d alone would ignore the son’s own share of the total.' % factor,
                'কেৱল %d ৰে হৰণ কৰিলে পুত্ৰৰ নিজৰ ভাগ পাহৰি যায়।' % factor,
                '%s x %d + %s = %d' % (show(v), factor, show(v), total))
    if kind == 'age_mother_daughter':
        factor, total, add = a
        v = Fraction(total - 2 * add, factor + 1)
        return ('Both ages gain the years, so twice the added years comes off the future total before splitting.',
                'দুয়োটা বয়সতে বছৰ যোগ হয়, গতিকে ভাগ কৰাৰ আগে ভৱিষ্যতৰ মুঠৰ পৰা দুগুণ বছৰ বাদ যায়।',
                '(%d - 2 x %d) / (%d + 1) = %s' % (total, add, factor, show(v)),
                'Splitting the future total without removing the added years would inflate the daughter’s age.',
                'যোগ হোৱা বছৰ নাবাদি ভৱিষ্যতৰ মুঠ ভাগ কৰিলে জীয়েকৰ বয়স বাঢ়ি দেখুৱায়।',
                '(%s + %d) + (%s + %d) = %d' % (show(v), add, show(v * factor), add, total))
    if kind == 'age_ratio_change':
        p, q, np_, nq, add = a
        k = Fraction(add * (nq - np_), q * np_ - p * nq)
        v = k * (p + q)
        return ('The later ratio fixes k, and the present sum is then k times the parts added together.',
                'পিছৰ অনুপাতে k নিৰ্ধাৰণ কৰে, আৰু বৰ্তমানৰ যোগফল = k x ভাগৰ যোগফল।',
                '(%d k + %d)/(%d k + %d) = %d/%d; k = %s; (%d + %d) x %s = %s' % (
                    p, add, q, add, np_, nq, show(k), p, q, show(k), show(v)),
                'Reading the sum straight from the later ratio would add the years to the total twice over.',
                'পিছৰ অনুপাতৰ পৰা পোনে পোনে যোগফল ললে বছৰবোৰ দুইবাৰ যোগ হয়।',
                '%d x %s + %d x %s = %s' % (p, show(k), q, show(k), show(v)))
    if kind == 'age_years_ago':
        now, was, sub = a
        v = Fraction(sub * (was - 1), was - now)
        return ('The same years come off both ages, so the past condition uses x minus that many years on each side.',
                'দুয়োটা বয়সৰ পৰা একেই বছৰ বাদ যায়, গতিকে অতীতৰ চৰ্তত দুইফালে সিমান বছৰ বিয়োগ হয়।',
                '%d x - %d = %d (x - %d); x = %s' % (now, sub, was, sub, show(v)),
                'Subtracting the years from the father only would leave the son at his present age.',
                'কেৱল পিতাৰ পৰা বছৰ বাদ দিলে পুত্ৰ বৰ্তমান বয়সতে থাকে।',
                '%d x %s - %d = %d x (%s - %d)' % (now, show(v), sub, was, show(v), sub))
    if kind == 'age_future_sum':
        total, add = a
        v = Fraction(total + 2 * add)
        return ('Each of the two people gains the years, so the sum gains twice the number of years.',
                'দুজনে বছৰ পায়, গতিকে যোগফলত বছৰৰ দুগুণ যোগ হয়।',
                '%d + 2 x %d = %s' % (total, add, show(v)),
                'Adding the years once (%d) would grow only one of the two people.' % (total + add),
                'বছৰ এবাৰহে যোগ কৰিলে (%d) দুজনৰ এজনহে ডাঙৰ হয়।' % (total + add),
                '%s - %d = %d' % (show(v), 2 * add, total))
    if kind == 'age_ratio_after_sum':
        p, q, total, add = a
        v = Fraction((total - 2 * add) * p, p + q)
        return ('The future sum holds two extra sets of years, and the present sum is then split by the ratio.',
                'ভৱিষ্যতৰ যোগফলত দুটা অতিৰিক্ত বছৰ থাকে, আৰু বৰ্তমানৰ যোগফল অনুপাতে ভাগ কৰে।',
                '%d - 2 x %d = %d; %d / %d x %d = %s' % (total, add, total - 2 * add, p, p + q, total - 2 * add, show(v)),
                'Splitting the future sum directly would credit A with part of the added years.',
                'ভৱিষ্যতৰ যোগফল পোনে পোনে ভাগ কৰিলে A ক যোগ হোৱা বছৰৰ অংশ দিয়া হয়।',
                '%s + %s = %d' % (show(v), show(Fraction((total - 2 * add) * q, p + q)), total - 2 * add))
    if kind == 'age_father_after':
        factor, father_after, add = a
        v = Fraction(father_after - add, factor)
        return ('The father’s future age is turned back into his present age before the multiple is divided.',
                'পিতাৰ ভৱিষ্যতৰ বয়সক প্ৰথমে বৰ্তমানলৈ ঘূৰাই তাৰ পিছত গুণিতকৰে হৰণ কৰা হয়।',
                '(%d - %d) / %d = %s' % (father_after, add, factor, show(v)),
                'Dividing the future age by %d straight away would push the son’s age too high.' % factor,
                'ভৱিষ্যতৰ বয়স পোনে পোনে %d ৰে হৰণ কৰিলে পুত্ৰৰ বয়স বাঢ়ি যায়।' % factor,
                '%s x %d + %d = %d' % (show(v), factor, add, father_after))
    if kind == 'age_reverse':
        diff, factor, add = a
        v = Fraction(diff + add - factor * add, factor - 1)
        return ('The gap between the two ages never changes, so the future condition fixes B from that gap.',
                'দুই বয়সৰ ব্যৱধান কেতিয়াও নসলনি, গতিকে ভৱিষ্যতৰ চৰ্তে সেই ব্যৱধানৰ পৰা B নিৰ্ধাৰণ কৰে।',
                '(x + %d) + %d = %d (x + %d); x = %s' % (diff, add, factor, add, show(v)),
                'Adding the gap to the future age rather than to the present one shifts every year.',
                'ব্যৱধান ভৱিষ্যতৰ বয়সত যোগ কৰিলে আটাইবোৰ বছৰ সলনি হৈ যায়।',
                '(%s + %d) + %d = %d x (%s + %d)' % (show(v), diff, add, factor, show(v), add))
    if kind == 'age_teacher_student':
        factor, diff = a
        v = Fraction(diff, factor - 1)
        return ('The difference is the number of multiple parts taken away from the whole, so it splits by one less.',
                'পাৰ্থক্য = গুণিতকৰ ভাগৰ পাৰ্থক্য, গতিকে এটা কমেৰে হৰণ কৰা হয়।',
                '%d / (%d - 1) = %s' % (diff, factor, show(v)),
                'Dividing by %d would count the difference as if it covered all the parts.' % factor,
                '%d ৰে হৰণ কৰিলে পাৰ্থক্যই আটাইবোৰ ভাগ ঢাকি দিয়া যেন হয়।' % factor,
                '%s x %d - %s = %d' % (show(v), factor, show(v), diff))
    if kind == 'age_percent':
        pct, total = a
        v = Fraction(total * pct, 100 + pct)
        return ('A given as a percentage of B puts A at that many parts of a hundred, so the sum holds a hundred '
                'plus that many parts.',
                'B ৰ তুলনাত A ৰ শতাংশ মানে এশত সিমান ভাগ, গতিকে যোগফল এশ যোগ সিমান ভাগ।',
                '%d / (100 + %d) x %d = %s' % (pct, pct, total, show(v)),
                'Dividing by 100 alone would treat the total as if A were the only person in it.',
                'কেৱল 100 ৰে হৰণ কৰিলে A ই যোগফলৰ একমাত্ৰ অংশ যেন লাগে।',
                '%s x 100 / %s = %d' % (show(v), show(Fraction(total - v)), pct))
    if kind == 'age_years_since':
        now, was, son = a
        v = Fraction(son * (was - now), was - 1)
        return ('The son’s present age is given, so the past multiple is applied to the father and the son together.',
                'পুত্ৰৰ বৰ্তমান বয়স দিয়া আছে, গতিকে অতীতৰ গুণিতক পিতা আৰু পুত্ৰ দুয়োৰে ওপৰত প্ৰয়োগ কৰা হয়।',
                '%d x %d = %d; %d - y = %d (%d - y); y = %s' % (
                    now, son, now * son, now * son, was, son, show(v)),
                'Taking the years from the father alone would leave the son at %d for every past year.' % son,
                'কেৱল পিতাৰ পৰা বছৰ ললে পুত্ৰ প্ৰতিটো অতীত বছৰত %d তে থাকি যায়।' % son,
                '%d - %s = %d x (%d - %s)' % (now * son, show(v), was, son, show(v)))
    if kind == 'age_sum_ratio_diff':
        total, p, q = a
        v = Fraction(total * abs(q - p), p + q)
        return ('The difference of the parts over the whole parts gives the difference of the ages.',
                'ভাগৰ পাৰ্থক্য ÷ মুঠ ভাগ = বয়সৰ পাৰ্থক্য।',
                '(%d - %d) / (%d + %d) x %d = %s' % (q, p, p, q, total, show(v)),
                'Multiplying by the larger part alone (%d) would give an age, not the gap.' % q,
                'কেৱল ডাঙৰ ভাগেৰে (%d) পূৰণ কৰিলে ব্যৱধানৰ সলনি বয়স আহে।' % q,
                '%s x %d / %d = %d' % (show(v), p + q, abs(q - p), total))
    raise SystemExit('unknown kind %s' % kind)


AS_UNITS = [('years', 'বছৰ')]


def as_text(text):
    for en, asm in AS_UNITS:
        text = text.replace(en, asm)
    return text


def repair(qs):
    """Eight rows printed their own answer in the stem, so the inputs move and the key is recomputed."""
    moves = {
        56: ('age_mother_daughter', [5, 70, 8]),
        57: ('age_mother_daughter', [6, 76, 10]),
        59: ('age_mother_daughter', [7, 84, 10]),
        91: ('age_reverse', [24, 3, 8]),
        92: ('age_reverse', [30, 4, 6]),
        94: ('age_reverse', [20, 2, 12]),
        95: ('age_reverse', [48, 3, 8]),
        100: ('age_teacher_student', [4, 45]),
    }
    for i, (kind, args) in moves.items():
        q = qs[i]
        q['_args'] = args
        if kind == 'age_mother_daughter':
            f, total, add = args
            q['q']['en'] = ('A mother is %d times as old as her daughter. After %d years the sum of their ages will '
                            'be %d years. Find the daughter\'s present age.' % (f, add, total))
            q['q']['as'] = ('মাক জীয়েকতকৈ %d গুণ ডাঙৰ। %d বছৰৰ পিছত তেওঁলোকৰ বয়সৰ যোগফল %d বছৰ হব। '
                            'জীয়েকৰ বৰ্তমান বয়স উলিয়াওক।' % (f, add, total))
        elif kind == 'age_reverse':
            diff, factor, add = args
            q['q']['en'] = ('A is %d years older than B. After %d years A will be %d times as old as B. Find B\'s '
                            'present age.' % (diff, add, factor))
            q['q']['as'] = ('A, B তকৈ %d বছৰ ডাঙৰ। %d বছৰৰ পিছত A ৰ বয়স B ৰ %d গুণ হব। B ৰ বৰ্তমান বয়স '
                            'উলিয়াওক।' % (diff, add, factor))
        else:
            factor, diff = args
            q['q']['en'] = ('A teacher is %d times as old as a student. Their ages differ by %d years. Find the '
                            'student\'s age.' % (factor, diff))
            q['q']['as'] = ('শিক্ষক এজন ছাত্ৰতকৈ %d গুণ ডাঙৰ। তেওঁলোকৰ বয়সৰ পাৰ্থক্য %d বছৰ। ছাত্ৰজনৰ বয়স '
                            'উলিয়াওক।' % (factor, diff))
        key = calc(kind, args)
        idx = q['correct']
        spare = [key + 1, key - 1, key + 2]
        vals, k = [], 0
        for pos in range(4):
            if pos == idx:
                vals.append(key)
            else:
                vals.append(spare[k])
                k += 1
        for o, v in zip(q['options'], vals):
            o['en'] = show(v) + ' years'
            o['as'] = show(v) + ' বছৰ'


def main():
    qs = json.load(open(F, encoding='utf8'))
    repair(qs)
    bad = []
    for i, q in enumerate(qs):
        for o in q['options']:
            m = re.fullmatch(r'(\d+(?:\.\d+)?) years', o['en'])
            if m:
                o['as'] = m.group(1) + ' বছৰ'
            elif re.fullmatch(r'[\d.]+', o['en']):
                o['as'] = o['en']
        key = q['options'][q['correct']]['en']
        val = calc(q['_kind'], q['_args'])
        got = Fraction(key.split()[0])
        if got != val:
            bad.append((i, q['_kind'], key, show(val)))
            continue
        desc_en, desc_as, formula, slip_en, slip_as, check = build(q['_kind'], q['_args'], key)
        en = '%s %s. %s Check: "%s".' % (desc_en, formula, slip_en, check)
        asm = '%s %s। %s পৰীক্ষা: "%s" — এই গণনাটোৱে উত্তৰটো ঘূৰাই প্ৰশ্নৰ মানত লৈ যায়।' % (
            desc_as, as_text(formula), slip_as, as_text(check))
        q['explanation'] = {'en': en, 'as': asm}
    if bad:
        raise SystemExit('key mismatch %s' % bad[:8])
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
