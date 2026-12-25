"""Batch 945: verified key corrections (R57)."""
import json, sys
sys.path.insert(0, 'audit')
import render

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'
FIX = {220: 'Homen Borgohain', 227: 'Homen Borgohain'}

doc = json.load(open(P, encoding='utf8'))
qs = doc if isinstance(doc, list) else doc['questions']
for i, name in FIX.items():
    q = qs[i]
    idx = [j for j, o in enumerate(q['options']) if o['en'] == name]
    assert len(idx) == 1, (i, name, [o['en'] for o in q['options']])
    print(i, 'key', q['correct'], '->', idx[0], q['options'][idx[0]]['en'])
    q['correct'] = idx[0]
render.save(P, doc)
