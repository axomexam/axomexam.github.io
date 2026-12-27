"""Batch 1124: write the 118 young-one explanations from the recorded names."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1124  # noqa: E402

F = verify1124.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1124/young.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
YOUNG = mod.YOUNG

OWNER = {}
for animal, names in YOUNG.items():
    for n in names:
        OWNER.setdefault(n, animal)
PRIORITY = {'calf': 'cow', 'cub': 'lion', 'pup': 'dog', 'kitten': 'cat', 'foal': 'horse', 'chick': 'hen',
            'lamb': 'sheep', 'joey': 'kangaroo', 'kid': 'goat', 'fawn': 'deer', 'fry': 'fish', 'nymph': 'cockroach',
            'larva': 'bee', 'maggot': 'fly', 'tadpole': 'frog', 'duckling': 'duck', 'gosling': 'goose',
            'cygnet': 'swan', 'eaglet': 'eagle', 'owlet': 'owl', 'squab': 'pigeon', 'poult': 'turkey',
            'eyas': 'hawk', 'kit': 'fox', 'puppy': 'dog', 'piglet': 'pig', 'cria': 'llama', 'puggle': 'platypus',
            'hoglet': 'hedgehog', 'spat': 'oyster', 'ephyra': 'jellyfish', 'zoea': 'crab', 'nauplius': 'shrimp',
            'hatchling': 'turtle', 'snakelet': 'snake', 'spiderling': 'spider', 'scorpling': 'scorpion',
            'peachick': 'peacock', 'bunny': 'rabbit', 'leveret': 'hare', 'infant': 'monkey', 'pinkie': 'mouse',
            'porcupette': 'porcupine', 'grub': 'ant'}


def main():
    qs = json.load(open(F, encoding='utf8'))
    animal_as = {}
    for q in qs:
        a = verify1124.animal_of(q['q']['en'])
        name = q['q']['as'].split(' পোৱালিক')[0].split(' পোৱালীক')[0].strip()
        animal_as.setdefault(a, name)
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = o['as'].replace(' — শুদ্ধ', '')
        animal = verify1124.animal_of(q['q']['en'])
        a_as = animal_as.get(animal, animal)
        key = q['options'][q['correct']]
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        owner = PRIORITY.get(wrong['en'].lower()) or OWNER.get(wrong['en'].lower())
        if owner and owner != animal:
            note = "'%s' is the young of the %s, so it answers a question about the %s" % (wrong['en'], owner, owner)
            note_as = "'%s' (%s) %s পোৱালি, সেয়ে সি সেই প্ৰশ্নৰহে উত্তৰ" % (
                wrong['en'], wrong['as'], animal_as.get(owner, owner))
        else:
            note = "'%s' is no name for the young of the %s" % (wrong['en'], animal)
            note_as = "'%s' (%s) %s পোৱালিৰ নাম নহয়" % (wrong['en'], wrong['as'], a_as)
        en = ("The young of the %s is called a %s. %s. Check: 'a baby %s' is a '%s'."
              % (animal, key['en'].lower(), note, animal, key['en'].lower()))
        as_ = ("%s পোৱালিক '%s' (%s) বোলা হয়। %s। পৰীক্ষা: %s পোৱালি '%s'।"
               % (a_as, key['en'], key['as'], note_as, a_as, key['en']))
        q['explanation'] = {'en': en, 'as': as_}
        key['as'] = '%s — শুদ্ধ' % key['as']
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
