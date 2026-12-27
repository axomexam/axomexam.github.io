"""Batch 1061: rebuild the explanations of the seating-arrangement bank from the seated layout."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1061')
import render
from solve import layout, answer

F = 'data/exams/assam-police-combo/logical-reasoning/analytical-reasoning/seating-arrangement/question-001.json'
ORD = {0: 'first', 1: 'second', 2: 'third', 3: 'fourth', 4: 'fifth', 5: 'sixth'}
ORD_AS = {0: 'প্ৰথম', 1: 'দ্বিতীয়', 2: 'তৃতীয়', 3: 'চতুৰ্থ', 4: 'পঞ্চম', 5: 'ষষ্ঠ'}


def main():
    qs = json.load(open(F, encoding='utf8'))
    short = []
    for i, q in enumerate(qs):
        s = q['q']['en']
        lay = layout(s)
        kind, seq = lay
        got = answer(s, lay)
        key = q['options'][q['correct']]['en']
        assert str(got[1]) == key, (i, key, got)
        n = len(seq)
        ring = kind == 'ring'
        tail = s.split('. ')[-1]
        # keep single-letter names capitalised when the tail is folded into the middle of a sentence
        tail = re.sub(r'\b([A-F])\b', lambda m: m.group(1).upper(), tail[0].lower() + tail[1:])
        tail = re.sub(r'\b([a-f])\b', lambda m: m.group(1).upper(), tail)
        chain = (' → '.join(seq) + ' → ' + seq[0]) if ring else (' → '.join(seq))
        if got[0] == 'gap':
            a, b = got[2]
            spec = ('"%s" and "%s" stand %d places apart, so exactly %s person/people sit between them'
                    % (a, b, abs(seq.index(a) - seq.index(b)), key))
            spec_as = ('"%s" আৰু "%s" ৰ মাজত %d খাপ পাৰ্থক্য, সেয়ে তেওঁলোকৰ মাজত ঠিক %s জন'
                       % (a, b, abs(seq.index(a) - seq.index(b)), key))
            rivals = ('A count of %s would mean the two are %s places apart, which the chain does not allow.'
                      % (' or '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct']), key))
            rivals_as = ('%s হ’লে দুয়োৰে মাজত সিমান খাপ পাৰ্থক্য লাগিলহেঁতেন, যি শৃংখলাই নিদিয়ে।'
                         % (' বা '.join(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])))
        else:
            ref = got[2]
            place = seq.index(key)
            if isinstance(ref, tuple):
                if ref[1] == 'left end' or ref[1] == 'right end':
                    spec = ('the question asks %s, and in this arrangement the %s is held by "%s"'
                            % (tail[:-1], ref[1], key))
                    spec_as = 'প্ৰশ্নত %s সোধা হৈছে, আৰু এই বিন্যাসত %s ৰ স্থানত "%s" আছে' % (tail[:-1], ref[1], key)
                else:
                    if ref[0] in ('second', 'third'):
                        spec = ('the question asks %s, so counting in from the %s end as the stem says gives "%s", the '
                                '%s place' % (tail[:-1], ref[1], key, ORD[place]))
                    else:
                        spec = ('the question asks %s, and walking that many seats from "%s" lands on "%s", the %s place'
                                % (tail[:-1], ref[0], key, ORD[place]))
                    if ref[0] in ('second', 'third'):
                        spec_as = ('প্ৰশ্নত %s সোধা হৈছে, সেয়ে %s মূৰৰ পৰা গণনা কৰিলে "%s" পোৱা যায়, যি %s স্থান'
                                   % (tail[:-1], ref[1], key, ORD_AS[place]))
                    else:
                        spec_as = ('প্ৰশ্নত %s সোধা হৈছে, আৰু "%s" ৰ পৰা সিমান আসন গতি কৰিলে "%s" পোৱা যায়, যি %s স্থান'
                                   % (tail[:-1], ref[0], key, ORD_AS[place]))
            elif isinstance(ref, str) and ref in seq:
                spec = ('the question asks %s, and "%s" is the seat %d away from "%s" round the table'
                        % (tail[:-1], key, n // 2, ref))
                spec_as = ('প্ৰশ্নত %s সোধা হৈছে, আৰু "%s" ৰ পৰা ঘূৰণীয়া মেজত %d আসন আঁতৰত "%s" বহে'
                           % (tail[:-1], ref, n // 2, key))
            else:
                spec = 'the question asks %s, which the arrangement puts at the %s place of %d' % (
                    tail[:-1], ORD[place], n)
                spec_as = 'প্ৰশ্নত %s সোধা হৈছে, যি এই বিন্যাসত %d জনৰ %s স্থানত পৰে' % (tail[:-1], n, ORD_AS[place])
            spots = ', '.join('"%s" sits at place %d' % (w, seq.index(w) + 1)
                              for w in [o['en'] for j, o in enumerate(q['options']) if j != q['correct']] if w in seq)
            rivals = ('The rivals are seated too — %s — so each of them answers a different seat, not the one asked for.'
                      % spots if spots else 'The rivals are names the chain places elsewhere in the same arrangement.')
            rivals_as = ('বাকী নামবোৰো তালিকাতে আছে — %s — সেয়ে সেইবোৰে আন আসনৰহে উত্তৰ দিয়ে, সোধা আসনৰ নহয়।'
                         % spots if spots else 'বাকী নামবোৰ শৃংখলাই একেই বিন্যাসৰ আন ঠাইত ৰাখে।')
        if ring:
            lead = ('Six people round a table give six "immediately to the left of" links, and together they close one '
                    'circle instead of leaving any seat open: %s.' % chain)
            lead_as = ('ঘূৰণীয়া মেজত ছয়জন মানুহৰ ছয়টা "immediately to the left of" তথ্যয়ে এটাই বৃত্ত বন্ধ কৰে, '
                       'কোনো আসন খালী নাথাকে: %s।' % chain)
        else:
            lead = ('Each statement is one link of a chain, so the row is forced from one end to the other with no '
                    'freedom left: %s (left to right).' % chain)
            lead_as = ('প্ৰতিটো তথ্য শৃংখলাৰ এটা খাপ, সেয়ে শাৰীখন এক মূৰৰ পৰা আন মূৰলৈকে কোনো স্বাধীনতা নোহোৱাকৈ '
                       'নিৰ্ণয় হয়: %s (বাওঁৰ পৰা সোঁলৈ)।' % chain)
        en = '%s %s. %s Check: "%s".' % (lead, spec[0].upper() + spec[1:], rivals, key)
        as_ = '%s %s। %s পৰীক্ষা: "%s"।' % (lead_as, spec_as, rivals_as, key)
        q['explanation'] = {'en': en, 'as': as_}
        if len(en.split()) < 45:
            short.append(i)
    render.save(F, qs)
    print('rows', len(qs), 'short', short)
    print(qs[0]['explanation']['en'])
    print(len(qs[0]['explanation']['as'].split()))
    print(qs[72]['explanation']['en'])


if __name__ == '__main__':
    main()
