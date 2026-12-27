"""Batch 1117: prove every one-word key against the definition in the stem.

The stem gives a definition ("One who loves books is called —"). The word table gives the meaning of every option. The
check is a word test: the key's meaning must carry the content words of the stem's definition, and no distractor's meaning
may carry as many. A key that named something else would share no words with the definition, and a distractor that also
answered the definition would tie with the key and fail.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/one-word-substitution/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1117/words.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
WORDS = mod.WORDS

STOP = {'one', 'who', 'is', 'called', 'a', 'an', 'the', 'of', 'to', 'in', 'that', 'which', 'and', 'or', 'for', 'by',
        'with', 'his', 'her', 'it', 'not', 'no', 'any', 'very', 'another', 'other', 'does', 'do', 'are', 'made',
        'being', 'have', 'has', 'on', 'at', 'from', 'as', 'but', 'may', 'be', 'when', 'where', 'what', 'into',
        'their', 'them', 'he', 'she', 'they', 'all', 'both', 'out', 'up', 'over', 'so', 'such', 'field', 'any',
        'fields', 'someone', 'person'}
SYN = [{'book', 'books'}, {'stamp', 'stamps'}, {'coin', 'coins'}, {'bird', 'birds'}, {'plant', 'plants'},
       {'insect', 'insects'}, {'star', 'stars'}, {'animal', 'animals'}, {'language', 'languages'},
       {'god', 'gods'}, {'child', 'children'}, {'fear', 'fears'}, {'place', 'places'}, {'dead', 'death'},
       {'murder', 'killing', 'kill'}, {'speech', 'speaking'}, {'word', 'words'}, {'lazy', 'laziness'},
       {'wealthy', 'rich'}, {'eat', 'eats', 'eating'}, {'hate', 'hates', 'hating'}, {'love', 'loves', 'loving'},
       {'study', 'studies', 'studying'}, {'collect', 'collects', 'collecting'}, {'old', 'ancient'},
       {'short', 'brief'}, {'flesh', 'meat'}, {'grain', 'corn'},
       {'ship', 'ships'}, {'aircraft', 'plane', 'planes'}, {'soldier', 'soldiers', 'army'},
       {'government', 'rule', 'ruled'}, {'king', 'queen', 'royal'},
       {'fit', 'suitable'}, {'avoid', 'avoided'}, {'true', 'truth'}, {'praise', 'praising'},
       {'write', 'writes', 'written', 'writing'}, {'live', 'lives', 'living'}, {'keep', 'keeps', 'kept'},
       {'praise', 'praising', 'praises'}, {'high', 'highly'},
       {'make', 'makes', 'made', 'making'}, {'store', 'stores', 'stored', 'storing'}, {'tree', 'trees'},
       {'water', 'waters'}, {'land', 'ground'}, {'music', 'art'}, {'disease', 'diseases', 'illness'},
       {'treat', 'treats', 'treating', 'cure'}, {'eye', 'eyes'}, {'skin', 'skins'}, {'heart', 'hearts'},
       {'bone', 'bones'}, {'mind', 'mental'}, {'body', 'human'}, {'word', 'words', 'language'},
       {'beginner', 'begin', 'beginning'}, {'first', 'maiden'}, {'meeting', 'meet'},
       {'map', 'maps'}, {'alcohol', 'alcoholic'}, {'drink', 'drinks', 'drinking'},
       {'poem', 'poems', 'poetry'}, {'story', 'stories'}, {'life', 'lives'}, {'name', 'named', 'names'},
       {'opposite', 'contrary'}, {'backward', 'backwards', 'both', 'forwards'}]


def words(text):
    out = set()
    for w in re.findall(r"[a-z]+", text.lower()):
        if w not in STOP and len(w) > 1:
            out.add(w)
    return out


def hit(definition, meaning):
    d, m = words(definition), words(meaning)
    score = 0
    for w in d:
        if w in m:
            score += 1
        else:
            for group in SYN:
                if w in group and (group & m):
                    score += 1
                    break
    return score, len(d)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        stem = q['q']['en']
        key = q['options'][q['correct']]['en']
        khit, total = hit(stem, WORDS[key][0])
        need = 1 if total <= 2 else 2
        if khit < need:
            print('row %3d key %-16r meaning %-45r does not answer %r (%d/%d)'
                  % (i, key, WORDS[key][0], stem, khit, total))
            bad += 1
            continue
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            ohit, _ = hit(stem, WORDS[o['en']][0])
            if ohit >= khit:
                print('row %3d distractor %-16r meaning %-45r also answers %r (%d vs key %d)'
                      % (i, o['en'], WORDS[o['en']][0], stem, ohit, khit))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
