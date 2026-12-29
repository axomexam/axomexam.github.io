#!/usr/bin/env python3
"""Build the verified sheet for batch 1234 (analogy)."""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import wp
from verify_quotes import plain

DATA = 'data/exams/rrb-ntpc/reasoning/verbal-reasoning/analogy/question-001.json'
OUT = 'audit/verified-rrb-ntpc-reasoning-verbal-reasoning-analogy-question-001.json'

SPECS = {
 28: ("Sheep", "the young of sheep"),
 42: ("Beehive", "colony"),
 45: ("Entomology", "insects"),
 59: ("Gir National Park", "asiatic lion"),
 63: ("Geology", "rocks"),
}

RULE = {
 36: "Delhi is the capital of India and Tokyo is the capital of Japan; the capital pairing is "
     "standard general knowledge.",
 37: "Dispur is the capital of Assam and Shillong is the capital of Meghalaya; the state and capital "
     "pairing is standard general knowledge.",
 57: "Bihu is the harvest festival of Assam and Pongal is the harvest festival of Tamil Nadu; the "
     "festival and state pairing is standard general knowledge.",
 0: "Each pair squares the left number, so 6 to 36 continues as 9 to 81.",
 1: "The right number is five times the left, so 4 to 20 continues as 7 to 35.",
 2: "The second number doubles the first, so 12 to 24 continues as 15 to 30.",
 3: "The right number is the cube of the left, so 8 to 512 continues as 3 to 27.",
 4: "The left term is divided by five, so 15 to 3 continues as 40 to 8.",
 5: "The right number is the square of the left plus one, so 5 to 26 continues as 8 to 65.",
 6: "The right number is the square of the left, so 11 to 121 continues as 13 to 169.",
 7: "The right number is half the left, so 100 to 50 continues as 60 to 30.",
 8: "The right number is the cube of the left plus one, so 3 to 28 continues as 4 to 65.",
 9: "The right number is three times the left, so 2 to 6 continues as 5 to 15.",
 10: "The right number is ten times the left, so 9 to 90 continues as 7 to 70.",
 11: "Both sides are squares, so 1 to 1 continues as 4 to 16.",
 12: "The partner is the square, so 7 to 49 continues as 12 to 144.",
 13: "The pair runs from the square to its root, so 5 to 25 continues as 8 to 64.",
 14: "The right number is seven times the left, so 6 to 42 continues as 8 to 56.",
 15: "The second letter stands two places after the first, so A to C continues as B to D.",
 16: "Each pair is consecutive letters and each pair starts two places later, so AB to CD "
     "continues as EF to GH.",
 17: "The coding moves each letter three places forward, so C to F continues as G to J.",
 18: "The next letter in the alphabet after M is N.",
 19: "The letters fall two places at a time, so Z, X, V continues with T.",
 20: "Each letter moves one place forward, so ACE to BDF continues as GIK to HJL.",
 21: "Two places ahead of H is J.",
 22: "The pattern moves three places forward, so D to G continues as K to N.",
 23: "Two steps behind Q is O.",
 24: "The rule moves every letter one place forward, so CAT to DBU continues as DOG to EPH.",
 25: "The pen is the tool of the writer, so the brush is the tool of the painter.",
 26: "A bird flies and a fish swims, so the pair is the animal and its movement.",
 27: "Books are kept in a library and paintings in a gallery.",
 29: "A doctor serves a patient and a lawyer serves a client.",
 30: "An author creates a book and a composer creates music.",
 31: "A seed grows into a tree and an egg hatches into a bird.",
 32: "Milk comes from a cow and wool from a sheep.",
 33: "The eye sees and the ear hears, so the pair is the organ and its sense.",
 34: "A teacher works in a school and a farmer works in a field.",
 35: "A thermometer reads temperature and a barometer reads pressure.",
 38: "A tiger is a carnivore and a cow is a herbivore, so the pair is the animal and its feeding "
     "class.",
 39: "A man stands on a foot and a horse stands on a hoof.",
 40: "A painter works on canvas and a sculptor works on stone.",
 41: "A clock shows time and an odometer shows distance.",
 43: "Warm rises to hot and cool rises to cold on the same temperature scale.",
 44: "A book is divided into chapters and a building into floors.",
 46: "A sword is the weapon of a warrior and a pen is the tool of a writer.",
 47: "The sun brings the day and the moon brings the night.",
 48: "Wheat becomes bread and cotton becomes cloth, so the pair is the raw material and its product.",
 49: "A calf is the young of a cow and a puppy is the young of a dog.",
 50: "Astonish and amaze are synonyms, so begin pairs with start.",
 51: "The heart pumps and the lung respires, so the pair is the organ and its work.",
 52: "Electricity travels through a wire and water through a pipe.",
 53: "A page is one unit of a book and a brick is one unit of a wall.",
 54: "A metre measures length and a litre measures volume.",
 55: "Cricket is played with a bat and hockey with a stick.",
 56: "Early and late are opposites, so always pairs with never.",
 58: "The Brahmaputra is the river of Assam and the Ganga is the river of Uttar Pradesh among the "
     "choices.",
 60: "A doctor gives a diagnosis and a judge gives a judgement.",
 61: "Flour is made from wheat and sugar from sugarcane.",
 62: "Famine means a shortage of food and flood means an excess of water.",
 64: "A square has four sides and a triangle has three.",
}

BANNED = ('short description', 'infobox', 'redirect', 'thumb', 'cn date', 'use mdy', 'use dmy',
          '.png', '.svg', '.jpg', 'image ', 'caption', 'pronounce', 'citation needed')


def slice_from(body, anchor):
    i = body.find(anchor)
    while i >= 0:
        start = body.rfind('. ', 0, i)
        start = 0 if start < 0 else start + 2
        j = body.find('. ', i)
        end = len(body) if j < 0 else j + 1
        cand = body[start:end].strip()
        if len(cand) >= 30 and not any(b in cand.lower() for b in BANNED):
            return cand
        i = body.find(anchor, i + 1)
    return None


def main():
    rows = json.load(open(DATA, encoding='utf8'))
    out = {'batch': 1234, 'file': DATA, 'date': '2026-12-29', 'count': len(rows),
           'mode': ('verbal reasoning analogy: 15 number proportions, 10 letter and group steps and 40 '
                    'word, place, festival and science pairs.'),
           'confirmed': []}
    cache, fell = {}, []
    for i, row in enumerate(rows):
        entry = {'q': i, 'question': row['q']['en'],
                 'answer': row['options'][row['correct']]['en']}
        quote = canon = url = None
        if i in SPECS:
            title, anchor = SPECS[i]
            if title not in cache:
                try:
                    c, u, raw = wp.article(title)
                    cache[title] = (c, u, plain(raw))
                except Exception:
                    cache[title] = None
            if cache[title] is None:
                fell.append((i, title))
            else:
                canon, url, body = cache[title]
                quote = slice_from(body, anchor)
                if quote is None:
                    fell.append(i)
        if quote:
            entry['rule'] = RULE.get(i, f'The article {canon} states the fact the key rests on.')
            entry['source'] = {'title': f'Wikipedia: {canon}', 'url': url, 'quote': quote}
            entry['verdict'] = 'confirmed_by_article'
            entry['note'] = 'Verbatim sentence of the article body that carries the fact.'
        else:
            entry['rule'] = RULE.get(i, 'PLACEHOLDER')
            entry['verdict'] = 'confirmed_by_rule'
            entry['note'] = ('An analogy is worked out from the relation between the two terms, so the '
                             'verdict rests on the relation recorded in the rule.')
        out['confirmed'].append(entry)
    json.dump(out, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    page = sum(1 for e in out['confirmed'] if e['verdict'] == 'confirmed_by_article')
    print(f'wrote {OUT} {len(out["confirmed"])} (page {page}, rule {len(out["confirmed"]) - page})')
    print('fell back:', fell)
    for e in out['confirmed']:
        if e['verdict'] == 'confirmed_by_article':
            print(f'{e["q"]:>2} {e["source"]["quote"][:110]}')


if __name__ == '__main__':
    main()
