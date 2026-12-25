"""Batch 949 repairs: three stems were word-for-word repeats of another row.

15 and 86 asked the same sentence, 21 and 43 the same, 24 and 91 the same. The
later row of each pair keeps its own fault word but gets a stem of its own, so
the file teaches three errors instead of teaching two of them twice.
"""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/vocabulary/error-detection/'
     'question-001.json')

STEM = {
    43: ('তোমাৰ ফুফু এজন শিক্ষকৰ সৈতে বিবাহিত।',
         'Find the error in the sentence: Rita is married with a teacher.',
         ['Rita', 'with', 'married', 'teacher'], 1),
    86: ('মোৰ এজন বন্ধু দিল্লীত বাস কৰে।',
         'Find the error in the sentence: One of my friend lives in Delhi.',
         ['One of', 'friend', 'my', 'Delhi'], 1),
    91: ('আমি সমস্যাটোৰ বিষয়ে আলোচনা কৰিছিলোঁ।',
         'Find the error in the sentence: We discussed about the problem.',
         ['about', 'discussed', 'the', 'problem'], 0),
}

GLOSS = {'Rita': 'ৰীতা', 'teacher': 'শিক্ষক', 'Delhi': 'দিল্লী', 'problem': 'সমস্যা'}


def main():
    opt = importlib.util.spec_from_file_location('o', 'audit/opt949.py')
    om = importlib.util.module_from_spec(opt)
    opt.loader.exec_module(om)
    qs = json.load(open(P, encoding='utf8'))
    for row, (stem_as, stem_en, opts, key) in STEM.items():
        q = qs[row]
        q['q']['as'] = stem_as
        q['q']['en'] = stem_en
        for o, text in zip(q['options'], opts):
            o['en'] = text
            o['as'] = om.MAP.get(text) or GLOSS[text]
        q['correct'] = key
    render.save(P, qs)
    print('repaired stems', sorted(STEM))


if __name__ == '__main__':
    main()
