#!/usr/bin/env python3
"""Batch 896: the adre-grade-3 analogy bank (55 q).

Every key was right, but six rows had a second true answer beside it — an axe chops and also cuts, a carpenter makes
furniture and also doors, a coach trains a trainee and also players — and three pairs of rows carried the same analogy
(cow-calf twice in opposite directions, crowd-people twice, silk-silkworm twice). The row skin-touch was joined to
hand-hold although the first pair is a sense and the second an action. All 55 sentences were ten to fifteen words.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import analogy as AN  # noqa: E402

P = 'data/exams/adre-grade-3/logical-reasoning/verbal-reasoning/analogy/question-001.json'
LETTERS = 'ABCD'

# option text that created a second true answer -> the replacement, with its Assamese gloss
SWAP = {
    7: ('Train', ('Cart', 'গৰুৰ গাড়ী')),
    9: ('Cut', ('Saw', 'কৰত')),
    31: ('Room', ('Gate', 'মুখ্য দুৱাৰ')),
    42: ('Player', ('Referee', 'ৰেফাৰী')),
    51: ('Door', ('Brick', 'ইটা')),
    52: ('Song', ('Story', 'কাহিনী')),
}

# rows whose stem repeated another row's analogy, or joined two different relations
NEW = {
    24: ('Foot : Walk :: Hand : ?', 'ভৰি : খোজ কঢ়া :: হাত : ?',
         [('Hold', 'ধৰি ৰখা'), ('See', 'দেখা'), ('Smell', 'গন্ধ লোৱা'), ('Hear', 'শুনা')]),
    33: ('Class : Student :: Orchestra : ?', 'শ্ৰেণী : ছাত্ৰ :: বাদকদল : ?',
         [('Musician', 'সংগীতজ্ঞ'), ('Instrument', 'বাদ্য'), ('Stage', 'মঞ্চ'), ('Ticket', 'টিকট')]),
    35: ('Flock : Sheep :: Herd : ?', 'জাক : ভেড়া :: গৰুপাল : ?',
         [('Cattle', 'গৰু-মহ'), ('Flock', 'জাক'), ('Nest', 'বাহ'), ('Grass', 'ঘাঁহ')]),
    50: ('Camel : Desert :: Polar bear : ?', 'উট : মৰুভূমি :: মেৰু ভালুক : ?',
         [('Ice', 'বৰফ'), ('Forest', 'অৰণ্য'), ('River', 'নদী'), ('Mountain', 'পৰ্বত')]),
    36: ('Clock : Time :: Calendar : ?', 'ঘড়ী : সময় :: পঞ্জিকা : ?',
         [('Date', 'তাৰিখ'), ('Month', 'মাহ'), ('Week', 'সপ্তাহ'), ('Year', 'বছৰ')]),
    37: ('Barometer : Pressure :: Thermometer : ?', 'বাৰমিটাৰ : চাপ :: থাৰ্মমিটাৰ : ?',
         [('Temperature', 'উষ্ণতা'), ('Rain', 'বৰষুণ'), ('Humidity', 'আৰ্দ্ৰতা'), ('Wind', 'বতাহ')]),
    48: ('Chisel : Stone :: Saw : ?', 'টাঁকুৰি : শিল :: কৰত : ?',
         [('Wood', 'কাঠ'), ('Iron', 'লো'), ('Glass', 'কাচ'), ('Clay', 'মাটি')]),
}

CLAUSE_EN = {
    'young': '{a} : {b} — the {b} is the young one of the {a}',
    'female': '{a} : {b} — the {b} is the female counterpart of the {a}',
    'workplace': '{a} : {b} — the {b} is where the {a} works',
    'vehicle': '{a} : {b} — the {a} operates the {b}',
    'tool_action': '{a} : {b} — the {b} is the work done with the {a}',
    'tool_user': '{a} : {b} — the {b} is the person who uses the {a}',
    'habitat': '{a} : {b} — the {b} is where the {a} lives',
    'home': '{a} : {b} — the {b} is the home of the {a}',
    'shelter': '{a} : {b} — the {b} is the shelter where the {a} is kept',
    'opposite': '{a} : {b} — the {b} is the opposite of the {a}',
    'sense': '{a} : {b} — the {a} is used to {b}',
    'body_function': '{a} : {b} — the {a} is used to {b}',
    'time': '{a} : {b} — the {b} is the time ruled by the {a}',
    'source': '{a} : {b} — the {b} comes from the {a}',
    'part': '{a} : {b} — the {a} is made up of {b}s',
    'instrument': '{a} : {b} — the {a} measures the {b}',
    'lacks': '{a} : {b} — the {a} has no {b}',
    'professional_client': '{a} : {b} — the {a} serves the {b}',
    'movement': '{a} : {b} — the {a} moves by {b}',
    'worn': '{a} : {b} — the {a} is worn on the {b}',
    'maker': '{a} : {b} — the {a} makes the {b}',
    'gives': '{a} : {b} — the {a} gives {b}',
    'works_on': '{a} : {b} — the {a} works on the {b}',
}

CLAUSE_AS = {
    'young': '{a} : {b} — {b} হ\'ল {a} ৰ পোৱালি',
    'female': '{a} : {b} — {b} হ\'ল {a} ৰ স্ত্ৰী ৰূপ',
    'workplace': '{a} : {b} — {a} য়ে {b} ত কাম কৰে',
    'vehicle': '{a} : {b} — {a} য়ে {b} চলায়',
    'tool_action': '{a} : {b} — {a} ৰে {b} কৰা হয়',
    'tool_user': '{a} : {b} — {b} য়ে {a} ব্যৱহাৰ কৰে',
    'habitat': '{a} : {b} — {a} ৰ বাসস্থান {b}',
    'home': '{a} : {b} — {b} হ\'ল {a} ৰ ঘৰ',
    'shelter': '{a} : {b} — {a} ক {b} ত ৰখা হয়',
    'opposite': '{a} : {b} — {b} হ\'ল {a} ৰ বিপৰীত',
    'sense': '{a} : {b} — {a} ৰে {b} কৰা হয়',
    'body_function': '{a} : {b} — {a} ৰে {b} কৰা হয়',
    'time': '{a} : {b} — {b} হ\'ল {a} য়ে শাসন কৰা সময়',
    'source': '{a} : {b} — {b} {a} ৰ পৰা পোৱা যায়',
    'part': '{a} : {b} — {b} ৰে {a} গঠিত',
    'instrument': '{a} : {b} — {a} য়ে {b} জোখে',
    'lacks': '{a} : {b} — {a} ৰ {b} নাই',
    'professional_client': '{a} : {b} — {a} য়ে {b} ৰ সেৱা কৰে',
    'movement': '{a} : {b} — {a} ৰ গতি {b}',
    'worn': '{a} : {b} — {a} {b} ত পৰিধান কৰা হয়',
    'maker': '{a} : {b} — {a} য়ে {b} বনায়',
    'gives': '{a} : {b} — {a} য়ে {b} দিয়ে',
    'works_on': '{a} : {b} — {a} য়ে {b} ত কাম কৰে',
}


def resolve(q):
    """The family, the expected word and the distractors that belong to another owner."""
    a, b, c = AN.parse(q['q']['en'])
    said = q['options'][q['correct']]['en'].lower()
    for fam, pairs, flipped in AN.family_of(a, b):
        want = next((left for left, right in pairs.items() if right == c), None) if flipped else pairs.get(c)
        if want and want == said:
            others = [o['en'].lower() for j, o in enumerate(q['options']) if j != q['correct']]
            owned = [(d, AN.owner(fam, d)) for d in others]
            return a, b, c, fam, want, owned, flipped
    return None


def main():
    d = json.load(open(P, encoding='utf8'))

    for i, (en, as_, opts) in NEW.items():
        q = d[i]
        q['q'] = {'en': en, 'as': as_}
        q['options'] = [{'en': w, 'as': wа} for w, wа in opts]
        q['correct'] = 0

    for o in d[17]['options']:
        if o['en'] == 'Deep':
            o['as'] = 'গভীৰ'

    for i, (old, (new, gloss)) in SWAP.items():
        for o in d[i]['options']:
            if o['en'] == old:
                o['en'], o['as'] = new, gloss

    for i, q in enumerate(d):
        a, b, c, fam, want, owned, flipped = resolve(q)
        clause = CLAUSE_EN[fam].format(a=a, b=b) if not flipped else CLAUSE_EN['source'].format(a=a, b=b)
        if flipped:
            clause = f'{a} : {b} — the {a} comes from the {b}'
        en = (f'{clause}. Applying the same relation to {c}, the word needed is {want}, so {want} completes the pair '
              f'and the other options do not.')
        good = [(w, o) for w, o in owned if o]
        bad = [w for w, o in owned if not o]
        if good:
            en += ' ' + ', '.join(f'{w.capitalize()} belongs with the {o}' for w, o in good) + \
                  f', so none of them can stand in the blank for {c}.'
        if bad:
            verb = 'have' if len(bad) > 1 else 'has'
            en += ' ' + ', '.join(w.capitalize() for w in bad) + f' {verb} no such relation to {c} at all.'
        en += f' The relation in the first pair decides the row, and only {want} carries it.'

        aclause = CLAUSE_AS[fam].format(a=a, b=b) if not flipped else f'{a} : {b} — {a} {b} ৰ পৰা পোৱা যায়'
        as_ = (f'{aclause}। একেই সম্পৰ্ক {c} ৰ লগত প্ৰয়োগ কৰিলে {want} পোৱা যায়, গতিকে {want} য়ে যোৰটো সম্পূৰ্ণ '
               f'কৰে।')
        if good:
            as_ += ' ' + ', '.join(f'{w.capitalize()} {o} ৰ লগত খাপ খায়' for w, o in good) + \
                   f', গতিকে সিহঁতে {c} ৰ ঠাই পূৰণ নকৰে।'
        if bad:
            as_ += ' ' + ', '.join(w.capitalize() for w in bad) + f' ৰ {c} ৰ লগত এনে সম্পৰ্কই নাই।'
        as_ += f' প্ৰথম যোৰৰ সম্পৰ্কেই ইয়াত নিৰ্ণায়ক, আৰু কেৱল {want} য়ে সেই সম্পৰ্ক বহন কৰে।'
        q['explanation'] = {'en': en, 'as': as_}

    json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
    short = [(i, len(q['explanation']['en'].split()), len(q['explanation']['as'].split()))
             for i, q in enumerate(d)
             if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
    print(f'{len(d)} rows rewritten; under 35 words {short}; distinct EN {len({q["explanation"]["en"] for q in d})}, '
          f'AS {len({q["explanation"]["as"] for q in d})}')


if __name__ == '__main__':
    main()
