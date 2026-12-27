"""Batch 1121: write the 119 home explanations from the recorded places."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1121  # noqa: E402

F = verify1121.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1121/homes.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
HOMES = mod.HOMES

HOME_OF = {}
for animal, places in HOMES.items():
    for p in places:
        HOME_OF.setdefault(p, animal)
PRIORITY = {'den': 'lion', 'burrow': 'rabbit', 'nest': 'bird', 'hive': 'bee', 'web': 'spider', 'pond': 'duck',
            'cage': 'hamster', 'shed': 'cow', 'ocean': 'whale', 'forest': 'deer', 'tree': 'monkey',
            'savanna': 'zebra', 'river': 'crocodile', 'shell': 'snail', 'garden': 'butterfly', 'mound': 'termite',
            'coop': 'hen', 'stable': 'horse', 'kennel': 'dog', 'sty': 'pig', 'byre': 'cow', 'eyrie': 'eagle',
            'owlery': 'owl', 'sett': 'badger', 'holt': 'otter', 'lodge': 'beaver', 'drey': 'squirrel',
            'anthill': 'ant', 'pen': 'sheep', 'water': 'fish', 'soil': 'earthworm', 'hole': 'snake',
            'warren': 'rabbit', 'cave': 'bear', 'earth': 'fox', 'roost': 'bat', 'aquarium': 'goldfish'}


def main():
    qs = json.load(open(F, encoding='utf8'))
    animal_as = {}
    for q in qs:
        animal_as[verify1121.animal_of(q['q']['en'])] = q['q']['as'].replace(" ক'ত থাকে?", '').strip()
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = o['as'].replace(' — শুদ্ধ', '')
        animal = verify1121.animal_of(q['q']['en'])
        a_as = animal_as[animal]
        key = q['options'][q['correct']]
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        home = PRIORITY.get(wrong['en'].lower()) or HOME_OF.get(wrong['en'].lower())
        if home and home != animal:
            note = "'%s' is the home of the %s, so it answers a question about the %s" % (wrong['en'], home, home)
            note_as = "'%s' (%s) %sৰ ঘৰ, সেয়ে সি সেই প্ৰশ্নৰহে উত্তৰ" % (
                wrong['en'], wrong['as'], animal_as.get(home, home))
        else:
            note = "'%s' is no home of the %s" % (wrong['en'], animal)
            note_as = "'%s' (%s) %sৰ ঘৰ নহয়" % (wrong['en'], wrong['as'], a_as)
        en = ("The %s lives in %s %s. %s. Check: 'a %s' lives in '%s'."
              % (animal, 'an' if key['en'][0].lower() in 'aeiou' else 'a', key['en'].lower(), note, animal, key['en'].lower()))
        as_ = ("%sৰ ঘৰ '%s' (%s)। %s। পৰীক্ষা: %sৰ ঘৰ '%s'।"
               % (a_as, key['en'], key['as'], note_as, a_as, key['en']))
        q['explanation'] = {'en': en, 'as': as_}
        key['as'] = '%s — শুদ্ধ' % key['as']
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
