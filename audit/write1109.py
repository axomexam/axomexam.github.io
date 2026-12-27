"""Batch 1109: write the 65 articles-and-determiners explanations from the per-row rule."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-english/grammar/articles-determiners/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1109/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

GLOSS = {
    'a': 'এটা (ব্যঞ্জনধ্বনিৰ আগত)', 'an': 'এটা (স্বৰধ্বনিৰ আগত)', 'the': 'নিৰ্দিষ্ট article',
    'A': 'এটা (বাক্যৰ আৰম্ভণিত)', 'An': 'এটা (স্বৰধ্বনিৰ আগত)', 'The': 'নিৰ্দিষ্ট article',
    'no article': 'article নালাগে', 'a, an': 'এটা, এটা (স্বৰধ্বনি)', 'an, an': 'এটা, এটা (দুয়ো স্বৰধ্বনি)',
    'an, a': 'এটা, এটা', 'a, a': 'এটা, এটা',
    'a few': 'অলপ (গণনীয়)', 'a little': 'অলপ (অগণনীয়)', 'few': 'কম (গণনীয়)', 'little': 'কম (অগণনীয়)',
    'A few': 'অলপ (গণনীয়)', 'A little': 'অলপ (অগণনীয়)', 'Few': 'কম (গণনীয়)', 'Little': 'কম (অগণনীয়)',
    'many': 'বহুত (গণনীয়)', 'much': 'বহুত (অগণনীয়)', 'Many': 'বহুত (গণনীয়)', 'Much': 'বহুত (অগণনীয়)',
    'some': 'কিছুমান', 'any': 'কোনো (নঞৰ্থক)', 'Some': 'কিছুমান', 'Any': 'কোনো',
    'enough': 'যথেষ্ট', 'no': 'নাই', 'All': 'সকলো', 'Both': 'দুয়োটা', 'Each': 'প্ৰতিজন (এজন এজনকৈ)',
    'Every': 'প্ৰতিজন', 'Either': 'দুটাৰ এটা', 'Neither': 'দুটাৰ এটাও নহয়', 'None': 'এটাও নহয়',
    'This': 'এইটো (একবচন)', 'That': 'সেইটো (একবচন)', 'These': 'এইবোৰ (বহুবচন)', 'It': 'ইটো',
    'something': 'কিবা এটা', 'anything': 'কিছুই (নঞৰ্থক)', 'everything': 'সকলো বস্তু', 'nothing': 'একো নাই',
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        f = FACTS[i]
        stem = q['q']['en'].split(':', 1)[1].strip() if ':' in q['q']['en'] else q['q']['en']
        key = q['options'][q['correct']]['en']
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        other = others[i % len(others)]
        filled = stem.replace('___', key)
        wrong = stem.replace('___', other)
        en = ('%s. Choosing %r would give %r, which the same rule rules out. Check: %r.'
              % (f['rule_en'].rstrip('.'), other, wrong, filled))
        as_ = ('%s। %r বাছনি কৰিলে %r হয়, যিটো একেই নিয়মে অগ্ৰাহ্য। পৰীক্ষা: %r।'
               % (f['rule_as'].rstrip('।'), other, wrong, filled))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], GLOSS.get(o['en'], 'ইংৰাজী শব্দ'))
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
