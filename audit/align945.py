"""Batch 945: does each written explanation actually name the row's key? Prints misaligned rows."""
import importlib.util, json

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'

def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod

def norm(extra):
    return {k: (v[0], v[1]) if len(v) == 2 else ('', v[0]) for k, v in extra.items()}

FACTS = {}
for part in 'abcd':
    f = load('audit/facts945%s.py' % part, 'f' + part).FACTS
    x = norm(load('audit/extra945%s.py' % part, 'x' + part).EXTRA)
    for i, (en, asm) in f.items():
        if i in x:
            e, a = x[i]
            en = (e + ' ' + en).strip() if e else en
            asm = (asm + ' ' + a).strip() if a else asm
        FACTS[i] = (en, asm)

qs = json.load(open(P, encoding='utf8'))
bad = []
for i, q in enumerate(qs):
    key = q['options'][q['correct']]['en'].lower()
    en = FACTS[i][0].lower()
    words = [w for w in key.replace('/', ' ').split() if len(w) > 3]
    if key not in en and not all(w in en for w in words[:2]):
        bad.append(i)
print('misaligned rows:', len(bad))
print(bad)
