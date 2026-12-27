"""Batch 1122: write the 105 sound explanations from the recorded sounds."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1122  # noqa: E402

F = verify1122.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1122/sounds.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
SOUNDS = mod.SOUNDS

ANIMAL_OF = {}
for animal, sounds in SOUNDS.items():
    for s in sounds:
        ANIMAL_OF.setdefault(s, animal)
PRIORITY = {'bark': 'dog', 'moo': 'cow', 'bleat': 'sheep', 'hiss': 'snake', 'roar': 'lion', 'growl': 'tiger',
            'howl': 'wolf', 'quack': 'duck', 'cluck': 'hen', 'hoot': 'owl', 'chirp': 'sparrow', 'buzz': 'bee',
            'croak': 'frog', 'caw': 'crow', 'bray': 'donkey', 'neigh': 'horse', 'grunt': 'pig', 'trumpet': 'elephant',
            'coo': 'dove', 'squeak': 'mouse', 'screech': 'hawk', 'squawk': 'parrot', 'honk': 'goose',
            'chatter': 'monkey', 'bellow': 'ox', 'yelp': 'fox', 'meow': 'cat', 'purr': 'cat', 'mew': 'kitten',
            'whine': 'dog', 'crow': 'rooster', 'gobble': 'turkey', 'laugh': 'hyena', 'song': 'whale', 'click': 'dolphin',
            'hum': 'llama', 'snort': 'rhinoceros', 'scream': 'peacock', 'cheep': 'chick', 'whinny': 'horse'}


def main():
    qs = json.load(open(F, encoding='utf8'))
    animal_as = {}
    for q in qs:
        a = verify1122.animal_of(q['q']['en'])
        name = q['q']['as'].split(' কৰা')[0].strip()
        for suffix in ('ৱে', 'ই', 'ে'):
            if name.endswith(suffix):
                name = name[:-len(suffix)]
                break
        animal_as.setdefault(a, name)
    for i, q in enumerate(qs):
        for o in q['options']:
            o['as'] = o['as'].replace(' — শুদ্ধ', '')
        animal = verify1122.animal_of(q['q']['en'])
        key = q['options'][q['correct']]
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        maker = PRIORITY.get(wrong['en'].lower()) or ANIMAL_OF.get(wrong['en'].lower())
        if maker and maker != animal:
            note = "'%s' is the sound of the %s, so it answers a question about the %s" % (wrong['en'], maker, maker)
            note_as = "'%s' (%s) %sৰ মাত, সেয়ে সি সেই প্ৰশ্নৰহে উত্তৰ" % (wrong['en'], wrong['as'],
                                                                      animal_as.get(maker, maker))
        else:
            note = "'%s' is not a sound of the %s" % (wrong['en'], animal)
            note_as = "'%s' (%s) %sৰ মাত নহয়" % (wrong['en'], wrong['as'], animal_as.get(animal, animal))
        en = ("The %s makes a %s. %s. Check: 'a %s' makes a '%s'."
              % (animal, key['en'].lower(), note, animal, key['en'].lower()))
        as_ = ("%sৰ মাত '%s' (%s)। %s। পৰীক্ষা: %sৰ মাত '%s'।"
               % (animal_as.get(animal, animal), key['en'], key['as'], note_as,
                  animal_as.get(animal, animal), key['en']))
        q['explanation'] = {'en': en, 'as': as_}
        key['as'] = '%s — শুদ্ধ' % key['as']
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
