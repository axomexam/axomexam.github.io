#!/usr/bin/env python3
"""Verify an analogy row against a relation table, and flag a row that has a second true answer.

An analogy "A : B :: C : ?" is only sound when the pair A-B has one relation, that relation gives exactly one word
for C, and no other option also fits. This file carries the relation table for the bank and, for the pairs that have a
defensible alternative (an axe chops and also cuts, a carpenter makes furniture and also doors), a list of those
alternatives, so a second true option is reported instead of passing.
"""
import json
import re
import sys

REL = {
    'young': {'cow': 'calf', 'dog': 'puppy', 'cat': 'kitten', 'hen': 'chick', 'horse': 'foal', 'sheep': 'lamb'},
    'female': {'man': 'woman', 'boy': 'girl', 'king': 'queen', 'actor': 'actress'},
    'workplace': {'nurse': 'hospital', 'teacher': 'school', 'farmer': 'field', 'clerk': 'office'},
    'vehicle': {'pilot': 'aeroplane', 'driver': 'bus'},
    'tool_action': {'chalk': 'write', 'knife': 'cut', 'needle': 'sew', 'axe': 'chop', 'pencil': 'write',
                    'eraser': 'erase'},
    'tool_user': {'sword': 'warrior', 'pen': 'writer', 'stethoscope': 'doctor', 'microscope': 'scientist'},
    'habitat': {'fish': 'water', 'bird': 'sky', 'lion': 'den', 'bee': 'hive', 'spider': 'web',
                'camel': 'desert', 'polar bear': 'ice'},
    'home': {'bird': 'nest', 'spider': 'web', 'lion': 'den', 'bee': 'hive'},
    'gives': {'lamp': 'light', 'fan': 'cool', 'heater': 'warm'},
    'shelter': {'cow': 'shed', 'horse': 'stable'},
    'opposite': {'warm': 'cool', 'day': 'night', 'big': 'small', 'tall': 'short', 'ancient': 'modern',
                 'old': 'new', 'brave': 'coward', 'truth': 'lie', 'grief': 'joy', 'war': 'peace',
                 'poverty': 'wealth', 'sorrow': 'happiness'},
    'sense': {'eye': 'see', 'ear': 'hear', 'nose': 'smell', 'tongue': 'taste'},
    'body_function': {'foot': 'walk', 'hand': 'hold', 'skin': 'touch'},
    'time': {'sun': 'day', 'moon': 'night'},
    'source': {'tree': 'wood', 'sheep': 'wool', 'cow': 'milk', 'hen': 'egg', 'silkworm': 'silk',
               'oyster': 'pearl', 'wheat': 'flour', 'sugarcane': 'sugar', 'milk': 'butter', 'crude oil': 'petrol'},
    'part': {'book': 'chapter', 'building': 'floor', 'army': 'soldier', 'team': 'player', 'class': 'student',
             'bouquet': 'flowers', 'crowd': 'people', 'flock': 'sheep', 'herd': 'cattle',
             'orchestra': 'musician'},
    'instrument': {'clock': 'time', 'calendar': 'date', 'thermometer': 'temperature', 'barometer': 'pressure',
                   'speedometer': 'speed', 'ammeter': 'current', 'odometer': 'distance'},
    'works_on': {'chisel': 'stone', 'saw': 'wood', 'file': 'metal'},
    'lacks': {'atheist': 'god', 'blind': 'sight', 'illiterate': 'education', 'orphan': 'parents'},
    'professional_client': {'doctor': 'patient', 'lawyer': 'client', 'teacher': 'student', 'coach': 'trainee'},
    'movement': {'bird': 'fly', 'fish': 'swim', 'kangaroo': 'hop', 'snake': 'crawl'},
    'worn': {'shoe': 'foot', 'glove': 'hand', 'hat': 'head', 'belt': 'waist', 'ring': 'finger', 'bangle': 'wrist'},
    'maker': {'mason': 'wall', 'carpenter': 'furniture', 'author': 'book', 'composer': 'music', 'engineer': 'machine',
              'architect': 'building', 'sculptor': 'statue', 'poet': 'poem'},
}

# a defensible second answer for the pair (relation, left word)
ALTS = {
    ('tool_action', 'axe'): ['cut'],
    ('maker', 'carpenter'): ['door'],
    ('maker', 'composer'): ['song'],
    ('professional_client', 'coach'): ['player'],
    ('part', 'building'): ['room'],
    ('vehicle', 'driver'): ['train', 'car'],
}

STEM = re.compile(r'^(.+?)\s*:\s*(.+?)\s*::\s*(.+?)\s*:\s*\?$')


def parse(stem):
    m = STEM.match(stem.strip())
    return (m.group(1).lower(), m.group(2).lower(), m.group(3).lower()) if m else (None, None, None)


def family_of(left, right):
    """Every family that explains the pair, in either direction."""
    out = []
    for fam, pairs in REL.items():
        if pairs.get(left) == right:
            out.append((fam, pairs, False))
        elif pairs.get(right) == left:
            out.append((fam, pairs, True))
    return out


def owner(fam, word):
    """Which left-hand word gives this right-hand word."""
    for left, right in REL[fam].items():
        if right == word:
            return left
    return None


def check(i, q):
    a, b, c = parse(q['q']['en'])
    if a is None:
        return None, 'stem not in analogy form'
    fams = family_of(a, b)
    if not fams:
        return False, f'no relation recorded for {a} : {b}'
    said = q['options'][q['correct']].get('en', '').lower()
    alt = [o.get('en', '').lower() for j, o in enumerate(q['options']) if j != q['correct']]
    reasons = []
    for fam, pairs, flipped in fams:
        if flipped:
            want = next((left for left, right in pairs.items() if right == c), None)
        else:
            want = pairs.get(c)
        if want is None:
            reasons.append(f'{fam}: no entry for {c}')
            continue
        if said != want:
            reasons.append(f'{fam}: {c} needs {want}, answer says {said}')
            continue
        clash = [w for w in alt if w in ALTS.get((fam, c), [])]
        if clash:
            reasons.append(f'{fam}: second true option beside {want}: {clash}')
            continue
        return True, f'{c} : {want} ({fam}{", reversed" if flipped else ""})'
    return False, '; '.join(reasons)


def duplicates(d):
    seen, dup = {}, []
    for i, q in enumerate(d):
        a, b, c = parse(q['q']['en'])
        ans = q["options"][q["correct"]].get("en", "").lower()
        for key in ((a, b), (b, a), (c, ans)):
            if key in seen and seen[key] != i:
                dup.append((i, seen[key], key))
            seen.setdefault(key, i)
    return dup


def main():
    d = json.load(open(sys.argv[1], encoding='utf8'))
    bad = 0
    for i, q in enumerate(d):
        ok, why = check(i, q)
        if ok is not True:
            bad += 1
            print(f'[{i}] {why}')
    for i, j, key in duplicates(d):
        print(f'[{i}] shares {key} with row {j}')
    print(f'failing {bad} of {len(d)}')


if __name__ == '__main__':
    main()
