"""Batch 1082: word formation and dictionary order — sorted order, letter bags and anagram counts explained."""
import collections
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1082')
import render
import wf

F = wf.F


def decide(a, b):
    """The first place where two words differ, and which letter wins there."""
    a, b = a.lower(), b.lower()
    for i in range(min(len(a), len(b))):
        if a[i] != b[i]:
            return i, a[i], b[i]
    return None, None, None


def pair_note(a, b):
    i, x, y = decide(a, b)
    if i is None:
        return f'{a} comes before {b} because it is the shorter word'
    if i == 0:
        return f'{a} comes before {b} because {x} comes before {y}'
    return f'{a} comes before {b} because both start {a[:i]} and then {x} comes before {y}'


def pair_note_as(a, b):
    i, x, y = decide(a, b)
    if i is None:
        return f'{a} আগত, কাৰণ ই চুটি শব্দ'
    if i == 0:
        return f'{a} আগত, কাৰণ {x} {y} ৰ আগত আহে'
    return f'{a} আগত, কাৰণ দুয়ো {a[:i]} ৰে আৰম্ভ হয় আৰু তাৰ পিছত {x} {y} ৰ আগত আহে'


def en(q, fam, x):
    key = q['options'][q['correct']]['en']
    if fam == 'order4':
        ws = [w for n, w in sorted(x['pairs'], key=lambda p: p[1].lower())]
        notes = '; '.join(pair_note(a, b) for a, b in zip(ws, ws[1:]))
        return (f'Take the four words one pair at a time: {notes}. So the dictionary order is '
                f'{", ".join(ws)}, that is {key}. Check: "the order is {key}".')
    if fam == 'first_last':
        order = x['order']
        first = 'first' if 'first' in q['q']['en'] else 'last'
        return (f'Put the four options in alphabetical order: {", ".join(order)}. The {first} of them is {key}, so that '
                f'is the answer. {pair_note(order[0], order[1])} is the comparison that starts the list. Check: "{key} '
                f'comes {first}".')
    if fam == 'anagram':
        found = x['found']
        return (f'The letters of {x["src"].upper()} can be rearranged into exactly {len(found)} ordinary English words: '
                f'{", ".join(found)}. Each of them uses every letter once and no other letter, and the word list holds '
                f'no further arrangement of these letters, so the count is {key}. Check: "{x["src"].upper()} gives {key} '
                f'words".')
    if fam == 'form':
        base = x['base']
        fits = x['fits']
        bad = []
        for j, o in enumerate(q['options']):
            if j == fits[0]:
                continue
            missing = collections.Counter(wf.bag(o['en'])) - collections.Counter(wf.bag(base))
            need = ', '.join(f'{c.upper()}' + (' twice' if n > 1 else '') for c, n in missing.items())
            bad.append(f'{o["en"]} needs {need}')
        return (f'{base} holds the letters {", ".join(sorted(wf.bag(base)))}. Only {key} can be spelled from that bag; '
                f'the other choices fail: {"; ".join(bad)}. A letter may be used only as often as it appears in '
                f'{base}. Check: "{key} is built from the letters of {base}".')
    if fam == 'first_among':
        ws = x['ws']
        order = sorted(ws, key=lambda w: w.lower())
        notes = '; '.join(pair_note(a, b) for a, b in zip(order, order[1:]))
        return (f'Sort the four words: {", ".join(order)}. The first is {key}. Within the group only the opening letters '
                f'decide it: {notes}. Check: "{key} comes first".')
    if fam == 'second':
        order = x['order']
        notes = '; '.join(pair_note(a, b) for a, b in zip(order, order[1:]))
        return (f'Sorted alphabetically the words are {", ".join(order)}, so the second place goes to {key}. The order '
                f'is settled like this: {notes}. Check: "{key} is second".')
    if fam == 'dict_order':
        order = x['order']
        notes = '; '.join(pair_note(a, b) for a, b in zip(order, order[1:]))
        return (f'Compare the words letter by letter: {notes}. Put in that order they read {key}, which is the answer. '
                f'Check: "the dictionary order is {key}".')
    return None


def as_(q, fam, x):
    key = q['options'][q['correct']]['as']
    if fam == 'order4':
        ws = [w for n, w in sorted(x['pairs'], key=lambda p: p[1].lower())]
        notes = '; '.join(pair_note_as(a, b) for a, b in zip(ws, ws[1:]))
        return (f'চাৰিটা শব্দক যোৰে যোৰে মিলাই চাওক: {notes}। সেয়ে অভিধানৰ ক্ৰম {", ".join(ws)}, অৰ্থাৎ {key}। '
                f'পৰীক্ষা: "ক্ৰমটো {key}"।')
    if fam == 'first_last':
        order = x['order']
        first = 'প্ৰথম' if 'first' in q['q']['en'] else 'শেষ'
        return (f'চাৰিটা বিকল্প বৰ্ণানুক্ৰমে সজালে: {", ".join(order)}। সিহঁতৰ ভিতৰত {first} টো {key}, সেয়ােই উত্তৰ। '
                f'{pair_note_as(order[0], order[1])} — এই তুলনাই তালিকাখন আৰম্ভ কৰে। পৰীক্ষা: "{key} {first} আহে"।')
    if fam == 'anagram':
        found = x['found']
        return (f'{x["src"].upper()} ৰ আখৰবোৰ সলনি কৰি ঠিক {len(found)} টা সাধাৰণ ইংৰাজী শব্দ পোৱা যায়: '
                f'{", ".join(found)}। প্ৰতিটোৱে আখৰবোৰ এবাৰকৈ ব্যৱহাৰ কৰে, বেলেগ আখৰ নালাগে, আৰু শব্দতালিকাত ইমানৰ বেছি '
                f'কোনো সজ্জা নাই, সেয়ে সংখ্যা {key}। পৰীক্ষা: "{x["src"].upper()} ৰ পৰা {key} টা শব্দ"।')
    if fam == 'form':
        base = x['base']
        bad = []
        for j, o in enumerate(q['options']):
            if j == x['fits'][0]:
                continue
            missing = collections.Counter(wf.bag(o['en'])) - collections.Counter(wf.bag(base))
            need = ', '.join(f'{c.upper()}' for c in missing)
            bad.append(f'{o["en"]} লৈ {need} লাগে')
        return (f'{base} ত আছে {", ".join(sorted(wf.bag(base)))} আখৰ। এই আখৰৰ পৰা কেৱল {key} হে বনাব পাৰি; বাকীবোৰ '
                f'নহয়: {"; ".join(bad)}। {base} ত যিমানবাৰ আখৰ আছে, সিমানবাৰহে ব্যৱহাৰ কৰিব পাৰি। পৰীক্ষা: "{key} '
                f'{base} ৰ আখৰেৰে গঠিত"।')
    if fam == 'first_among':
        order = sorted(x['ws'], key=lambda w: w.lower())
        notes = '; '.join(pair_note_as(a, b) for a, b in zip(order, order[1:]))
        return (f'চাৰিটা শব্দ সজালে: {", ".join(order)}। প্ৰথমটো {key}। ইয়াত আৰম্ভণিৰ আখৰবোৰেই ক্ৰম নিৰ্ণয় কৰে: {notes}। '
                f'পৰীক্ষা: "{key} প্ৰথমে আহে"।')
    if fam == 'second':
        order = x['order']
        notes = '; '.join(pair_note_as(a, b) for a, b in zip(order, order[1:]))
        return (f'বৰ্ণানুক্ৰমে সজালে শব্দবোৰ {", ".join(order)}, সেয়ে দ্বিতীয় স্থান {key} ৰ। ক্ৰম এনেকৈ ঠিক হয়: '
                f'{notes}। পৰীক্ষা: "{key} দ্বিতীয়"।')
    if fam == 'dict_order':
        notes = '; '.join(pair_note_as(a, b) for a, b in zip(x['order'], x['order'][1:]))
        return (f'শব্দবোৰ আখৰে আখৰে মিলাই চাওক: {notes}। সেই ক্ৰমত লিখিলে {key} পোৱা যায়, সেয়ােই উত্তৰ। পৰীক্ষা: '
                f'"অভিধানৰ ক্ৰম {key}"।')
    return None


def shuffle_stem(qs):
    """Rows whose stem lists the words already in dictionary order hand over the answer."""
    moved = []
    for i, q in enumerate(qs):
        s = q['q']['en']
        m = re.search(r'dictionary order: (.+)$', s)
        if not m:
            continue
        ws = [x.strip() for x in m.group(1).split(',') if x.strip()]
        if ws != sorted(ws, key=lambda w: w.lower()):
            continue
        new = ws[1:] + ws[:1] if len(ws) == 4 else ws
        new = [ws[2], ws[0], ws[3], ws[1]]
        old_en = ', '.join(ws)
        new_en = ', '.join(new)
        q['q']['en'] = s.replace(old_en, new_en)
        q['q']['as'] = q['q']['as'].replace(old_en, new_en)
        moved.append(i)
    return moved


def main():
    qs = json.load(open(F, encoding='utf8'))
    moved = shuffle_stem(qs)
    for i, q in enumerate(qs):
        fam, want, hits, x = wf.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'])
        e, a = en(q, fam, x), as_(q, fam, x)
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if wf.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'stems reordered', moved, 'unconfirmed', bad)


if __name__ == '__main__':
    main()
