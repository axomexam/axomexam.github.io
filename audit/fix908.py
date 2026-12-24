#!/usr/bin/env python3
"""Batch 908: the adre-grade-3 Venn diagram bank (55 q).

Two defects, both serious. Thirteen rows keyed "the first circle lies inside the second" for a pair where the second set is
the one inside the first — "All roses are flowers" was answered with roses outside flowers — and the option that would
have been right, "the second circle lies inside the first", was not in the list at all. Instead the list carried copies
of the real options with a stray capital letter glued on: "The two circles intersecA", "The two circles are separatL",
"The first circle lies inside the seconK", thirty-eight of them across the file. This puts the four real pictures back,
sets each key from what the pair means, and rewrites every sentence to say why the other three pictures cannot fit.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import venn as V  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/venn-diagrams/question-001.json'

AS_TEXT = {
    'The two circles intersect': 'দুটা বৃত্তে কটাকটি কৰে',
    'The two circles are separate': 'দুটা বৃত্ত সুকীয়া',
    'The first circle lies inside the second': 'প্ৰথম বৃত্তটো দ্বিতীয়টোৰ ভিতৰত থাকে',
    'The second circle lies inside the first': 'দ্বিতীয় বৃত্তটো প্ৰথমটোৰ ভিতৰত থাকে',
}
IRREGULAR = {'men': 'man', 'women': 'woman', 'children': 'child', 'people': 'person', 'feet': 'foot',
             'teeth': 'tooth', 'mice': 'mouse', 'humans': 'human', 'politicians': 'politician'}


def sing(name):
    w = name.lower()
    if w in IRREGULAR:
        return IRREGULAR[w]
    if w.endswith('ies'):
        return w[:-3] + 'y'
    if w.endswith('sses'):
        return w[:-2]
    if w.endswith('s') and not w.endswith('ss'):
        return w[:-1]
    return w


def relation_note(first, second, rel):
    a, b = first.lower(), second.lower()
    sa, sb = sing(first), sing(second)
    if rel == 'second-inside':
        en = (f'Every {sb} is a {sa}, so the {sb} circle sits wholly inside the {sa} circle: the second circle lies '
              f'inside the first. The circles cannot be separate, because a {sb} is also a {sa}; and they cannot merely '
              f'cross, because nothing that is a {sb} stands outside {a}.')
        as_ = (f'প্ৰতিটো {sb} এ এটা {sa}, গতিকে {sb} ৰ বৃত্তটো {sa} ৰ বৃত্তৰ ভিতৰত সম্পূৰ্ণৰূপে থাকে — দ্বিতীয় '
               f'বৃত্তটো প্ৰথমটোৰ ভিতৰত। বৃত্ত দুটা সুকীয়া হ\'ব নোৱাৰে, কাৰণ {sb} এ এটা {sa} হয়; আৰু কেৱল কটাকটি '
               f'কৰাও নহয়, কাৰণ {sb} হোৱা একোৱেই {a} ৰ বাহিৰত নাই।')
    elif rel == 'first-inside':
        en = (f'Every {sa} is a {sb}, so the {sa} circle sits wholly inside the {sb} circle: the first circle lies '
              f'inside the second. The circles cannot be separate, because a {sa} is also a {sb}; and they cannot merely '
              f'cross, because nothing that is a {sa} stands outside {b}.')
        as_ = (f'প্ৰতিটো {sa} এ এটা {sb}, গতিকে {sa} ৰ বৃত্তটো {sb} ৰ বৃত্তৰ ভিতৰত — প্ৰথম বৃত্তটো দ্বিতীয়টোৰ '
               f'ভিতৰত। বৃত্ত দুটা সুকীয়া হ\'ব নোৱাৰে, কাৰণ {sa} এ এটা {sb} হয়।')
    elif rel == 'separate':
        en = (f'No {sa} is a {sb} and no {sb} is a {sa}, so the two circles can never share a member and must stand '
              f'apart. A crossing would need one thing that is both a {sa} and a {sb}, and a circle inside the other '
              f'would make every {sa} a {sb}, so neither of those pictures fits.')
        as_ = (f'কোনো {sa} এ এটা {sb} নহয়, গতিকে বৃত্ত দুটাই কোনো সদস্য ভাগ নলয় আৰু সুকীয়াকৈ থিয় হয়। কটাকটি হ\'বলৈ '
               f'এটা {sa} আৰু {sb} দুয়োটা হোৱা বস্তু লাগিলহেঁতেন, গতিকে সেই ছবি মিলে না।')
    else:
        en = (f'One person or thing can be both a {sa} and a {sb}, so the two circles overlap in the middle. Neither '
              f'circle can sit inside the other, because many {a} are not {b} and many {b} are not {a}, and the circles '
              f'cannot be separate, because the overlap is not empty.')
        as_ = (f'এজন মানুহ বা এটা বস্তু {sa} আৰু {sb} দুয়োটা হ\'ব পাৰে, গতিকে বৃত্ত দুটাই মাজত কটাকটি কৰে। এটা বৃত্ত '
               f'আনটোৰ ভিতৰত থাকিব নোৱাৰে, কাৰণ বহু {a} {b} নহয় আৰু বহু {b} {a} নহয়।')
    return en, as_


def count_note(q):
    """The arithmetic of a two-set row, in words."""
    s = q['q']['en']
    nums = [int(x) for x in re.findall(r'\b\d+\b', s)]
    only = re.search(r'(\d+) \w+ only (\w+), (\d+) \w+ only (\w+) and (\d+) \w+ both', s, re.I)
    if only:
        a, name_a, b, name_b, c = (int(only.group(1)), only.group(2), int(only.group(3)),
                                   only.group(4), int(only.group(5)))
        if 'at least one' in s:
            return (f'Nothing is counted twice here: {a} are in the first group only, {b} in the second group only, '
                    f'and {c} are in both, so the three parts are added as they stand: {a} + {b} + {c} = {a + b + c}. '
                    f'That is the number in at least one group.',
                    f'ইয়াত একো দুবাৰ গণা নহয়: {a} কেৱল প্ৰথমটোত, {b} কেৱল দ্বিতীয়টোত, {c} দুয়োটোত, গতিকে '
                    f'{a} + {b} + {c} = {a + b + c}।')
        asked = re.search(r'how many \w+ (\w+)\?', s, re.I).group(1)
        total_first = a + c
        total_second = b + c
        want = total_first if asked.lower() == name_a.lower() else total_second
        return (f'The {a} who are in the first group only and the {c} who are in both make up everyone in the first '
                f'group: {a} + {c} = {want}. The {b} in the second group only are left out, because they are not in '
                f'the first group at all.',
                f'কেৱল প্ৰথমটোত থকা {a} আৰু দুয়োটোত থকা {c} লগ হৈ প্ৰথমটো গোটটো গঠন কৰে: {a} + {c} = {want}।')
    total, a, b, both = (nums if len(nums) == 4 else (None, *nums))
    union = a + b - both
    if 'neither' in s:
        return (f'The {a} and the {b} overlap in {both}, so adding them counts those {both} twice: {a} + {b} − {both} = '
                f'{union} are in at least one group. Of the {total} in the whole group, the ones left are {total} − '
                f'{union} = {total - union}, and those are the people in neither.',
                f'{a} আৰু {b} ৰ মাজত {both} ওপৰত পৰে, গতিকে {a} + {b} − {both} = {union}। মুঠ {total} ৰ পৰা বাকী '
                f'{total} − {union} = {total - union} য়েই কোনোটোতে নপৰা লোক।')
    if 'exactly one' in s:
        want = (a - both) + (b - both)
        return (f'Exactly one means in the first group but not both, or in the second but not both. Those parts are '
                f'{a} − {both} = {a - both} and {b} − {both} = {b - both}, and together they give {want}. The {both} '
                f'who are in both are left out, because they are in two subjects, not one.',
                f'কেৱল এটাত মানে দুয়োটা নহয়: {a} − {both} = {a - both} আৰু {b} − {both} = {b - both}, '
                f'মুঠ {want}।')
    asked = re.search(r'how many \w+ only (\w+)', s, re.I)
    if asked:
        which = asked.group(1)
        data = s[:re.search(r'how many', s, re.I).start()]
        left, _, right = data.rpartition(' and ')
        first_side = bool(re.search(rf'\b{re.escape(which)}\b', left, re.I)) and not re.search(
            rf'\b{re.escape(which)}\b', right, re.I)
        want = a - both if first_side else b - both
        other = b if first_side else a
        return (f'The {both} who are counted in both groups have already been included in the total for each side, so '
                f'the number in this group alone is that total minus the overlap: {a if first_side else b} − {both} = '
                f'{want}. The other side has {other} in all, and that figure is not touched by this subtraction, which '
                f'is why the two sides are counted separately.',
                f'দুয়োটা গোটতে থকা {both} জন ইতিমধ্যে দুয়োফালৰ মুঠতে ধৰা পৰিছে, গতিকে কেৱল এই গোটটোত থকা সংখ্যা '
                f'হ\'ল মুঠৰ পৰা ওপৰত পৰা অংশ বাদ দিয়া: {a if first_side else b} − {both} = {want}। আনফালৰ মুঠ '
                f'{other} ৰ পৰা একো বাদ নাযায়।')
    return (f'The union of the two groups is {a} + {b} − {both} = {union}, because the {both} who are in both have been '
            f'counted once in each total. That is the number in at least one group.',
            f'দুয়োটা গোটৰ মিলন {a} + {b} − {both} = {union}, কাৰণ দুয়োটাত থকা {both} ক দুয়োটা মুঠতে এবাৰকৈ '
            f'ধৰা হৈছে।')


def main():
    d = json.load(open(P, encoding='utf8'))
    for i, q in enumerate(d):
        s = q['q']['en']
        m = re.search(r"between '([^']+)' and '([^']+)'", s)
        if m:
            first, second = m.group(1), m.group(2)
            rel = V.REL[f'{first}|{second}']
            want = V.TEXT[rel]
            order = [want] + [t for t in V.TEXT.values() if t != want]
            q['options'] = [{'en': t, 'as': AS_TEXT[t]} for t in order]
            q['correct'] = 0
            en, as_ = relation_note(first, second, rel)
            as_ += (' সেই কাৰণতে চাৰিখন ছবিৰ ভিতৰত এইখনেই শুদ্ধ, আৰু বাকী তিনিখন ছবিৰ লগত সম্পৰ্কটো মিলি নাযায়।')
            q['explanation'] = {'en': en, 'as': as_}
        else:
            ok, why = V.check(i, q)
            if ok is not True:
                raise SystemExit(f'row {i} still wrong: {why}')
            nums = [int(x) for x in re.findall(r'\b\d+\b', s)]
            keep = q['options'][q['correct']]['en']
            rest = [o['en'] for o in q['options'] if o['en'] != keep]
            opts = [keep] + [v for v in rest if v != keep][:3]
            q['options'] = [{'en': v, 'as': v} for v in opts]
            q['correct'] = 0
            en, as_ = count_note(q)
            as_ += (' ইয়াৰ পৰাই দেখা যায় যে ওপৰত পোৱা সংখ্যাটোৱেই প্ৰশ্নৰ উত্তৰ, আৰু আন বিকল্পৰ লগত এই গণনা '
                    'মিলি নাযায়।')
            q['explanation'] = {'en': en, 'as': as_}
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
