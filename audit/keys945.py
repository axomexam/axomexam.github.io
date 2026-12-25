"""Batch 945: verified key corrections (R57).

PR #148 moved rows 220 and 227 to 'Homen Borgohain' on a false premise. The
sources say 'Mamore Dhora Tarowal' is Mamoni Raisom Goswami's novel and
'Kathanibari Ghat' is Mahim Bora's; both are restored here. Row 331 asked for a
poetry collection of Nalini Bala Devi and keyed 'Smritir Tirtha', which is her
autobiography, so the stem is reworded to the fact the articles carry (R46/R54).
"""
import json, sys
sys.path.insert(0, 'audit')
import render

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'

FIX = {154: 'Sankardeva', 220: 'Mamoni Raisom Goswami', 227: 'Mahim Bora'}
STEM = {
    331: (
        'Which of the following works is an autobiographical work of Nalini Bala Devi?',
        'তলৰ কোনটো নলিনী বালা দেৱীৰ আত্মজীৱনীমূলক গ্ৰন্থ?',
    )
}

doc = json.load(open(P, encoding='utf8'))
qs = doc if isinstance(doc, list) else doc['questions']
for i, name in FIX.items():
    q = qs[i]
    idx = [j for j, o in enumerate(q['options']) if o['en'] == name]
    assert len(idx) == 1, (i, name, [o['en'] for o in q['options']])
    print(i, 'key', q['correct'], '->', idx[0], q['options'][idx[0]]['en'])
    q['correct'] = idx[0]
for i, (en, asm) in STEM.items():
    print(i, 'stem was:', qs[i]['q']['en'])
    qs[i]['q']['en'], qs[i]['q']['as'] = en, asm
render.save(P, doc)
