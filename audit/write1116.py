"""Batch 1116: write the 173 idiom explanations from the picture and the meaning recorded for each idiom."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-english/idioms-phrases/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1116/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def idiom_of(stem):
    m = re.search(r"'([^']+)'", stem)
    return m.group(1) if m else stem


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        f = FACTS[i]
        idiom = idiom_of(q['q']['en'])
        key = q['options'][q['correct']]
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        en = ("The idiom '%s' draws a picture: %s. That picture fixes the sense '%s', which is what %r says. %r would "
              "claim a different sense, %r, and the picture does not support it. Check: '%s' means '%s'."
              % (idiom, f['image_en'], f['meaning_en'], key['en'], wrong['en'], wrong['en'], idiom, key['en']))
        as_ = ("'%s' ৰ চিত্ৰ হ'ল: %s। এই চিত্ৰই অৰ্থ নিৰ্ণয় কৰে '%s', অৰ্থাৎ %r। %r ল'লে আন অৰ্থ হয়, যিটো চিত্ৰৰ সৈতে "
               "নিমিলে। পৰীক্ষা: '%s' ৰ অৰ্থ '%s'।"
               % (idiom, f['image_as'], key['as'], key['en'], wrong['en'], idiom, key['as']))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
