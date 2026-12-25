"""Batch 945: does each written explanation name the row's key?

Reads the facts, composes the text the applier will write, and applies the same
test audit_file.py uses (the key, or its first two distinctive words, must appear
in the English explanation). Prints the rows that fail.
"""
import importlib.util, json, sys
sys.path.insert(0, 'audit')

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'


def load(path, name='m'):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


facts = load('audit/facts945.py')
fix = load('audit/fix945.py', 'fx')
qs = json.load(open(P, encoding='utf8'))
bad = []
for i, q in enumerate(qs):
    if i not in facts.ROWS:
        bad.append(i)
        continue
    en, asm, _ = fix.compose(i, q, facts.ROWS[i], facts)
    key = q['options'][q['correct']]['en'].lower()
    words = [w for w in key.replace('/', ' ').split() if len(w) > 3]
    if not (key in en.lower() or (words and all(w in en.lower() for w in words[:2]))):
        bad.append(i)
print('rows with a fact:', len(facts.ROWS), '/', len(qs))
print('misaligned rows:', len(bad))
print(bad[:40])
