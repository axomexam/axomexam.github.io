#!/usr/bin/env python3
"""Build statement-conclusion explanations from the numbers in each statement."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/analytical-critical-reasoning/statement-conclusions/question-001.json'
qs = json.load(open('/tmp/b1358.json', encoding='utf8'))


def parts(en):
    st = re.search(r'Statement: (.*?) Conclusions:', en).group(1).strip()
    I = re.search(r'I\. (.*?)\s+II\.', en).group(1).strip()
    II = re.search(r'II\. (.*)$', en).group(1).strip()
    return st, I, II


def parts_as(q):
    a = q['q']['as']
    m = re.search(r'(\d+) জন সদস্যৰ ভিতৰত (\d+) জন ([^।]+)।', a)
    I = re.search(r'I\. (.*?)\s+II\.', a).group(1).strip().rstrip('।')
    II = re.search(r'II\. (.*)$', a).group(1).strip().rstrip('।')
    return m.group(3).strip(), I, II


def numbers(st):
    m = re.search(r'with (\d+) members, (\d+) are (\w+)', st)
    return int(m.group(1)), int(m.group(2)), m.group(3)


def classify(c, N, K):
    """(holds, reason en, reason as) for one conclusion"""
    pct = 100 * K / N
    ps = f'{pct:g}'
    if re.match(r'^Most of them are \w+', c):
        if K > N / 2:
            return True, f'{K} is more than half of {N}', f'{N} ৰ ভিতৰত {K} জন অৰ্ধেকতকৈ অধিক'
        return False, f'{K} is not more than half of {N}', f'{N} ৰ ভিতৰত {K} জন অৰ্ধেকতকৈ বেছি নহয়'
    if re.match(r'^All of them are \w+', c):
        if K == N:
            return True, f'every one of the {N} belongs to the group', f'{N} জনৰ প্ৰতিজনেই এই শ্ৰেণীৰ'
        return False, f'{N - K} of the {N} are not', f'{N} জনৰ ভিতৰত {N - K} জন এই শ্ৰেণীৰ নহয়'
    if re.match(r'^More than half of them are not \w+', c):
        if N - K > N / 2:
            return True, f'{N - K} of the {N} are outside the group, which is more than half', \
                f'{N} জনৰ ভিতৰত {N - K} জন এই শ্ৰেণীৰ বাহিৰত, সেয়া অৰ্ধেকতকৈ অধিক'
        return False, f'only {N - K} of the {N} are outside the group, which is less than half', \
            f'{N} জনৰ ভিতৰত মাত্ৰ {N - K} জন এই শ্ৰেণীৰ বাহিৰত, সেয়া অৰ্ধেকতকৈ কম'
    if re.match(r'^At least some of them are \w+', c):
        if K >= 1:
            return True, f'{K} of them are in the group, so at least one is', f'{K} জন এই শ্ৰেণীৰ, গতিকে এজনো আছে'
        return False, 'not one of them is in the group', 'এজনো এই শ্ৰেণীৰ নাই'
    if re.match(r'^None of them is \w+', c):
        if K == 0:
            return True, f'not one of the {N} is in the group', f'{N} জনৰ এজনো এই শ্ৰেণীৰ নহয়'
        return False, f'{K} of them are in the group, so "none" is wrong', \
            f'{K} জন এই শ্ৰেণীৰ, গতিকে "কোনো নহয়" ভুল'
    m = re.match(r'^Exactly (\d+)% of them are \w+', c)
    if m:
        x = int(m.group(1))
        if abs(pct - x) < 1e-9:
            return True, f'{K} out of {N} is exactly {ps} per cent', f'{N} ৰ ভিতৰত {K} মানে ঠিক {ps} শতাংশ'
        return False, f'{K} out of {N} is {ps} per cent, not {x}', \
            f'{N} ৰ ভিতৰত {K} মানে {ps} শতাংশ, {x} নহয়'
    if re.match(r'^Only a few of them are \w+', c):
        return False, (f'{K} of {N} is {ps} per cent, and "a few" is a vague word that the count cannot pin to a '
                       f'number'), (f'{N} ৰ ভিতৰত {K} মানে {ps} শতাংশ, আৰু এই সিদ্ধান্তত থকা শব্দটোৱে অস্পষ্ট পৰিমাণ '
                                     f'সূচায় — সংখ্যাই তেনে দাবী নিৰ্দিষ্টভাৱে প্ৰমাণ নকৰে')
    raise SystemExit(f'unclassified conclusion: {c}')


out = {}
for i, q in enumerate(qs):
    st, I, II = parts(q['q']['en'])
    N, K, G = numbers(st)
    noun_as, I_as, II_as = parts_as(q)
    pct = 100 * K / N
    if K > N / 2:
        note, note_as = ('the group is a majority but not the whole', 'এই শ্ৰেণীটো অৰ্ধেকতকৈ অধিক কিন্তু সকলো নহয়')
    elif K == N:
        note, note_as = ('every member belongs to it', 'প্ৰতিজন সদস্যই এই শ্ৰেণীৰ')
    elif K == N / 2:
        note, note_as = ('that is exactly half', 'সেয়া ঠিক আধা')
    else:
        note, note_as = ('the group is a minority', 'এই শ্ৰেণীটো অৰ্ধেকতকৈ কম')

    okI, rI, rI_as = classify(I, N, K)
    okII, rII, rII_as = classify(II, N, K)
    f1 = 'follows' if okI else 'does not follow'
    f2 = 'follows' if okII else 'does not follow'

    if okI and okII:
        lab_en = 'Both conclusions follow, so the option "Both conclusions follow" is the one to mark.'
        lab_as = 'দুয়োটা সিদ্ধান্তই অনুসৰণ কৰে, গতিকে "দুয়োটা সিদ্ধান্ত অনুসৰণ কৰে" উত্তৰটো বাছনি কৰিব।'
        fin, fina = 'both conclusions are forced by the count', 'দুটাও সংখ্যাৰ পৰা নিৰ্ণীত'
    elif okI:
        lab_en = 'Only conclusion I follows, so the option "Only conclusion I follows" is the one to mark.'
        lab_as = 'কেৱল সিদ্ধান্ত I অনুসৰণ কৰে, গতিকে "কেৱল সিদ্ধান্ত I অনুসৰণ কৰে" উত্তৰটো বাছনি কৰিব।'
        fin, fina = 'the first conclusion is forced and the second is not', 'প্ৰথমটো নিৰ্ণীত, দ্বিতীয়টো নহয়'
    elif okII:
        lab_en = 'Only conclusion II follows, so the option "Only conclusion II follows" is the one to mark.'
        lab_as = 'কেৱল সিদ্ধান্ত II অনুসৰণ কৰে, গতিকে "কেৱল সিদ্ধান্ত II অনুসৰণ কৰে" উত্তৰটো বাছনি কৰিব।'
        fin, fina = 'the second conclusion is forced and the first is not', 'দ্বিতীয়টো নিৰ্ণীত, প্ৰথমটো নহয়'
    else:
        lab_en = 'Neither conclusion follows, so the option "Neither conclusion follows" is the one to mark.'
        lab_as = 'এটাও সিদ্ধান্ত অনুসৰণ নকৰে, গতিকে "এটাও সিদ্ধান্ত অনুসৰণ নকৰে" উত্তৰটো বাছনি কৰিব।'
        fin, fina = 'the count forces neither conclusion', 'সংখ্যাই এটাও সিদ্ধান্ত নিৰ্ণয় নকৰে'

    en = (f'Of the {N} members, {K} are {G}, which is {pct:g} per cent, so {note}. Conclusion I ("{I.rstrip(".")}") '
          f'{f1}, because {rI}; conclusion II ("{II.rstrip(".")}") {f2}, because {rII}. {lab_en} '
          f'Check: {fin}.')
    as_ = (f'{N} জনৰ ভিতৰত {K} জন {noun_as}, অৰ্থাৎ {pct:g} শতাংশ, গতিকে {note_as}। সিদ্ধান্ত I '
           f'("{I_as}") {"অনুসৰণ কৰে" if okI else "অনুসৰণ নকৰে"}, কাৰণ {rI_as}। সিদ্ধান্ত II ("{II_as}") '
           f'{"অনুসৰণ কৰে" if okII else "অনুসৰণ নকৰে"}, কাৰণ {rII_as}। {lab_as} পৰীক্ষা: {fina}।')
    out[str(i)] = (en, as_)

json.dump(out, open('audit/expl-sc-1358.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct', len({v[0] for v in out.values()}))
for i in (0, 20, 71, 79):
    print(i, '|', out[str(i)][0])
    print('   AS:', out[str(i)][1])
