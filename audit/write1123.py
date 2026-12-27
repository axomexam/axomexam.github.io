"""Batch 1123: write the 180 synonym and antonym explanations and the Assamese gloss of all 720 options."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1123  # noqa: E402

F = verify1123.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1123/rel.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
REL = mod.REL
spec2 = importlib.util.spec_from_file_location('g', 'audit/pp1123/gloss.py')
gmod = importlib.util.module_from_spec(spec2)
spec2.loader.exec_module(gmod)
GLOSS = gmod.GLOSS


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        head, kind = verify1123.head_and_kind(q['q']['en'])
        want = verify1123.side(head, kind)
        other_kind = 'antonym' if kind == 'synonym' else 'synonym'
        other = verify1123.side(head, other_kind)
        key = q['options'][q['correct']]
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        wl = wrong['en'].lower()
        if wl in other:
            note = "'%s' is recorded as %s %s of '%s', so it belongs to the other side" % (
                wrong['en'], 'an' if other_kind == 'antonym' else 'a', other_kind, head)
            note_as = "'%s' (%s) '%s' ৰ %s, সেয়ে সি আন ফালৰ শব্দ" % (
                wrong['en'], GLOSS[wrong['en']], head, 'বিপৰীত শব্দ' if other_kind == 'antonym' else 'সমাৰ্থক')
        else:
            note = "'%s' is neither %s %s nor %s %s of '%s', so it does not answer the question" % (
                wrong['en'], 'an' if kind == 'antonym' else 'a', kind,
                'an' if other_kind == 'antonym' else 'a', other_kind, head)
            note_as = "'%s' (%s) '%s' ৰ %s নহয়, সেয়ে ই উত্তৰ নহয়" % (
                wrong['en'], GLOSS[wrong['en']], head, 'সমাৰ্থক' if kind == 'synonym' else 'বিপৰীত শব্দ')
        en = ("The %s of '%s' is %r. %s. Check: '%s' and '%s' stand on the %s side."
              % (kind, head.lower(), key['en'].lower(), note, head.lower(), key['en'].lower(), kind))
        en = en.replace('an synonym', 'a synonym').replace('an antonym of', 'an antonym of')
        sign = '=' if kind == 'synonym' else '≠'
        as_ = ("'%s' ৰ %s '%s' (%s)। %s। পৰীক্ষা: '%s' %s '%s'।"
               % (head, 'সমাৰ্থক' if kind == 'synonym' else 'বিপৰীত শব্দ', key['en'], GLOSS[key['en']], note_as,
                  head.lower(), sign, key['en'].lower()))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o['as'] = '%s (%s)' % (GLOSS[o['en']], o['en'])
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
