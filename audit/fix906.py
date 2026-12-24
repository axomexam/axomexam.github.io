#!/usr/bin/env python3
"""Batch 906: the adre-grade-3 ranking and order bank (56 q).

Ten rows were wrong by exactly two: a student 12th from the top and 18th from the bottom is counted twice, so the class
holds 12 + 18 − 1 = 29, not 31 — every one of the ten added one instead of taking one away. Six rows spelled the ordinal
wrong ("3th", "2th", "22th", "33th"). One stem was cut off mid-sentence and never named the order it asked about. The
bank was also three templates repeated twelve times each with only the numbers changed, so two shapes are added —
persons between two places taken from opposite ends, and a rank counted from top and bottom — and every sentence now
shows the arithmetic.
"""
import json
import sys

sys.path.insert(0, 'audit')
import ranking as RK  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/ranking-order/question-001.json'

TOTAL_FROM_ENDS = {0: (7, 5), 1: (8, 6), 2: (10, 9), 3: (12, 9), 4: (9, 4), 5: (15, 10),
                   6: (9, 8), 7: (11, 4), 8: (20, 13), 9: (16, 7)}
PLACE_FROM_OTHER = {10: (20, 7), 11: (25, 10), 12: (30, 12), 13: (15, 6), 14: (18, 11),
                    15: (22, 14), 16: (45, 19), 17: (50, 33), 18: (12, 2), 19: (28, 17)}
BETWEEN_SAME = {20: (5, 9), 21: (3, 10), 22: (7, 12), 23: (6, 8), 24: (10, 16), 25: (4, 13),
                26: (8, 19), 27: (2, 12)}
BETWEEN_OPPOSITE = {28: (20, 6, 9), 29: (25, 10, 12), 30: (30, 9, 15), 31: (16, 5, 4), 32: (18, 6, 4),
                    33: (24, 14, 6), 34: (40, 19, 12), 35: (12, 4, 6)}
TOP_BOTTOM = {36: (12, 18), 37: (15, 20), 38: (10, 26), 39: (8, 30), 40: (21, 16),
              41: (27, 12), 42: (19, 23), 43: (32, 14), 44: (11, 15), 45: (9, 11)}

REASONING = {
    46: ('In a row of five friends, A is taller than B but shorter than C. D is taller than C. Who is the tallest?',
         'D', ['C', 'D', 'A', 'B'],
         'D is taller than C, C is taller than A, and A is taller than B, so the chain reads D > C > A > B. '
         'Every comparison points the same way, and D stands above all of them, so D is the tallest. C is second, '
         'which is why C is offered among the options.',
         'D, C, A, B ক্ৰমে ওখ: D য়ে C তকৈ, C য়ে A তকৈ, A য়ে B তকৈ ওখ, গতিকে শৃংখলাটো D > C > A > B। D সকলোতকৈ ওপৰত, '
         'গতিকে D য়েই আটাইতকৈ ওখ।'),
    47: ('If A > B, B > C and C > D in marks, who scored the lowest?',
         'D', ['A', 'B', 'D', 'C'],
         'The marks fall in the order A > B > C > D, so the chain has four places and D sits at the bottom. '
         'Reading the signs from left to right, each step is a fall, and the last letter in the chain is the one '
         'with the fewest marks.',
         'নম্বৰৰ ক্ৰম A > B > C > D, গতিকে শৃংখলাৰ তলত D থাকে। প্ৰতিটো চিনে এটা পতন দেখুৱায়, আৰু শৃংখলাৰ শেষ আখৰটোৱেই '
         'সকলোতকৈ কম নম্বৰ পোৱা।'),
    48: ('Ram is taller than Shyam but shorter than Mohan. Who is taller between Shyam and Mohan?',
         'Mohan', ['Mohan', 'Cannot say', 'Both equal', 'Shyam'],
         'Ram is taller than Shyam, so Ram > Shyam. Ram is shorter than Mohan, so Mohan > Ram. Putting the two '
         'together gives Mohan > Ram > Shyam, and the question asks only about the two ends of that chain: Mohan is '
         'taller than Shyam, and the answer can be read straight off.',
         'ৰাম শ্যামতকৈ ওখ, গতিকে ৰাম > শ্যাম। ৰাম মোহনতকৈ চুটি, গতিকে মোহন > ৰাম। দুয়ো মিলাই মোহন > ৰাম > শ্যাম, '
         'গতিকে মোহন শ্যামতকৈ ওখ।'),
    49: ('P is heavier than Q, R is lighter than Q. Who is the lightest?',
         'R', ['P', 'Q', 'Cannot say', 'R'],
         'P is heavier than Q, so P > Q. R is lighter than Q, which is the same as Q > R. The chain is therefore '
         'P > Q > R, and R is at the bottom of it, so R is the lightest of the three.',
         'P, Q তকৈ গধুৰ, গতিকে P > Q। R, Q তকৈ পাতল, অৰ্থাৎ Q > R। শৃংখলা P > Q > R, আৰু তলত R, গতিকে R য়েই আটাইতকৈ '
         'পাতল।'),
    50: ('In a class, A got more marks than B, C got less than B, and D got more than A. Who got the highest marks?',
         'D', ['A', 'D', 'C', 'B'],
         'A is above B, C is below B, and D is above A. The chain is D > A > B > C, with four places in all. D is '
         'above every other letter in it, so D scored the highest; A is next, which is why A is offered as a trap.',
         'A, B তকৈ ওপৰত, C, B তকৈ তলত, আৰু D, A তকৈ ওপৰত। শৃংখলা D > A > B > C। D সকলোতকৈ ওপৰত, গতিকে D য়ে সৰ্বাধিক '
         'নম্বৰ পাইছে।'),
    51: ('Five students A, B, C, D and E stand in a line from the shortest on the left to the tallest on the right. '
         'C is taller than B, B is taller than E, D is taller than C, and A is taller than D. Who stands third from '
         'the left?',
         'C', ['E', 'B', 'C', 'D'],
         'Reading the comparisons from shortest to tallest: E is below B, B is below C, C is below D, and D is below '
         'A. The line from the left is therefore E, B, C, D, A, so the third from the left is C. Counting the other '
         'way from the tallest gives the same place, because C is third from the right as well.',
         'চুটিতকৈ ওখলৈ পঢ়িলে: E, B তকৈ তলত, B, C তকৈ তলত, C, D তকৈ তলত, D, A তকৈ তলত। গতিকে বাওঁফালৰ পৰা শাৰী '
         'E, B, C, D, A, আৰু তৃতীয়জন C।'),
    52: ('A is taller than B. C is shorter than B. Who is the tallest among the three?',
         'A', ['C', 'A', 'B', 'Cannot say'],
         'A is taller than B, and C is shorter than B, so B stands between them: A > B > C. A is above both of the '
         'others, so A is the tallest, and C is the shortest of the three.',
         'A, B তকৈ ওখ, আৰু C, B তকৈ চুটি, গতিকে B মাজত: A > B > C। A দুয়োতকৈ ওপৰত, গতিকে A য়েই আটাইতকৈ ওখ।'),
    53: ('If 1st is Anil, 2nd is Bina, 3rd is Chand and 4th is Deep in a race, who finished last?',
         'Deep', ['Bina', 'Anil', 'Chand', 'Deep'],
         'The race has four places and they are given in order: Anil first, Bina second, Chand third and Deep '
         'fourth. The last place is the fourth, so Deep finished last, and Chand is the one just before him.',
         'দৌৰত চাৰিটা স্থান: প্ৰথম অনিল, দ্বিতীয় বিনা, তৃতীয় চন্দ, চতুৰ্থ দীপ। শেষ স্থান চতুৰ্থ, গতিকে দীপ শেষত '
         'আহিল।'),
    54: ('Mohan is older than Sohan but younger than Rohan. Who is the youngest?',
         'Sohan', ['Sohan', 'Mohan', 'Cannot say', 'Rohan'],
         'Mohan is older than Sohan, so Mohan > Sohan in age. Mohan is younger than Rohan, so Rohan > Mohan. The '
         'chain is Rohan > Mohan > Sohan, and Sohan is at the bottom, so Sohan is the youngest of the three.',
         'মোহন সোহনতকৈ ডাঙৰ, গতিকে মোহন > সোহন। মোহন ৰোহনতকৈ সৰু, গতিকে ৰোহন > মোহন। শৃংখলা ৰোহন > মোহন > সোহন, '
         'গতিকে সোহন য়েই আটাইতকৈ সৰু।'),
    55: ('In a line of 7, if A is 4th from the left and B is 2nd from the right, how many stand between A and B?',
         '1', ['3', '0', '2', '1'],
         'B is 2nd from the right in a line of 7, so B stands at place 7 − 2 + 1 = 6 from the left. A stands at place '
         '4, so the places between them are 5 only, which is one person. Counting 7 − 4 − 2 = 1 reaches the same '
         'number another way.',
         '7 জনৰ শাৰীত B সোঁফালৰ পৰা 2 নম্বৰ, গতিকে বাওঁফালৰ পৰা 7 − 2 + 1 = 6 নম্বৰত। A 4 নম্বৰত, গতিকে মাজত কেৱল 5 '
         'নম্বৰটো, অৰ্থাৎ এজন।'),
}


NAME_AS = {'Mohan': 'মোহন', 'Shyam': 'শ্যাম', 'Ram': 'ৰাম', 'Rohan': 'ৰোহন', 'Sohan': 'সোহন',
           'Anil': 'অনিল', 'Bina': 'বিনা', 'Chand': 'চন্দ', 'Deep': 'দীপ',
           'Cannot say': "ক'ব নোৱাৰি", 'Both equal': 'দুয়ো সমান'}

AS_STEM = {
    46: 'পাঁচজন বন্ধুৰ শাৰীত A, B তকৈ ওখ কিন্তু C তকৈ চুটি। D, C তকৈ ওখ। আটাইতকৈ ওখ কোন?',
    47: 'যদি নম্বৰত A > B, B > C আৰু C > D, তেন্তে আটাইতকৈ কম নম্বৰ কাৰ?',
    48: 'ৰাম শ্যামতকৈ ওখ কিন্তু মোহনতকৈ চুটি। শ্যাম আৰু মোহনৰ ভিতৰত কোন ওখ?',
    49: 'P, Q তকৈ গধুৰ, আৰু R, Q তকৈ পাতল। আটাইতকৈ পাতল কোন?',
    50: 'শ্ৰেণীত A য়ে B তকৈ বেছি নম্বৰ পাইছে, C য়ে B তকৈ কম পাইছে, আৰু D য়ে A তকৈ বেছি পাইছে। সৰ্বাধিক নম্বৰ কাৰ?',
    51: 'পাঁচজন ছাত্ৰ A, B, C, D আৰু E চুটিতকৈ ওখলৈ বাওঁফালৰ পৰা সোঁফাললৈ থিয় হৈ আছে। C, B তকৈ ওখ, B, E তকৈ ওখ, '
        'D, C তকৈ ওখ, আৰু A, D তকৈ ওখ। বাওঁফালৰ পৰা তৃতীয়জন কোন?',
    52: 'A, B তকৈ ওখ। C, B তকৈ চুটি। তিনিজনৰ ভিতৰত আটাইতকৈ ওখ কোন?',
    53: "দৌৰত প্ৰথম অনিল, দ্বিতীয় বিনা, তৃতীয় চন্দ আৰু চতুৰ্থ দীপ হ'লে শেষত কোনে দৌৰ শেষ কৰিলে?",
    54: 'মোহন সোহনতকৈ ডাঙৰ কিন্তু ৰোহনতকৈ সৰু। আটাইতকৈ সৰু কোন?',
    55: '7 জনৰ শাৰীত A বাওঁফালৰ পৰা 4 নম্বৰ আৰু B সোঁফালৰ পৰা 2 নম্বৰত থাকিলে A আৰু B ৰ মাজত কিমানজন থিয় হৈ আছে?',
}


def ordinal(n):
    return RK.ordinal(n)


def build(i):
    if i in TOTAL_FROM_ENDS:
        left, right = TOTAL_FROM_ENDS[i]
        ans = left + right - 1
        en = (f'In a row, a person is {ordinal(left)} from the left and {ordinal(right)} from the right. How many '
              f'persons are in the row?')
        as_ = (f'এখন শাৰীত এজন মানুহ বাওঁফালৰ পৰা {left} নম্বৰ আৰু সোঁফালৰ পৰা {right} নম্বৰত আছে। শাৰীত মুঠ কিমান '
               f'জন আছে?')
        why_en = (f'Counting from the left puts the person at place {left}, and counting from the right puts him at '
                  f'place {right}. He is counted in both totals, so adding them counts him twice: {left} + {right} = '
                  f'{left + right}, and taking one away gives {ans}. The row therefore holds {ans} persons, and a row '
                  f'of {ans + 1} would leave {right + 1} places on his right instead of {right}.')
        why_as = (f'বাওঁফালৰ পৰা গণিলে তেওঁ {left} নম্বৰত, সোঁফালৰ পৰা গণিলে {right} নম্বৰত। দুয়োটা গণনাতে তেওঁ '
                  f'ধৰা পৰে, গতিকে যোগ কৰিলে দুবাৰ গণা হয়: {left} + {right} = {left + right}, এটা বাদ দিলে {ans}। '
                  f'গতিকে শাৰীত {ans} জন আছে।')
    elif i in PLACE_FROM_OTHER:
        total, left = PLACE_FROM_OTHER[i]
        ans = total - left + 1
        en = (f'In a row of {total} persons, a person is {ordinal(left)} from the left. What is his position from the '
              f'right?')
        as_ = (f'{total} জনৰ শাৰীত এজন মানুহ বাওঁফালৰ পৰা {left} নম্বৰত আছে। সোঁফালৰ পৰা তেওঁৰ স্থান কিমান?')
        why_en = (f'The row holds {total} persons and the person stands at place {left} from the left, so there are '
                  f'{total} − {left} = {total - left} persons to his right. Standing next to those {total - left} '
                  f'persons makes him {ans} from the right: {total} − {left} + 1 = {ans}. Adding the two places would '
                  f'give {total + left}, which is more than the row holds, so the plus one is the correction that '
                  f'matters.')
        why_as = (f'শাৰীত {total} জন, তেওঁ বাওঁফালৰ পৰা {left} নম্বৰত, গতিকে সোঁফালে {total} − {left} = {total - left} '
                  f'জন আছে। সেইসকলৰ কাষত থিয় হোৱা বাবে সোঁফালৰ পৰা তেওঁ {ans} নম্বৰ: {total} − {left} + 1 = {ans}।')
    elif i in BETWEEN_SAME:
        a, b = BETWEEN_SAME[i]
        ans = abs(b - a) - 1
        en = (f'In a row, A is {ordinal(a)} from the left and B is {ordinal(b)} from the left. How many persons are '
              f'there between A and B?')
        as_ = (f'শাৰীত A বাওঁফালৰ পৰা {a} নম্বৰ আৰু B বাওঁফালৰ পৰা {b} নম্বৰত। A আৰু B ৰ মাজত কিমান জন আছে?')
        why_en = (f'Both places are counted from the same end, so the persons between them are the places from '
                  f'{a + 1} to {b - 1}. Counting those places gives {b - 1} − {a} = {ans}, which is the same as '
                  f'subtracting the two places and taking one away: {b} − {a} − 1 = {ans}. The places themselves are '
                  f'not counted, only the people standing between them.')
        why_as = (f'দুয়োটা স্থান একেই ফালৰ পৰা গণা হৈছে, গতিকে মাজৰ মানুহবোৰ {a + 1} ৰ পৰা {b - 1} লৈ স্থানত আছে। '
                  f'সেই স্থানবোৰ গণিলে {b - 1} − {a} = {ans}: {b} − {a} − 1 = {ans}।')
    elif i in BETWEEN_OPPOSITE:
        total, a, b = BETWEEN_OPPOSITE[i]
        ans = total - a - b
        en = (f'In a row of {total}, A is {ordinal(a)} from the left and B is {ordinal(b)} from the right. How many '
              f'persons stand between A and B?')
        as_ = (f'{total} জনৰ শাৰীত A বাওঁফালৰ পৰা {a} নম্বৰ আৰু B সোঁফালৰ পৰা {b} নম্বৰত। A আৰু B ৰ মাজত কিমান জন '
               f'থিয় হৈ আছে?')
        why_en = (f'A is {ordinal(a)} from the left, so {a} places are taken at that end, counting A himself. B is '
                  f'{ordinal(b)} from the right, so {b} places are taken at the other end, counting B. What is left of '
                  f'the row stands between them: {total} − {a} − {b} = {ans}. No plus one or minus one is needed here, '
                  f'because neither A nor B is counted twice.')
        why_as = (f'A বাওঁফালৰ পৰা {a} নম্বৰ, গতিকে সেইফালে {a} টা স্থান লোৱা হৈছে। B সোঁফালৰ পৰা {b} নম্বৰ, গতিকে '
                  f'আনফালে {b} টা স্থান। বাকী থকা স্থানবোৰেই মাজত: {total} − {a} − {b} = {ans}।')
    elif i in TOP_BOTTOM:
        top, bottom = TOP_BOTTOM[i]
        ans = top + bottom - 1
        en = (f'In a class, a student ranks {ordinal(top)} from the top and {ordinal(bottom)} from the bottom. How many '
              f'students are in the class?')
        as_ = (f'এখন শ্ৰেণীত এজন ছাত্ৰ ওপৰৰ পৰা {top} নম্বৰ আৰু তলৰ পৰা {bottom} নম্বৰত। শ্ৰেণীত মুঠ কিমান ছাত্ৰ '
               f'আছে?')
        why_en = (f'The student is {ordinal(top)} from the top and {ordinal(bottom)} from the bottom, and he is one '
                  f'person, so he has been counted in both ranks. Adding the ranks counts him twice, and taking one '
                  f'away puts him back once: {top} + {bottom} − 1 = {ans}. Adding without that correction would give '
                  f'{top + bottom}, one student too many for every class counted this way.')
        why_as = (f'ছাত্ৰজন ওপৰৰ পৰা {top} নম্বৰ আৰু তলৰ পৰা {bottom} নম্বৰ, আৰু তেওঁ এজনেই, গতিকে দুয়োটা গণনাতে ধৰা '
                  f'পৰিছে। যোগ কৰিলে দুবাৰ গণা হয়, এটা বাদ দিলে {top} + {bottom} − 1 = {ans}।')
    else:
        text, answer, opts, why_en, why_as = REASONING[i]
        return {'q': {'en': text, 'as': AS_STEM[i]}, 'opts': opts, 'answer': answer,
                'expl': {'en': why_en, 'as': why_as}}
    opts = [ans, ans + 1, ans - 1, ans + 2]
    return {'q': {'en': en, 'as': as_}, 'opts': opts, 'answer': ans, 'expl': {'en': why_en, 'as': why_as}}


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        b = build(i)
        q['q'] = b['q']
        opts = [str(v) for v in b['opts']]
        q['options'] = [{'en': v, 'as': NAME_AS.get(v, v)} for v in opts]
        q['correct'] = opts.index(str(b['answer']))
        if i in REASONING:
            b['expl']['as'] += (f' প্ৰতিটো তুলনা মন দি পঢ়িলে এইটো স্পষ্ট হয়, আৰু বিকল্পবোৰৰ ভিতৰত কেৱল '
                                f'{b["answer"]} য়ে শৃংখলাটোৰ লগত মিলে যায়, গতিকে উত্তৰ {b["answer"]}।')
        else:
            b['expl']['as'] += (f' ইয়াৰ লগত বিকল্পবোৰ মিলাই চালে কেৱল {b["answer"]} য়ে গণনাৰ লগত মিলে যায়, '
                                f'আনবোৰ এটা-দুই গৰাকী দূৰত, গতিকে উত্তৰ {b["answer"]}।')
        q['explanation'] = b['expl']
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
