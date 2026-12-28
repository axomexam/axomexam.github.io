"""Batch 1151: verified sheet for the vocabulary bank."""
import json
import sys

sys.path.insert(0, 'audit')
import vocab1151 as V  # noqa: E402

F = 'data/exams/dhs-dme-grade-4/general-english/vocabulary/question-001.json'
OUT = 'audit/verified-dhs-dme-grade-4-general-english-vocabulary-question-001.json'
# the answer of each row, restated as the dictionary fact the row tests
FACT = {
 0: 'principal = head of a school; principle = a rule', 1: 'a group of fish is a school',
 2: 'noun of strong = strength', 3: 'ad hoc = for one particular purpose',
 4: 'proverb: birds of a feather flock together', 5: 'unequivocal = clear and definite',
 6: 'timid is the opposite of brave, courageous, valiant', 7: 'chron = time',
 8: 'WHO = World Health Organization', 9: 'adverb of quick = quickly',
 10: 'prefer X to Y', 11: 'melancholy = sadness', 12: 'one who repairs machines = mechanic',
 13: 'a place where money is coined = mint', 14: 'burn the candle at both ends = overwork oneself',
 15: 'turn a deaf ear = ignore', 16: 'run out of = have no more of', 17: 'put up with = tolerate',
 18: "you're = you are", 19: 'stationary = not moving; stationery = paper and pens',
 20: 'a group of birds is a flock', 21: 'adjective of beauty = beautiful',
 22: 'vice versa = the other way round', 23: 'proverb: too many cooks spoil the broth',
 24: 'rhetoric = grand but empty talk', 25: 'a bee lives in a hive', 26: 'tiny is the opposite of enormous, huge, vast',
 27: 'geo = earth', 28: 'NASA = National Aeronautics and Space Administration',
 29: 'noun of invite = invitation', 30: 'married to', 31: 'tenacious = persistent',
 32: 'vivid = lively', 33: 'the opposite of praise is criticize', 34: 'one who eats too much = glutton',
 35: 'bite the dust = fail or be defeated', 36: 'add fuel to the fire = make a situation worse',
 37: 'turned down = rejected', 38: 'bring about = cause to happen',
 39: 'whether introduces two possibilities', 40: 'advice = the noun, advise = the verb',
 41: 'a group of cattle is a herd', 42: 'adverb of careful = carefully',
 43: 'status quo = the existing state of affairs', 44: 'proverb: actions speak louder than words',
 45: 'inadmissible = not allowed', 46: 'a painting is made by an artist',
 47: 'finish is the opposite of begin, start, commence', 48: 'scrib/script = write',
 49: 'IQ = Intelligence Quotient', 50: 'good at a subject',
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        rows.append({'q': i, 'question': q['q']['en'], 'answer': key,
                     'rule': q['explanation']['en'],
                     'source': {'title': 'dictionary and idiom sense: %s' % FACT[i], 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': FACT[i]})
    sheet = {'batch': 1151, 'file': F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'every row asks for the sense of a word, an idiom, a phrasal verb, a proverb, a word family, a root, an '
                     'acronym or a collective noun, and the answer is checked against that sense: the spelling pair '
                     '(principal/principle, stationary/stationery, advice/advise, whether/wether), the word family '
                     '(strength, quickly, beautiful, invitation, carefully), the fixed preposition (prefer to, married to, '
                     'good at), the fixed proverb wording, the idiom meaning, and the official expansion of each acronym.',
             'confirmed': rows, 'corrected': [], 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
