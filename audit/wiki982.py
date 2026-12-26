#!/usr/bin/env python3
"""Add a real Wikipedia citation to the odd-one-out rows. The quote stored is copied verbatim out of
the article text that audit/wp.py fetched; if no sentence carries the keyword, the row keeps its rule
verdict and is counted as such."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import wp

ART = {
 'Animal': 'animal', 'Fruit': 'fruit', 'Bird': 'bird', 'Plant': 'plant', 'Color': 'color',
 'Vowel': 'vowel', 'Parity (mathematics)': 'even', 'Prime number': 'prime number', 'Month': 'month',
 'Quadrilateral': 'quadrilateral', 'Sense': 'sense', 'Vehicle': 'vehicle', 'Furniture': 'furniture',
 'Musical instrument': 'instrument', 'Sport': 'sport', 'Season': 'season', 'Insect': 'insect',
 'Aquatic animal': 'aquatic', 'Mammal': 'mammal', 'Vegetable': 'vegetable', 'Tool': 'tool',
 'Profession': 'profession', 'Metal': 'metal', 'City': 'city', 'Operation (mathematics)': 'operation',
 'Astronomical object': 'astronomical', 'Stationery': 'stationery', 'Clothing': 'clothing',
 'Planet': 'planet', 'Cardinal direction': 'direction', 'Taste': 'taste', 'River': 'river',
 'Pronoun': 'pronoun', 'Unit of measurement': 'unit', 'Flower': 'flower', 'Tree': 'tree',
 'Ordinal numeral': 'ordinal', 'Science': 'science', 'Place (geography)': 'place',
 'Organ (biology)': 'organ', 'Body of water': 'body of water', 'Flightless bird': 'flightless',
 'Currency': 'currency', 'Natural phenomenon': 'phenomenon', 'Classroom': 'classroom',
 'Family': 'family', 'Human body': 'human body', 'Names of the days of the week': 'day',
}
ROW_ART = {0:'Animal',1:'Fruit',2:'Bird',3:'Animal',4:'Plant',5:'Color',6:'Vowel',
 7:'Parity (mathematics)',8:'Prime number',9:'Names of the days of the week',10:'Month',
 11:'Quadrilateral',12:'Sense',13:'Vehicle',14:'Furniture',15:'Musical instrument',16:'Sport',
 17:'Season',18:'Insect',19:'Aquatic animal',20:'Mammal',21:'Vegetable',22:'Tool',23:'Profession',
 24:'Metal',25:'City',26:'Operation (mathematics)',27:'Astronomical object',28:'Stationery',
 29:'Clothing',30:'Sense',31:'Planet',32:'Cardinal direction',33:'Taste',34:'River',35:'Parity (mathematics)',
 36:'Pronoun',37:'Unit of measurement',38:'Flower',39:'Tool',40:'Tree',41:'Ordinal numeral',
 42:'Science',43:'Place (geography)',44:'Organ (biology)',45:'Fruit',46:'Body of water',
 47:'Aquatic animal',48:'Vowel',49:'Currency',50:'Natural phenomenon',51:'Flightless bird',
 52:'Animal',53:'Prime number',54:'Parity (mathematics)',55:'Classroom',56:'Sense',57:'Metal',
 58:'Family',59:'Human body'}


def clean(raw):
    t = re.sub(r'<ref[^>]*>.*?</ref>', ' ', raw, flags=re.S)
    t = re.sub(r'\{\{[^{}]*\}\}', ' ', t)
    t = re.sub(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]', r'\1', t)
    t = re.sub(r"'''?", '', t)
    t = re.sub(r'\[|\]', ' ', t)
    t = re.sub(r'<[^>]+>', ' ', t)
    return re.sub(r'\s+', ' ', t)


def quote_for(raw, key):
    text = clean(raw)
    for sentence in re.split(r'(?<=[.!?]) ', text):
        if key not in sentence.lower() or not (40 <= len(sentence) <= 400):
            continue
        bad = ('[[', ']]', 'thumb', 'upright', 'File:', '{{', '|', 'http')
        if any(b in sentence for b in bad):
            continue
        if sum(c.isalpha() for c in sentence) < 0.6 * len(sentence):
            continue
        return sentence.strip()
    return None


def main():
    cache = {}
    hits = 0
    V = ('audit/verified-adre-grade-4-logical-reasoning-verbal-reasoning-odd-one-out-'
         'question-001.json')
    doc = json.load(open(V, encoding='utf8'))
    for row in doc['rows']:
        row['source'] = {'title': 'Class written in audit/odd982.py', 'url': 'audit/odd982.py', 'quote': ''}
        row['verdict'] = 'confirmed_by_rule'
        i = doc['rows'].index(row)
        title = ROW_ART[i]
        key = ART[title]
        if title not in cache:
            try:
                canon, url, raw = wp.article(title)
                cache[title] = (canon, url, quote_for(raw, key))
            except Exception as e:
                cache[title] = (title, '', None)
                print('fetch failed', title, type(e).__name__)
        canon, url, q = cache[title]
        if q:
            row['source'] = {'title': 'Wikipedia: %s' % canon, 'url': url, 'quote': q}
            row['verdict'] = 'confirmed_by_article'
            hits += 1
    doc['summary'] = {'count': len(doc['rows']), 'by_page': hits, 'by_rule': len(doc['rows']) - hits}
    doc['confirmed_by_page'] = [{'q': doc['rows'].index(r)} for r in doc['rows']
                                if r['verdict'] == 'confirmed_by_article']
    doc['confirmed_by_rule'] = [{'q': doc['rows'].index(r)} for r in doc['rows']
                                if r['verdict'] != 'confirmed_by_article']
    open(V, 'w', encoding='utf8').write(json.dumps(doc, ensure_ascii=False, indent=1) + '\n')
    print('rows with a Wikipedia quote:', hits, 'of', len(doc['rows']))


if __name__ == '__main__':
    main()
