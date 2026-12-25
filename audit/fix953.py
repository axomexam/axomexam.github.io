#!/usr/bin/env python3
"""Batch 953: replace the two filler distractors of every row with real exam
words that carry a stated sense, and write the explanation from the same three
parts (what the target means, what the counterpart says, what the two wrong
words mean)."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/vocabulary/synonyms-antonyms/'
     'question-001.json')

EN_SIM = ("{t} means {sense}. {key} is the word that carries that same sense, while "
          "{cp}{gcp} is its opposite, and {w1} and {w2} mean {g1} and {g2}, so none of those "
          "three carries the sense of {t}. Check: '{t} = {key}'.")
EN_ANT = ("{t} means {sense}. The word of the opposite sense is {key}, while {cp} says the "
          "same thing as {t}{gcp}, and {w1} and {w2} mean {g1} and {g2}, so neither of those "
          "two is the opposite of {t}. Check: '{t} = {key}'.")
AS_SIM = ("{t} ৰ অৰ্থ {sense}। {key} য়ে সেই একেই অৰ্থ দিয়ে, আনহাতে {cp} তাৰ বিপৰীত, "
          "আৰু {w1} — {g1}, {w2} — {g2}, গতিকে এই তিনিওটাৰ এটাও {t} ৰ অৰ্থ নিদিয়ে। "
          "অৰ্থাৎ সিহঁতৰ প্ৰতিটোৱে {t} ৰ পৰা বেলেগ ধাৰণা কঢ়িয়ায়। পৰীক্ষা: '{t} = {key}'।")
AS_ANT = ("{t} ৰ অৰ্থ {sense}। ইয়াৰ বিপৰীত অৰ্থৰ শব্দ {key}, আনহাতে {cp} য়ে {t} ৰ দৰেই "
          "অৰ্থ দিয়ে{gcp}, আৰু {w1} — {g1}, {w2} — {g2}, গতিকে এই দুয়োটাৰ এটাও {t} ৰ বিপৰীত "
          "নহয়। অৰ্থাৎ সিহঁতৰ প্ৰতিটোৱে {t} ৰ পৰা বেলেগ ধাৰণা কঢ়িয়ায়। পৰীক্ষা: '{t} = {key}'।")


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def parse(q):
    m = re.search(r"most (similar|opposite) in meaning to '([^']+)'", q['q']['en'])
    return ('similar' if m.group(1) == 'similar' else 'opposite'), m.group(2)


def main():
    dry = '--dry' in sys.argv
    facts = load('audit/facts953.py', 'facts953')
    qs = json.load(open(P, encoding='utf8'))

    # the counterpart of every target: synonym row knows the antonym and back
    pairs = {}
    for q in qs:
        kind, t = parse(q)
        pairs.setdefault(t, {})[kind] = q['options'][q['correct']]['en']

    for i, q in enumerate(qs):
        kind, t = parse(q)
        pos, sense_en, sense_as, s1, s2, a1, a2 = facts.T[t]
        key = q['options'][q['correct']]['en']
        cp = pairs[t]['opposite' if kind == 'similar' else 'similar']
        picks = (s1, s2) if kind == 'similar' else (a1, a2)

        slots = [j for j, o in enumerate(q['options']) if o['en'] not in (key, cp)]
        assert len(slots) == 2, (i, t, len(slots))
        for j, w in zip(slots, picks):
            q['options'][j]['en'] = w
            q['options'][j]['as'] = facts.POOL[w][2]

        gcp_en = (' , which means ' + facts.POOL[cp][1]) if cp in facts.POOL else ''
        gcp_as = (' (' + facts.POOL[cp][2] + ')') if cp in facts.POOL else ''
        gcp_en = (', which means ' + facts.POOL[cp][1]) if cp in facts.POOL else ''
        gcp_as = (' (' + facts.POOL[cp][2] + ')') if cp in facts.POOL else ''
        g1, g2 = facts.POOL[picks[0]][1], facts.POOL[picks[1]][1]
        g1a, g2a = facts.POOL[picks[0]][2], facts.POOL[picks[1]][2]
        tpl_en = EN_SIM if kind == 'similar' else EN_ANT
        tpl_as = AS_SIM if kind == 'similar' else AS_ANT
        q['explanation']['en'] = tpl_en.format(t=t, sense=sense_en, key=key, cp=cp,
                                               w1=picks[0], w2=picks[1], g1=g1, g2=g2, gcp=gcp_en)
        q['explanation']['as'] = tpl_as.format(t=t, sense=sense_as, key=q['options'][q['correct']]['as'],
                                               cp=cp, w1=picks[0], w2=picks[1], g1=g1a, g2=g2a, gcp=gcp_as)

    print('rows written:', len(qs))
    if dry:
        for i in (0, 1, 200):
            k, t = parse(qs[i])
            print('\n[%d] %s %s -> %s' % (i, k, t, qs[i]['options'][qs[i]['correct']]['en']))
            print('OPTS:', ' | '.join(o['en'] for o in qs[i]['options']))
            print('EN:', qs[i]['explanation']['en'])
            print('AS:', qs[i]['explanation']['as'])
    else:
        render.save(P, qs)
        print('written to', P)


if __name__ == '__main__':
    main()
