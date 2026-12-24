#!/usr/bin/env python3
"""Batch 909: the adre-grade-3 word formation and dictionary bank (54 q).

The keys all hold — every letter row has exactly one option that can be built from the source word, and every dictionary
row names the right word — but the sentences do not: each one was a single line, "Using only the letters of
INTERNATIONAL, the word RATIONAL can be formed", which says nothing about why the other three cannot. This rewrites all
54 from the letter counts and the alphabet: each option is now accounted for, either by the letters it needs and the
source has, or by the letter it needs and the source does not have, and each dictionary row names the letter position
that decides the order. The twenty letter rows also shared one small pool of distractors, so three of them are replaced
per row with words that fail for different reasons.
"""
import json
import re
import sys
from collections import Counter

sys.path.insert(0, 'audit')
import wordform as WF  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/word-formation-dictionary/question-001.json'

POOL = ['NATION', 'RATIONAL', 'TRAIN', 'CAUTION', 'ACTION', 'COUNTRY', 'LETTER', 'PLANT', 'MOTION', 'SILVER',
        'GARDEN', 'POCKET', 'WINTER', 'SUMMER', 'BRIDGE', 'CANDLE', 'MARKET', 'FLOWER', 'PLANET', 'ROCKET',
        'BUTTER', 'CASTLE', 'DINNER', 'FOREST', 'GUITAR', 'HAMMER', 'ISLAND', 'JACKET', 'KETTLE', 'LANTERN',
        'MAGNET', 'NEEDLE', 'ORANGE', 'PENCIL', 'RIBBON', 'SADDLE', 'TUNNEL', 'VILLAGE', 'WINDOW', 'YELLOW']


def counts_text(word):
    c = WF.counts(word)
    return ', '.join(f'{ch}{n}' for ch, n in sorted(c.items()))


def why_not(word, source):
    """The letter that stops this word, in words."""
    have, need = WF.counts(source), WF.counts(word)
    absent = sorted(ch for ch in need if ch not in have)
    if absent:
        return (f'{word} needs {", ".join(absent)}, and {source} has no {", ".join(absent)}',
                f'{word} ৰ বাবে {", ".join(absent)} লাগে, কিন্তু {source} ত {", ".join(absent)} নাই')
    short = sorted(ch for ch in need if have[ch] < need[ch])
    parts = ', '.join(f'{ch} {need[ch]} times against {have[ch]}' for ch in short)
    return (f'{word} needs {parts}, so the letters run out',
            f'{word} ৰ বাবে {parts} লাগে, গতিকে আখৰ নাইকিয়া হয়')


def pick_distractors(source, key, avoid):
    """Three words that cannot be built from the source, failing on different letters where possible."""
    candidates = [w for w in POOL if w != key and not WF.formable(w, source)]
    fresh = [w for w in candidates if w not in avoid]
    chosen, used = [], set()
    for word in fresh + candidates:
        if len(chosen) == 3:
            break
        if word in chosen:
            continue
        missing = set(WF.missing_letters(word, source))
        if word in fresh and missing & used and len([w for w in fresh if w not in chosen]) > 3:
            continue
        chosen.append(word)
        used |= missing
    if len(chosen) < 3:
        raise SystemExit(f'only {len(chosen)} distractors for {source}')
    return chosen[:3]


def ordinal(n):
    if 10 <= n % 100 <= 20:
        return f'{n}th'
    return f'{n}{ {1: "st", 2: "nd", 3: "rd"}.get(n % 10, "th") }'


def diff_note(a, b):
    """Why a comes before b, letter by letter. a is the earlier word."""
    i = 0
    while i < len(a) and i < len(b) and a[i].lower() == b[i].lower():
        i += 1
    if i == len(b):
        return (f'{b} is only the beginning of {a}, and a shorter word is listed first',
                f'{b} হ\'ল {a} ৰ আৰম্ভণি মাত্ৰ, আৰু চুটি শব্দ আগত থাকে')
    return (f'at the {ordinal(i + 1)} letter {a} has {a[i].upper()} where {b} has {b[i].upper()}, and '
            f'{a[i].upper()} comes before {b[i].upper()} in the alphabet',
            f'{i + 1} নম্বৰ আখৰত {a} ত {a[i].upper()} আছে আৰু {b} ত {b[i].upper()}, আৰু বৰ্ণমালাত '
            f'{a[i].upper()} য়ে {b[i].upper()} তকৈ আগত স্থান পায়')


def main():
    d = json.load(open(P, encoding='utf8'))
    avoid = set()
    for i, q in enumerate(d):
        s = q['q']['en']
        said = q['options'][q['correct']]['en']
        m = re.search(r'From the word ([A-Z]+),', s)
        if m:
            source = m.group(1)
            others = pick_distractors(source, said, avoid)
            avoid |= set(others)
            q['options'] = [{'en': said, 'as': said}] + [{'en': w, 'as': w} for w in others]
            q['correct'] = 0
            have = WF.counts(source)
            bad = [why_not(w, source) for w in others]
            q['explanation'] = {
                'en': (f'{source} has the letters {counts_text(source)}, and a word can be built from it only when the '
                       f'source holds every letter it needs in the right number. {said} passes that test, so it can be '
                       f'formed. The other three cannot: {bad[0][0]}; {bad[1][0]}; and {bad[2][0]}. Only {said} '
                       f'survives, so it is the answer.'),
                'as': (f'{source} ত আখৰবোৰ {counts_text(source)}। উৎসত যি শব্দৰ প্ৰতিটো আখৰ প্ৰয়োজনীয় সংখ্যাত থাকিলে '
                       f'হে শব্দটো গঠন কৰিব পাৰি। {said} এই পৰীক্ষাত উত্তীৰ্ণ হয়, গতিকে ই গঠন হয়। বাকী তিনিটা '
                       f'নহয়: {bad[0][1]}; {bad[1][1]}; {bad[2][1]}। গতিকে উত্তৰ — {said}।'),
            }
            continue
        m = re.search(r'comes first in the dictionary: (.+?)\?', s)
        if m:
            words = [w.strip() for w in m.group(1).split(',')]
            order = sorted(words, key=str.lower)
            note = diff_note(order[0], order[1])
            q['explanation'] = {
                'en': (f'Dictionary order is letter by letter from the left. Set the four in order and they run '
                       f'{", ".join(order)}. {order[0]} takes first place, and the reason is visible against the one '
                       f'that comes next: {note[0]}. Nothing before that letter separates them, so the first is '
                       f'{order[0]}.'),
                'as': (f'অভিধানৰ ক্ৰম বাওঁফালৰ পৰা আখৰে আখৰে চোৱা হয়। চাৰিটা শব্দ সজালে ক্ৰম — {", ".join(order)}। '
                       f'প্ৰথম স্থান {order[0]} ৰ, কাৰণ পৰৱৰ্তী শব্দৰ লগত তুলনা কৰিলে দেখা যায় — {note[1]}। গতিকে '
                       f'প্ৰথম শব্দটো {order[0]}।'),
            }
            continue
        m = re.search(r'Arrange in alphabetical order: (.+?)\. Which word is second', s)
        if m:
            words = [w.strip() for w in m.group(1).split(',')]
            order = sorted(words, key=str.lower)
            note = diff_note(order[1], order[2])
            q['explanation'] = {
                'en': (f'Put the four in dictionary order and they run {", ".join(order)}. The second place belongs to '
                       f'{order[1]}, and the letters decide it: {note[0]}. It stands ahead of {order[2]} for that '
                       f'reason, and behind {order[0]}, which is earlier still, so second is its place and not first.'),
                'as': (f'চাৰিটা শব্দ অভিধানৰ ক্ৰমত সজালে ক্ৰম — {", ".join(order)}। দ্বিতীয় স্থান {order[1]} ৰ, আৰু '
                       f'আখৰে এইটো নিৰ্ণয় কৰে: {note[1]}। সেই কাৰণেই ই {order[2]} তকৈ আগত, আৰু {order[0]} তকৈ '
                       f'পাছত, গতিকে দ্বিতীয় স্থানত ইয়েই।'),
            }
            continue
        raise SystemExit(f'row {i} not recognised')
    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
