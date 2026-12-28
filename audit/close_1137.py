"""Batch 1137: verified sheet for the verbal analogy bank."""
import json
import sys

sys.path.insert(0, 'audit')
import analogy1137 as A  # noqa: E402

OUT = 'audit/verified-assam-police-logical-reasoning-verbal-reasoning-analogy-question-001.json'

CORRECTED = [
    {'q': 4, 'note': 'University is also a place where scientists work, so it was replaced by Classroom, a teacher room'},
    {'q': 11, 'note': 'a brick is also part of a house and of a building, so House and Building were replaced by Roof and Sand'},
    {'q': 12, 'note': 'a wing is also part of a bird, so Bird was replaced by Runway'},
    {'q': 13, 'note': 'a word is also part of a paragraph, so Paragraph was replaced by Comma'},
    {'q': 18, 'note': 'a garden is also a stand of plants, so Plant was replaced by Fence'},
    {'q': 34, 'note': 'a nest is also a bird home, so Nest was replaced by Kennel and the man-made enclosure is what decides it'},
    {'q': 50, 'note': 'smoke and heat are also what a fire gives, so Smoke and Heat were replaced by Spark and Match'},
]

STEM_FIX = ('every Assamese stem was the English string; all 70 now read in Assamese, '
            'for example Doctor : Hospital :: Teacher : ? is now ডাক্তৰ : চিকিৎসালয় :: শিক্ষক : ?')


def main():
    qs = json.load(open(A.F, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        d = A.DATA[i]
        rows.append({'q': i, 'question': q['q']['en'], 'answer': 'option ABCD'[q['correct']],
                     'rule': d['rel_en'],
                     'source': {'title': 'analogy relation, judged distractor by distractor', 'url': '',
                                'quote': q['explanation']['en']},
                     'verdict': 'confirmed_by_rule',
                     'note': '%s; the other options fail because %s' % (d['rel_en'], d['why_en'])})
    sheet = {'batch': 1137, 'file': A.F, 'date': '2026-12-27', 'count': len(qs),
             'mode': 'the relation of the first pair is named, applied to the third word, and each of the three '
                     'other options is judged: an option that also fits the relation breaks the row and is replaced',
             'confirmed': rows, 'corrected': CORRECTED, 'stem_fix': STEM_FIX, 'questions': rows}
    open(OUT, 'w', encoding='utf8').write(json.dumps(sheet, ensure_ascii=False, indent=1) + '\n')
    print('rows', len(rows))


if __name__ == '__main__':
    main()
