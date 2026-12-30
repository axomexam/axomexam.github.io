#!/usr/bin/env python3
"""Build explanations for the logical-sequence-words bank from each row's own series."""
import json
import re

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/logical-sequence-words/question-001.json'
import sys
qs = json.load(open(sys.argv[1] if len(sys.argv) > 1 else '/tmp/b1351w.json', encoding='utf8'))
CANON = {
    'growth of a plant': ['Seed', 'Sprout', 'Plant', 'Tree', 'Fruit'],
    'stages of human life': ['Baby', 'Child', 'Boy', 'Man', 'Old man'],
    'building blocks of writing': ['Letter', 'Word', 'Sentence', 'Paragraph', 'Chapter'],
    'units of time': ['Second', 'Minute', 'Hour', 'Day', 'Week'],
    'units of length': ['Millimetre', 'Centimetre', 'Metre', 'Kilometre'],
    'making a shirt': ['Cotton', 'Thread', 'Cloth', 'Shirt'],
    'life cycle of a butterfly': ['Egg', 'Larva', 'Pupa', 'Butterfly'],
    'building a house': ['Foundation', 'Walls', 'Roof', 'House'],
    'increasing size of settlements': ['Village', 'Town', 'City', 'Metropolis'],
    'stages of a career': ['Birth', 'Education', 'Job', 'Marriage', 'Retirement'],
    'increasing size': ['Sand', 'Pebble', 'Rock', 'Boulder'],
    'parts of a sentence': ['Word', 'Phrase', 'Clause', 'Sentence'],
}
L = lambda c: ord(c) - 64


def terms(en):
    return [t.strip() for t in en.split(':', 1)[1].rstrip('. ').split(',') if t.strip() and t.strip() != '?']


def order_of(text):
    return [int(x) for x in re.findall(r'\d', text)]


out = {}
for i, q in enumerate(qs):
    en = q['q']['en']
    key = q['options'][q['correct']]['en']
    wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    if i < 36:
        cat = re.search(r'\((.+?)\)', en).group(1)
        canon = CANON[cat]
        words = {int(n): w.strip() for n, w in re.findall(r'(\d)\.\s*([^,\.]+)', en.split(': ', 1)[1])}
        kord = order_of(key)
        rank = {w: r for r, w in enumerate([words[n] for n in kord])}
        fact = ('The natural order is ' + ' → '.join(words[n] for n in kord) + f', so the answer is {key}.')
        as_words = {int(n): w.strip() for n, w in re.findall(r'(\d)\.\s*([^,\.।]+)', q['q']['as'].split(':', 1)[1])}
        fact_as = ('স্বাভাৱিক ক্ৰমটো হৈছে ' + ' → '.join(as_words.get(n, words[n]) for n in kord) + f', গতিকে উত্তৰ {key}।')
        as_by_en = {words[n]: as_words.get(n, words[n]) for n in words}
        why, why_as = [], []
        for w in wrongs:
            o = order_of(w)
            bad = None
            for a in range(len(o) - 1):
                if rank[words[o[a]]] > rank[words[o[a + 1]]]:
                    bad = (words[o[a]], words[o[a + 1]])
                    break
            why.append(f'{w} puts {bad[0]} before {bad[1]}, but {bad[1]} comes first')
            why_as.append(f'{w} এ {as_by_en[bad[0]]} ক {as_by_en[bad[1]]} ৰ আগত ৰাখে, '
                          f'কিন্তু {as_by_en[bad[1]]} আগত পৰে')
        out[str(i)] = (fact, '; '.join(why) + '.', fact_as, ', '.join(why_as) + '।')
        continue

    t = terms(en)
    last = t[-1]
    if i <= 47:
        n = [L(x) for x in t]
        gaps = [n[k + 1] - n[k] for k in range(len(n) - 1)]
        step = gaps[-1] + (1 if gaps[-1] > 0 else -1)
        up = step > 0
        fact = (f'The gaps between the letters grow by one, {gaps[0]:+d}, {gaps[1]:+d} and {gaps[2]:+d}, so the next step is '
                f'{step:+d} from {last}, which gives {key}.')
        fact_as = (f'আখৰবোৰৰ ব্যৱধান এটাকৈ বাঢ়ে, {gaps[0]:+d}, {gaps[1]:+d} আৰু {gaps[2]:+d}, গতিকে {last} ৰ পৰা পৰৱৰ্তী জাঁপ '
                   f'{step:+d}, অৰ্থাৎ {key}।')
        why = [f'{w} would be a step of {L(w) - L(last)} from {last}, not {step}' for w in wrongs]
        why_as = [f'{w} ৰ বাবে {last} ৰ পৰা জাঁপ {L(w) - L(last)} হব লাগে, {step} নহয়' for w in wrongs]
    elif i <= 55:
        fact = (f'Each pair starts four letters after the previous one, so after {last} the next pair is {key}.')
        fact_as = f'প্ৰতিটো যোৰ আগৰটোৰ পৰা চাৰি আখৰ পিছত আৰম্ভ হয়, গতিকে {last} ৰ পিছত {key}।'
        why, why_as = [], []
        for w in wrongs:
            d = L(w[0]) - L(last[0])
            if d != 4:
                why.append(f'{w} starts {d} letters after {last[0]}, not 4')
                why_as.append(f'{w} আৰম্ভ হয় {last[0]} ৰ পৰা {d} আখৰ পিছত, 4 নহয়')
            else:
                why.append(f'{w} starts in the right place but carries {w[1]} where {key[1]} belongs')
                why_as.append(f'{w} ঠাইত আৰম্ভ হয়, কিন্তু {key[1]} ৰ ঠাইত {w[1]} লয়')
    elif 56 <= i <= 63 or 77 <= i <= 79:
        fact = (f'The first letter moves one forward and the second one back at every step, so after {last} comes {key}.')
        fact_as = f'প্ৰতিটো ধাপত প্ৰথম আখৰ এঘৰ আগবাঢ়ে আৰু দ্বিতীয়টো এঘৰ পিছলায়, গতিকে {last} ৰ পিছত {key}।'
        why = [f'{w} would need the first letter to move {L(w[0]) - L(last[0])} and the second to move '
               f'{L(w[1]) - L(last[1])}' for w in wrongs]
        why_as = [f'{w} ৰ বাবে প্ৰথম আখৰ {L(w[0]) - L(last[0])} আৰু দ্বিতীয় আখৰ {L(w[1]) - L(last[1])} ঘৰ যাব লাগে'
                  for w in wrongs]
    elif 69 <= i <= 76:
        n = [L(x) for x in t]
        fact = (f'Each letter moves two places forward, so after {last} comes {key}.')
        fact_as = f'প্ৰতিটো আখৰ দুঘৰ আগবাঢ়ে, গতিকে {last} ৰ পিছত {key}।'
        why = [f'{w} would be a step of {L(w) - L(last)} from {last}, not 2' for w in wrongs]
        why_as = [f'{w} ৰ বাবে {last} ৰ পৰা জাঁপ {L(w) - L(last)} হব লাগে, 2 নহয়' for w in wrongs]
    else:
        m = re.match(r'(\d+)([A-Z])', last)
        num, ch = int(m.group(1)), m.group(2)
        fact = f'The number rises by two and the letter moves two places forward, so after {last} comes {key}.'
        fact_as = f'সংখ্যাটো দুটা বাঢ়ে আৰু আখৰটো দুঘৰ আগবাঢ়ে, গতিকে {last} ৰ পিছত {key}।'
        why, why_as = [], []
        for w in wrongs:
            mw = re.match(r'(\d+)([A-Z])', w)
            dn, dc = int(mw.group(1)) - num, L(mw.group(2)) - L(ch)
            why.append(f'{w} would make the number step {dn} and the letter step {dc}, not 2 and 2')
            why_as.append(f'{w} ৰ বাবে সংখ্যাৰ জাঁপ {dn} আৰু আখৰৰ জাঁপ {dc} হব লাগে, 2 আৰু 2 নহয়')
    out[str(i)] = (fact, '; '.join(why) + '.', fact_as, ', '.join(why_as) + '।')

json.dump(out, open('audit/expl-seq-1351.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
print('rows', len(out), 'distinct facts', len(set(v[0] for v in out.values())))
for i in ('0', '30', '36', '42', '48', '56', '64', '69', '77', '80'):
    print(i, '|', out[i][0])
    print('   ', out[i][1])
