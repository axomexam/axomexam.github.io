"""Batch 1119: write the 122 collective noun explanations from the recorded terms."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-english/vocabulary/collective-nouns/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1119/terms.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
TERMS = mod.TERMS


def animal_of(stem):
    m = re.search(r'group of (\w+)', stem) or re.search(r'set of (\w+)', stem)
    return m.group(1).lower()


def main():
    qs = json.load(open(F, encoding='utf8'))
    home = {}
    for a, (terms, _) in TERMS.items():
        for t in terms:
            home.setdefault(t, a)
    for q in qs:
        home.setdefault(q['options'][q['correct']]['en'].lower(), animal_of(q['q']['en']))
    for i, q in enumerate(qs):
        animal = animal_of(q['q']['en'])
        animal_as = TERMS[animal][1]
        key = q['options'][q['correct']]['en']
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        w_home = home.get(wrong['en'].lower())
        w_as = TERMS[w_home][1] if w_home else 'আন প্ৰাণী'
        en = ("A group of %s is called a %s, which is the term recorded for %s. %s is the term for a group of %s, so it "
              "answers a question about %s and not about %s. Check: 'a group of %s' is 'a %s'."
              % (animal, key.lower(), animal, wrong['en'], w_home or 'another animal', w_home or 'another animal',
                 animal, animal, key.lower()))
        as_ = ("%sৰ এটা দলক '%s' বোলা হয়। '%s' %sৰ দলৰ শব্দ, সেয়ে সি %sৰ প্ৰশ্নৰ উত্তৰ, %sৰ নহয়। পৰীক্ষা: "
               "'%sৰ দল' = '%s'।"
               % (animal_as, key, wrong['en'], w_as, w_as, animal_as, animal_as, key))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
