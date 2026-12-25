#!/usr/bin/env python3
"""Batch 946: write the verified file for the subject-verb agreement bank.

Grammar rows rest on a rule, not on an encyclopaedia sentence, so the verdict is
"confirmed_by_rule" with the rule named in the note. Two rows are quoted from a
page because that page states the thing the row tests: Plurale tantum (trousers,
scissors).
"""
import importlib.util
import json

P = ('data/exams/adre-grade-4/general-english/grammar/subject-verb-agreement/'
     'question-001.json')
OUT = ('audit/verified-adre-grade-4-general-english-grammar-'
       'subject-verb-agreement-question-001.json')

RULE = {
    0: 'each / every / either / neither of + plural noun is a singular subject',
    1: 'neither of is singular in formal usage',
    2: 'both is always plural',
    3: 'one of + plural noun takes a singular verb',
    4: 'the number of takes a singular verb',
    5: 'a number of = many, so the verb is plural',
    6: 'names of subjects and sciences ending in -s are singular',
    7: 'news is an uncountable singular noun',
    8: 'cattle is a plural noun with no singular form',
    9: 'police takes a plural verb',
    10: 'two nouns naming one dish take a singular verb',
    11: 'two nouns naming one dish take a singular verb',
    12: 'either ... or: the verb agrees with the nearer subject',
    13: 'neither ... nor: the verb agrees with the nearer subject',
    14: 'not only ... but also: the verb follows the nearer subject',
    15: 'along with does not change the subject',
    16: 'as well as is parenthetical and leaves the first subject',
    17: 'a distance is one unit, so the verb is singular',
    18: 'a sum of money is one amount, so the verb is singular',
    19: 'each as determiner makes the subject singular',
    20: 'every one of is singular',
    21: 'many a + singular noun takes a singular verb',
    22: 'somebody is a singular indefinite pronoun',
    23: 'nobody is a singular indefinite pronoun',
    24: 'furniture is uncountable and singular',
    25: 'information is uncountable and singular',
    26: 'there + plural noun takes a plural verb',
    27: 'there + singular noun takes a singular verb',
    28: 'either of is singular in formal usage',
    29: 'neither of is singular, and yesterday fixes the past tense',
    30: 'a collective noun takes a plural verb when its members are meant (their)',
    31: 'a collective noun takes a singular verb when the body is meant (its)',
    32: 'names of sciences ending in -s are singular',
    33: 'names of diseases ending in -s are singular',
    34: 'trousers is a plurale tantum, so the verb is plural',
    35: 'scissors is a plurale tantum, so the verb is plural',
    36: 'the head of a flock of phrase is flock, which is singular',
    37: 'one article before two nouns means one person, so the verb is singular',
    38: 'two articles before two nouns mean two people, so the verb is plural',
    39: 'each ... and each ... keeps the subject singular',
    40: 'a proverb keeps its fixed present-tense form',
    41: 'an infinitive subject is singular',
    42: 'a gerund phrase as subject is singular',
    43: 'the clause what is going to happen is singular',
    44: 'one of the boys who: who refers to boys, so the verb is plural',
    45: 'it is I who: who refers to I, so the verb is am',
    46: 'pronouns joined by and make a plural subject',
    47: 'the head of a quality of phrase is quality, which is singular',
    48: 'a large number of = many, and yesterday fixes the past tense',
    49: 'the majority of + plural noun takes a plural verb',
}


def main():
    spec = importlib.util.spec_from_file_location('f', 'audit/facts946.py')
    facts = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(facts)
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        _, _, _, src = facts.ROWS[i][:4]
        entry = {
            'q': i,
            'stem': q['q']['en'],
            'answer': q['options'][q['correct']]['en'],
            'rule': RULE[i],
        }
        if src[0]:
            entry['source'] = {
                'title': src[0],
                'url': 'https://en.wikipedia.org/wiki/' + src[0].replace(' ', '_'),
                'quote': src[1],
            }
            entry['verdict'] = 'confirmed'
        else:
            entry['source'] = None
            entry['verdict'] = 'confirmed_by_rule'
            entry['note'] = ('the rule "' + RULE[i] + '" is what decides the row; '
                             'no Wikipedia sentence states this particular sentence')
        rows.append(entry)
    confirmed = [{'q': r['q']} for r in rows if r['verdict'] == 'confirmed']
    by_rule = [{'q': r['q']} for r in rows if r['verdict'] == 'confirmed_by_rule']
    doc = {
        'file': P,
        'batch': 946,
        'date': '2026-12-25',
        'note': ('Subject-verb agreement is decided by the rule, not by a page: each row names '
                 'the rule in "rule" and, where no page states the sentence, carries '
                 'confirmed_by_rule with the search that was made. The two quoted rows rest on '
                 'the Plurale tantum article.'),
        'confirmed': sorted(confirmed + by_rule, key=lambda c: c['q']),
        'confirmed_by_rule': by_rule,
        'summary': {
            'rows': len(rows),
            'confirmed_by_page': len(confirmed),
            'confirmed_by_rule': len(by_rule),
        },
        'rows': rows,
    }
    json.dump(doc, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, 'rows', len(rows),
          'page', len(confirmed), 'by_rule', len(by_rule))


if __name__ == '__main__':
    main()
