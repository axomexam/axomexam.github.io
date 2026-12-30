#!/usr/bin/env python3
"""Build rank/row explanations from each row's own numbers."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/order-ranking/question-001.json'
qs = json.load(open(P, encoding='utf8'))
L = 'ABCD'
OUT = {}


def ordn(n):
    suf = 'th' if 10 <= n % 100 <= 20 else {1: 'st', 2: 'nd', 3: 'rd'}.get(n % 10, 'th')
    return f'{n}{suf}'


def as_txt(t):
    return re.sub(r'(?<=\d)(st|nd|rd|th)\b', '', t)


def num(s):
    m = re.search(r'\d+', s)
    return int(m.group(0)) if m else None


def build(en, key, wrongs):
    """(en, as) explanation for one row."""
    m = re.search(r'In a class of (\d+)(?: students)?, (\w+) ranks? (\d+)(?:st|nd|rd|th) from the top', en) or \
        re.search(r'In a class of (\d+)(?: students)?, (\w+) is (\d+)(?:st|nd|rd|th) from the top', en)
    if m:
        n, name, k = int(m.group(1)), m.group(2), int(m.group(3))
        ans = n - k + 1
        en_t = (f'The class holds {n} students and the person asked about is {ordn(k)} from the top, so {n} - {k} = {n - k} students '
                f'stand below him and counting that same person once more gives {n - k} + 1 = {ans} places from the bottom.')
        as_t = (f'শ্ৰেণীত {n} জন ছাত্ৰ, ওপৰৰ পৰা {k} নম্বৰ, গতিকে তেওঁৰ তলত {n} - {k} = {n - k} জন থাকে '
                f'আৰু তেওঁক ধৰি তলৰ পৰা {n - k} + 1 = {ans} নম্বৰ হয়।')
        why = lambda w: (f'would be right only in a class of {w + k - 1}', f'{w + k - 1} জনৰ শ্ৰেণীতহে শুদ্ধ হ\'লহেঁতেন')
        if any(num(t) == k for _, t in wrongs):
            why0 = lambda w: ((f'just repeats the rank from the top', 'তেওঁৰ ওপৰৰ পৰা স্থানেই') if w == k
                              else (f'would be right only in a class of {w + k - 1}',
                                    f'{w + k - 1} জনৰ শ্ৰেণীতহে শুদ্ধ হ\'লহেঁতেন'))
            why = why0
    else:
        m = re.search(r'In a class of (\d+) students, (\w+) is (\d+)(?:st|nd|rd|th) from the bottom', en)
        if m:
            n, name, k = int(m.group(1)), m.group(2), int(m.group(3))
            ans = n - k + 1
            en_t = (f'Of the {n} students the person asked about is {ordn(k)} from the bottom, so {n} - {k} = {n - k} students sit above '
                    f'her and she makes {n - k} + 1 = {ans} places counted from the top.')
            as_t = (f'{n} জন ছাত্ৰৰ ভিতৰত তলৰ পৰা {k} নম্বৰ, গতিকে তেওঁৰ ওপৰত {n} - {k} = {n - k} জন থাকে '
                    f'আৰু তেওঁক ধৰি ওপৰৰ পৰা {n - k} + 1 = {ans} নম্বৰ হয়।')
            why = lambda w: (f'would be right only in a class of {w + k - 1}', f'{w + k - 1} জনৰ শ্ৰেণীতহে শুদ্ধ হ\'লহেঁতেন')
            if any(num(t) == k for _, t in wrongs):
                why = lambda w: ((f'just repeats the rank from the bottom', 'তেওঁৰ তলৰ পৰা স্থানেই')
                                 if w == k else (f'would be right only in a class of {w + k - 1}',
                                                      f'{w + k - 1} জনৰ শ্ৰেণীতহে শুদ্ধ হ\'লহেঁতেন'))
        else:
            m = re.search(r'In a row, \w+ is (\d+)(?:st|nd|rd|th) from the left and (\d+)(?:st|nd|rd|th) from the '
                          r'right\. How many people are in the row', en)
            if m:
                a, b = int(m.group(1)), int(m.group(2))
                ans = a + b - 1
                en_t = (f'Counting from the left gives {a} places up to him and from the right {b}, but he is counted '
                        f'in both, so the row holds {a} + {b} - 1 = {ans}.')
                as_t = (f'বাওঁফালৰ পৰা {a} নম্বৰ আৰু সোঁফালৰ পৰা {b} নম্বৰ, কিন্তু তেওঁক দুয়োফালে ধৰা হৈছে, গতিকে '
                        f'শাৰীত {a} + {b} - 1 = {ans} জন।')
                why = lambda w: (f'would need the two ranks to add up to {w + 1}; they add to {a + b}',
                                 f'দুয়োটা স্থান যোগফল {w + 1} হ\'ব লাগিলহেঁতেন; যোগফল {a + b}')
            else:
                m = re.search(r'In a row, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left and ([A-Z]) is (\d+)(?:st|nd|rd|th) '
                              r'from the left\. How many people are between them', en)
                if m:
                    a, b = int(m.group(2)), int(m.group(4))
                    ans = abs(a - b) - 1
                    en_t = (f'Both ranks are counted from the left, so the gap is {max(a, b)} - {min(a, b)} = '
                            f'{abs(a - b)} places, and the people strictly between them number '
                            f'{abs(a - b)} - 1 = {ans}.')
                    as_t = (f'দুয়োটা স্থান বাওঁফালৰ পৰা, গতিকে ব্যৱধান {max(a, b)} - {min(a, b)} = {abs(a - b)}, আৰু '
                            f'সেই দুয়োৰ মাজত থকা লোক {abs(a - b)} - 1 = {ans} জন।')
                    why = lambda w: (f'would need them {w + 1} places apart; they are {abs(a - b)} apart',
                                     f'তেওঁলোক {w + 1} স্থান আঁতৰত হ\'ব লাগিলহেঁতেন; তেওঁলোক {abs(a - b)} স্থান আঁতৰত')
                else:
                    m = re.search(r'In a row, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left and ([A-Z]) is (\d+)(?:st|nd|rd|th) '
                                  r'from the right\. After they interchange places, ([A-Z]) becomes (\d+)(?:st|nd|rd|th) from '
                                  r'the left\. How many people are in the row', en)
                    if m:
                        b, c = int(m.group(4)), int(m.group(6))
                        ans = c + b - 1
                        en_t = (f'After the swap {m.group(1)} stands where {m.group(3)} stood, so {m.group(3)} was '
                                f'{ordn(c)} from the left and is {ordn(b)} from the right; the row holds {c} + {b} - 1 = {ans}.')
                        as_t = (f'স্থান সলনিৰ পিছত {m.group(1)} {m.group(3)} ৰ ঠাইত থাকে, গতিকে {m.group(3)} বাওঁফালৰ পৰা '
                                f'{c} নম্বৰ আৰু সোঁফালৰ পৰা {b} নম্বৰ; শাৰীত {c} + {b} - 1 = {ans} জন।')
                        why = lambda w: (f'would need the two ranks to add up to {w + 1}; they add to {c + b}',
                                         f'দুয়োটা স্থান যোগফল {w + 1} হ\'ব লাগিলহেঁতেন; যোগফল {c + b}')
                    else:
                        m = re.search(r'In a row of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left\. What is his '
                                      r'position from the right', en)
                        if m:
                            n, a = int(m.group(1)), int(m.group(3))
                            ans = n - a + 1
                            en_t = (f'The row has {n} people and he is {ordn(a)} from the left, so {n} - {a} = {n - a} stand '
                                    f'to his right and his place from the right is {n - a} + 1 = {ans}.')
                            as_t = (f'শাৰীত {n} জন আৰু তেওঁ বাওঁফালৰ পৰা {a} নম্বৰ, গতিকে তেওঁৰ সোঁফালে {n} - {a} = {n - a} জন '
                                    f'থাকে আৰু সোঁফালৰ পৰা তেওঁৰ স্থান {n - a} + 1 = {ans}।')
                            why = lambda w: ((f'just repeats the place from the left', 'তেওঁৰ বাওঁফালৰ স্থানেই')
                                             if w == a else
                                             (f'would be right only in a row of {w + a - 1}',
                                              f'{w + a - 1} জনৰ শাৰীতহে শুদ্ধ হ\'লহেঁতেন'))
                        else:
                            m = re.search(r'In a row, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left and ([A-Z]) is (\d+)(?:st|nd|rd|th) '
                                          r'from the right, and there are (\d+) people between them\. How many people are in '
                                          r'the row', en)
                            if m:
                                a, b, n = int(m.group(2)), int(m.group(4)), int(m.group(5))
                                ans = a + b + n
                                en_t = (f'{m.group(1)} takes {a} places from the left, {m.group(3)} takes {b} from the right, '
                                        f'and the {n} people between them fill the rest, so the row holds '
                                        f'{a} + {b} + {n} = {ans}.')
                                as_t = (f'{m.group(1)} বাওঁফালৰ পৰা {a} নম্বৰ, {m.group(3)} সোঁফালৰ পৰা {b} নম্বৰ, আৰু মাজৰ '
                                        f'{n} জনে বাকী ঠাই লয়, গতিকে শাৰীত {a} + {b} + {n} = {ans} জন।')
                                why = lambda w: (f'would leave only {w - a - b} people between them; the question says {n}',
                                                 f'তেওঁলোকৰ মাজত {w - a - b} জনহে থাকিলহেঁতেন; প্ৰশ্নত {n} জন')
                            else:
                                m = re.search(r'In a row of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left\. ([A-Z]) '
                                              r'is (\d+) places to the (right|left) of ([A-Z])\. What is ([A-Z])\'s position from '
                                              r'the left', en)
                                if m:
                                    a, k, side = int(m.group(3)), int(m.group(5)), m.group(6)
                                    ans = a + k if side == 'right' else a - k
                                    en_t = (f'{m.group(2)} is {ordn(a)} from the left and {m.group(3)} is {k} places to the '
                                            f'{side}, so the position is {a} {"+" if side == "right" else "-"} {k} = {ans}.')
                                    as_t = (f'{m.group(2)} বাওঁফালৰ পৰা {a} নম্বৰ আৰু {m.group(3)} {k} স্থান '
                                            f'{"সোঁ" if side == "right" else "বাওঁ"}ফালে, গতিকে স্থান {a} '
                                            f'{"+" if side == "right" else "-"} {k} = {ans}।')
                                    why = lambda w: (f'would move {m.group(3)} by {w - a} places, not {k}',
                                                     f'{m.group(3)} ক {k} ৰ সলনি {w - a} স্থান লৈ যোৱা হয়')
                                else:
                                    m = re.search(r'In row A of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the left\. In '
                                                  r'row B of (\d+) people, ([A-Z]) is (\d+)(?:st|nd|rd|th) from the right\. How many '
                                                  r'people are to the right of ([A-Z]) and to the left of ([A-Z]) together', en)
                                    n1, a, n2, b = int(m.group(1)), int(m.group(3)), int(m.group(4)), int(m.group(6))
                                    ans = (n1 - a) + (n2 - b)
                                    en_t = (f'In row A, {n1} - {a} = {n1 - a} people stand to the right of {m.group(2)}; in row B, '
                                            f'{n2} - {b} = {n2 - b} stand to the left of {m.group(5)}. Together '
                                            f'{n1 - a} + {n2 - b} = {ans}.')
                                    as_t = (f'A শাৰীত {m.group(2)} ৰ সোঁফালে {n1} - {a} = {n1 - a} জন; B শাৰীত {m.group(5)} ৰ '
                                            f'বাওঁফালে {n2} - {b} = {n2 - b} জন। দুয়োটা লগে {n1 - a} + {n2 - b} = {ans}।')
                                    why = lambda w: (f'would need the two gaps to add up to {w}; they add to {ans}',
                                                     f'দুয়োটা ব্যৱধানৰ যোগফল {w} হ\'ব লাগিলহেঁতেন; যোগফল {ans}')

    en_out = (f'{en_t} The other choices miss the arithmetic: '
              + '; '.join(f'option {L[j]} — {w} ' + why(num(w))[0] for j, w in wrongs)
              + f'. Check: the rule gives {ans}, so option {L[q["correct"]]} is the one to mark.')
    as_out = (f'{as_t} বাকী বাছনিবোৰ গণনাৰ সৈতে নিমিলে: '
              + '; '.join(f'বিকল্প {L[j]} — {as_txt(w)} ' + why(num(w))[1] for j, w in wrongs)
              + f'। পৰীক্ষা: নিয়মে {ans} দিয়ে, গতিকে {L[q["correct"]]} বাছনি কৰিব।')
    return en_out, as_out


for i, q in enumerate(qs):
    wrongs = [(j, o['en'].strip()) for j, o in enumerate(q['options']) if j != q['correct']]
    OUT[str(i)] = build(q['q']['en'], q['options'][q['correct']]['en'].strip(), wrongs)

json.dump(OUT, open('audit/expl-or-1364.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(OUT), 'distinct', len({v[0] for v in OUT.values()}))
for i in (0, 20, 50):
    print(i, '|', OUT[str(i)][0])
    print('   AS:', OUT[str(i)][1])
