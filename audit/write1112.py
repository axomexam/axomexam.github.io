"""Batch 1112: write the 65 preposition explanations and glosses."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1112  # noqa: E402

F = verify1112.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1112/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

GLOSS = {
    'in': 'ভিতৰত / -ত', 'on': 'ওপৰত / -ত (দিন)', 'at': '-ত (সময় বা স্থান)', 'of': 'ৰ / -ৰ',
    'from': 'পৰা', 'with': 'লগত / দ্বাৰা', 'to': 'লৈ / -ৰ সৈতে', 'by': 'দ্বাৰা', 'than': 'তকৈ',
    'over': 'ওপৰেদি', 'under': 'তলত', 'into': 'ভিতৰলৈ', 'onto': 'ওপৰলৈ', 'above': 'ওপৰত',
    'below': 'তলত', 'across': 'ইপাৰে-সিপাৰে', 'along': 'দীঘে', 'through': 'মাজেদি',
    'since': 'পৰা (নিৰ্দিষ্ট সময়)', 'about': 'বিষয়ে', 'after': 'পিছত', 'for': 'বাবে',
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        f = FACTS[i]
        stem = q['q']['en'].split(':', 1)[1].strip() if ':' in q['q']['en'] else q['q']['en']
        key = q['options'][q['correct']]['en']
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        other = others[i % len(others)]
        filled = stem.replace('___', key)
        wrong = stem.replace('___', other)
        en = ('%s. Choosing %r would give %r, which the same rule rules out. Check: %r.'
              % (f['rule_en'].rstrip('.'), other, wrong, filled))
        as_ = ('%s। %r বাছনি কৰিলে %r হয়, যিটো একেই নিয়মে অগ্ৰাহ্য। পৰীক্ষা: %r।'
               % (f['rule_as'].rstrip('।'), other, wrong, filled))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], GLOSS.get(o['en'], 'ইংৰাজী শব্দ'))
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
