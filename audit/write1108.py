"""Batch 1108: write the 79 fill-in-the-blanks explanations from the per-row rule."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-english/fill-in-the-blanks/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1108/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

AS_OPT = {
    'since': 'পৰা (সময়ৰ বিন্দু)', 'for': 'বাবে (সময়ৰ দৈৰ্ঘ্য)', 'from': 'পৰা', 'by': 'দ্বাৰা / লৈকে',
    'in': 'ভিতৰত / -ত', 'on': 'ওপৰত / -ত (দিন)', 'at': '-ত (সময়)', 'The': 'নিৰ্দিষ্ট article',
    'A': 'এটা', 'An': 'এটা (স্বৰধ্বনিৰ আগত)', 'No article': 'article নাই',
    'a': 'এটা', 'an': 'এটা (স্বৰধ্বনিৰ আগত)', 'the': 'নিৰ্দিষ্ট article',
    'is': 'হয় (একবচন)', 'are': 'হয় (বহুবচন)', 'was': 'আছিল (একবচন)', 'were': 'আছিল (বহুবচন)',
    'have': 'আছে / -ইছে (বহুবচন)', 'has': 'আছে (একবচন)',
    'can': 'পাৰে', 'could': 'পাৰিছিল', 'may': 'পাৰে (অনুমতি)', 'might': 'হ’ব পাৰে',
    'must': 'নিশ্চয় লাগে', 'should': 'উচিত', 'would': 'হ’লহেঁতেন', 'will': 'হ’ব', 'shall': 'হ’ব',
    'because': 'কাৰণে', 'so': 'সেয়ে', 'but': 'কিন্তু', 'although': 'যদিও', 'or': 'নাইবা',
    'and': 'আৰু', 'than': 'তকৈ', 'to': 'লৈ / -ৰ সৈতে', 'of': 'ৰ', 'with': 'লগত',
    'many': 'বহুত (গণনীয়)', 'much': 'বহুত (অগণনীয়)', 'more': 'অধিক', 'most': 'আটাইতকৈ বেছি',
    'little': 'কম (অগণনীয়)', 'few': 'কম (গণনীয়)', 'a few': 'কিছুমান (গণনীয়)',
    'any': 'কোনো (নঞৰ্থক)', 'some': 'কিছুমান', 'every': 'প্ৰতি', 'all': 'সকলো', 'both': 'দুয়োটা',
    'who': 'যি (কৰ্তা)', 'whom': 'যাক (কৰ্ম)', 'whose': 'যাৰ', 'which': 'যি (বস্তু)',
    'where': 'য’ত', 'when': 'যেতিয়া', 'that': 'যি',
    'because of': 'বাবে (বিশেষ্যৰ সৈতে)', 'up': 'ওপৰলৈ / সম্পূৰ্ণৰূপে', 'off': 'বন্ধ / বাতিল',
    'out': 'ওলাই', 'into': 'ভিতৰলৈ', 'If': 'যদি', 'Unless': 'যদিহে নহয়', 'unless': 'যদিহে নহয়',
    'enough': 'যথেষ্ট', 'too': 'অতি (অধিক)', 'very': 'বৰ', 'as': 'দৰে', 'among': 'মাজত',
    'told': 'ক’লে', 'tell': 'কোৱা', 'tells': 'কয়', 'telling': 'কৈ থকা', 'then': 'তেতিয়া',
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        f = FACTS[i]
        stem = q['q']['en']
        if stem.startswith('Fill in the blank'):
            stem = stem.split(':', 1)[1].strip()
        key = q['options'][q['correct']]['en']
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        other = others[i % len(others)]
        filled = stem.replace('___', key)
        wrong = stem.replace('___', other)
        en = ('%s. Choosing %r instead would give %r, which the same rule rules out. Check: %r.'
              % (f['rule_en'].rstrip('.'), other, wrong, filled))
        as_ = ('%s। %r বাছনি কৰিলে %r হয়, যিটো একেই নিয়মে অগ্ৰাহ্য। পৰীক্ষা: %r।'
               % (f['rule_as'].rstrip('।'), other, wrong, filled))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], AS_OPT.get(o['en'], 'ইংৰাজী শব্দ'))
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
