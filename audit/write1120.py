"""Batch 1120: write the 115 gender explanations and mark the option cells."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1120  # noqa: E402

F = verify1120.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1120/pairs.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
PAIRS = mod.PAIRS
PARTNER = verify1120.PARTNER
PAIR_OF = {}
for m, f in PAIRS:
    PAIR_OF.setdefault(m.lower(), (m.lower(), f.lower()))
    PAIR_OF.setdefault(f.lower(), (m.lower(), f.lower()))
MASC = {m.lower() for m, f in PAIRS}
FEM = {f.lower() for m, f in PAIRS}


def word_of(stem):
    return re.search(r"'([^']+)'", stem).group(1)


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = o['as'].replace(' — শুদ্ধ', '')
        word = word_of(q['q']['en'])
        low = word.lower()
        key = q['options'][q['correct']]['en']
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        m, f = PAIR_OF[low]
        side = 'masculine' if low == m else 'feminine'
        other_side = 'feminine' if side == 'masculine' else 'masculine'
        wl = wrong['en'].lower()
        w_pair = PAIR_OF.get(wl)
        if w_pair == (m, f):
            w_side = 'masculine' if wl == m else 'feminine'
            w_note = "'%s' is another word on the %s side of this same pair, not the %s" % (wrong['en'], w_side, other_side)
            w_note_as = "'%s' (%s) একেই যোৰৰ %s শব্দ, %s নহয়" % (
                wrong['en'], wrong['as'], 'পুংলিঙ্গ' if w_side == 'masculine' else 'স্ত্ৰীলিঙ্গ',
                'স্ত্ৰীলিঙ্গ' if side == 'masculine' else 'পুংলিঙ্গ')
        elif w_pair:
            w_side = 'masculine' if wl == w_pair[0] else 'feminine'
            w_note = "'%s' is the %s of the pair %s/%s, not the %s of '%s'" % (
                wrong['en'], w_side, w_pair[0], w_pair[1], other_side, word)
            w_note_as = "'%s' (%s) যোৰ %s/%s ৰ %s, '%s' ৰ %s নহয়" % (
                wrong['en'], wrong['as'], w_pair[0], w_pair[1],
                'পুংলিঙ্গ' if w_side == 'masculine' else 'স্ত্ৰীলিঙ্গ', word,
                'স্ত্ৰীলিঙ্গ' if side == 'masculine' else 'পুংলিঙ্গ')
        else:
            w_note = "'%s' forms no pair with '%s'" % (wrong['en'], word)
            w_note_as = "'%s' (%s) '%s' ৰ যোৰ নহয়" % (wrong['en'], wrong['as'], word)
        en = ("'%s' is the %s of the pair %s/%s, so the %s asked for is %r. %s. Check: '%s' gives '%s'."
              % (word, side, m, f, other_side, key.lower(), w_note, word, key.lower()))
        as_ = ("'%s' যোৰ %s/%s ৰ %s, সেয়ে %s ৰূপটো '%s' (%s)। %s। পৰীক্ষা: '%s' → '%s'।"
               % (word, m, f, 'পুংলিঙ্গ' if side == 'masculine' else 'স্ত্ৰীলিঙ্গ',
                  'স্ত্ৰীলিঙ্গ' if side == 'masculine' else 'পুংলিঙ্গ', key, key and q['options'][q['correct']]['as'],
                  w_note_as, word, key))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            if o['en'] == key:
                o['as'] = '%s — শুদ্ধ' % o['as']
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
