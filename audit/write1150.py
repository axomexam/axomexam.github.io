"""Batch 1150: gloss every option and write the rule for every row."""
import json
import sys

sys.path.insert(0, 'audit')
import gram1150 as G  # noqa: E402
import gram1150_expl as E  # noqa: E402
import render  # noqa: E402

F = 'data/exams/dhs-dme-grade-4/general-english/grammar/question-001.json'

# the answer of the sheep row was printed in its own stem, so the row asks the same rule with another -en plural
ROW47 = {'en': "The plural of 'ox' is:", 'as': "'ox' ৰ বহুবচন কি?",
         'opts': [('sheep', 'oxen'), ('sheeps', 'oxes'), ('sheepes', 'oxs'), ('sheeppen', 'ox')]}

STEM_AS = {
    1: "___ য়ে মোক সহায় কৰিছিল সেই মানুহজন বৰ দয়ালু আছিল।",
    2: "মই ___ হেৰুৱাইছিলোঁ সেই কলমটো নতুন আছিল।",
    3: "তেওঁ ___ এক কাপ চাহ বনালে।",
    7: "ৰেলগাড়ীখন ___ সময়ত আহিল।",
    25: "এইখন ___ কিতাপ?",
    26: "তেওঁ সেই ল'ৰাটো ___ পিতৃ এজন চিকিৎসক।",
    27: "তেওঁলোকে মেলত ___ আমোদ দিলে।",
    31: "তেওঁ মোৰ ___ খং কৰিছে।",
    50: "মই ___ কামটো কৰিলোঁ।",
    51: "আমি ___ লগ পোৱা মহিলাগৰাকী মোৰ মাহী।",
    56: "তেওঁ ___ সোমবাৰৰ পৰা অনুপস্থিত।",
    57: "তাই এজন চিকিৎসক ___ বিবাহপাশত আবদ্ধ।",
}


def main():
    qs = json.load(open('/tmp/b1150.json', encoding='utf8'))
    qs[47]['q']['en'] = ROW47['en']
    qs[47]['q']['as'] = ROW47['as']
    for o in qs[47]['options']:
        for old, new in ROW47['opts']:
            if o['en'] == old:
                o['en'] = new
                o['as'] = new
    qs[47]['correct'] = next(j for j, o in enumerate(qs[47]['options']) if o['en'] == 'oxen')
    for i, text in STEM_AS.items():
        qs[i]['q']['as'] = text
    missing = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        for o in q['options']:
            if o['en'] not in G.GLOSS:
                missing.append(o['en'])
                continue
            o['as'] = '%s — %s' % (o['en'], G.GLOSS[o['en']])
        k_as = q['options'][key]['as']
        en, as_ = E.EXPL[i]
        q['explanation'] = {'en': '%s So the answer is %s.' % (en, k_en),
                            'as': '%s সেয়ে সঠিক বিকল্প %s।' % (as_, k_as)}
    if missing:
        raise SystemExit('no gloss for %s' % sorted(set(missing)))
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('two rows share a sentence')
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en chars', min(len(t) for t in texts),
          'min as chars', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
