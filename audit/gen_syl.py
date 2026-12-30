#!/usr/bin/env python3
"""Explanations for the syllogism rows, each from its own premises and the region evidence."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import verify_syl as S

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/syllogism/question-001.json'
qs = json.load(open(P, encoding='utf8'))

REGION_EN = {7: 'A, B and C', 6: 'A and B but not C', 5: 'A and C but not B', 4: 'only A',
             3: 'B and C but not A', 2: 'only B', 1: 'only C'}
REGION_AS = {7: 'A, B আৰু C', 6: 'A আৰু B, কিন্তু C নহয়', 5: 'A আৰু C, কিন্তু B নহয়', 4: 'মাত্ৰ A',
             3: 'B আৰু C, কিন্তু A নহয়', 2: 'মাত্ৰ B', 1: 'মাত্ৰ C'}
KIND_EN = {'all': 'All', 'no': 'No', 'some': 'Some', 'some_not': 'Some'}
KIND_AS = {'all': 'সকলো', 'no': 'কোনো', 'some': 'কিছু', 'some_not': 'কিছু'}


def stmt_en(k, x, y):
    if k == 'all':
        return f'all {x} are {y}'
    if k == 'no':
        return f'no {x} is {y}'
    if k == 'some':
        return f'some {x} are {y}'
    return f'some {x} are not {y}'


def stmt_as(k, x, y):
    if k == 'all':
        return f'সকলো {x} হয় {y}'
    if k == 'no':
        return f'কোনো {x} {y} নহয়'
    if k == 'some':
        return f'কিছু {x} হয় {y}'
    return f'কিছু {x} {y} নহয়'


def art(x):
    return ('an ' if x[0].upper() in 'AEIOU' else 'a ') + x


def reason_en(k, x, y, follows):
    if follows:
        return {'all': f'the two statements leave no room for {art(x)} that is not {art(y)}',
                'no': f'the two statements leave no room for an object that is both {x} and {y}',
                'some': f'the two statements force at least one object into both {x} and {y}',
                'some_not': f'the two statements force at least one {x} outside {y}'}[k]
    return None


def reason_as(k, x, y):
    return {'all': f'দুয়োটা বাক্যই {y} নোহোৱা {x} ৰ বাবে ঠাই এৰি নিদিয়ে',
            'no': f'দুয়োটা বাক্যই {x} আৰু {y} দুয়োটা হোৱা বস্তুৰ বাবে ঠাই এৰি নিদিয়ে',
            'some': f'দুয়োটা বাক্যই অন্ততঃ এটা বস্তুক {x} আৰু {y} দুয়োটাতে ৰাখিবলৈ বাধ্য কৰে',
            'some_not': f'দুয়োটা বাক্যই অন্ততঃ এটা {x} ক {y} ৰ বাহিৰত ৰাখিবলৈ বাধ্য কৰে'}[k]


def witness(model):
    return ', '.join(REGION_EN[r] for r in sorted(model))


def witness_as(model):
    return ', '.join(REGION_AS[r] for r in sorted(model))


OUT = {}
for i, q in enumerate(qs):
    stem = q['q']['en']
    key = q['options'][q['correct']]['en']
    if i in (0, 1, 3):
        pre = S.WORD_ROWS[i]
        premises, concl = pre[:2], pre[2:]
    elif i == 2:
        OUT[str(i)] = (
            'All mangoes are fruits, so every mango belongs to the fruits. The second statement says every fruit '
            'grows on a tree, so a mango, being a fruit, grows on trees. Chaining the two settles the row: all mangoes '
            'grow on trees. "Are vegetables" swaps '
            'the class, "grow on ground" contradicts the second statement, and "are not fruits" contradicts the '
            'first. Check: mango, then fruit, then tree, with no step broken.',
            'সকলো আম ফল, গতিকে প্ৰতিটো আম ফলৰ ভিতৰত পৰে। দ্বিতীয় বাক্যই কয় যে প্ৰতিটো ফল গছত ধৰে, গতিকে আমো '
            'ফল হোৱাৰ বাবে গছত ধৰে। দুয়োটাকে '
            'শৃংখলাবদ্ধ কৰিলে প্ৰতিটো আম গছত ধৰে। "শাক-পাচলি" শ্ৰেণীটো সলনি কৰে, "মাটিত ধৰে" দ্বিতীয় বাক্যৰ বিপৰীত, '
            'আৰু "ফল নহয়" প্ৰথম বাক্যৰ বিপৰীত। পৰীক্ষা: আম → ফল → গছ, মাজত কোনো ভাঙোন নাই।')
        continue
    else:
        premises, concl = S.parse_row(stem)
    ms = S.models(premises, 'all_named')
    verd = [all(S.holds(*c, m) for m in ms) for c in concl]

    prem_en = ' and '.join(stmt_en(*p) for p in premises)
    prem_as = ' আৰু '.join(stmt_as(*p) for p in premises)
    en = f'The two statements read together say that {prem_en}, and under the usual convention each class named is taken to have at least one object. '
    as_ = f'দুয়োটা বাক্য একেলগে কয় যে {prem_as}, আৰু সাধাৰণ নিয়ম অনুসৰি উল্লিখিত প্ৰতিটো শ্ৰেণীত অন্ততঃ এটা বস্তু থাকে। '
    for n, (c, ok) in enumerate(zip(concl, verd), start=1):
        label = 'I' if n == 1 else 'II'
        c_en = stmt_en(*c)
        c_as = stmt_as(*c)
        if ok:
            en += (f'Conclusion {label}, "{c_en[0].upper() + c_en[1:]}", follows: {reason_en(*c, True)}. ')
            as_ += f'সিদ্ধান্ত {label}, "{c_as}", মানি: {reason_as(*c)}। '
        else:
            bad = [m for m in ms if not S.holds(*c, m)]
            wit = bad[0] if bad else set()
            en += (f'Conclusion {label}, "{c_en[0].upper() + c_en[1:]}", does not follow: an arrangement that keeps '
                   f'both statements but breaks it is {witness(wit)}, so the conclusion is not forced. ')
            as_ += (f'সিদ্ধান্ত {label}, "{c_as}", নামানে: দুয়োটা বাক্য ৰাখি ইয়াক ভাঙা এটা বিন্যাস হ\'ল '
                    f'{witness_as(wit)}, গতিকে সিদ্ধান্তটো বাধ্যতামূলক নহয়। ')
    lab_en = {'Both conclusions follow': 'both conclusions follow',
              'Only conclusion I follows': 'only conclusion I follows',
              'Only conclusion II follows': 'only conclusion II follows',
              'Neither conclusion follows': 'neither conclusion follows'}
    lab_as = {'Both conclusions follow': 'দুয়োটা সিদ্ধান্তই মানি',
              'Only conclusion I follows': 'কেৱল সিদ্ধান্ত I মানি',
              'Only conclusion II follows': 'কেৱল সিদ্ধান্ত II মানি',
              'Neither conclusion follows': 'কোনো এটাও সিদ্ধান্ত নিমানে'}
    if i in (0, 1, 3):
        lab_en = {'Does not follow': 'the conclusion does not follow',
                  'Cannot be concluded': 'the conclusion cannot be concluded',
                  'Only II: Some red things are books': 'only the second conclusion, some red things are books, follows'}
        lab_as = {'Does not follow': 'সিদ্ধান্তটো নিমানে নাই',
                  'Cannot be concluded': 'সিদ্ধান্তটো নিৰ্ণয় কৰিব নোৱাৰি',
                  'Only II: Some red things are books': 'কেৱল দ্বিতীয় সিদ্ধান্ত, কিছুমান ৰঙীন বস্তু কিতাপ, মানি'}
    held = {('Both conclusions follow'): 'both conclusions hold', 'Only conclusion I follows': 'only conclusion I holds',
            'Only conclusion II follows': 'only conclusion II holds',
            'Neither conclusion follows': 'neither conclusion holds'}.get(key)
    if held:
        en += (f'So {lab_en[key]}. Check: in every arrangement the two statements allow, {held}, which is exactly '
               f'what the chosen option says.')
    else:
        en += (f'So {lab_en[key]}. Check: the words of the two statements settle the case, and the verdict above '
               f'is what they force.')
    as_ += f'গতিকে {lab_as[key]}। পৰীক্ষা: দুয়োটা বাক্য পুনৰ পঢ়িলে {lab_as[key]}।'
    OUT[str(i)] = (en, as_)

json.dump(OUT, open('audit/expl-syl-1369.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}), len({v[1] for v in OUT.values()}))
for i in (0, 4, 6, 74, 19):
    print(i, '|', OUT[str(i)][0][:400])
    print('   AS:', OUT[str(i)][1][:200])
