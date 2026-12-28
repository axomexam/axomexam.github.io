"""Batch 1168: give every three-option row a fourth option.

The new option carries the error of one wrong option and the error of another, so it is wrong for two
reasons at once and cannot be the answer.
"""
import difflib
import json

F = 'data/exams/dhs-dme-technical/general-english/grammar/sentence-correction/question-001.json'


def edits(key, other):
    a, b = key.split(), other.split()
    out = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, a, b).get_opcodes():
        if tag != 'equal':
            out.append((i1, i2, b[j1:j2]))
    return out


def apply(words, edit_list):
    out = list(words)
    for i1, i2, rep in sorted(edit_list, key=lambda e: -e[0]):
        out[i1:i2] = rep
    return out


def merge(key, w1, w2):
    e1, e2 = edits(key, w1), edits(key, w2)
    if not e1 or not e2:
        return None
    used = set()
    for i1, i2, _ in e1:
        used.update(range(i1, i2 if i2 > i1 else i1 + 1))
    if any(any(i in used for i in range(i1, i2 if i2 > i1 else i1 + 1)) for i1, i2, _ in e2):
        return None
    return ' '.join(apply(key.split(), e1 + e2))


MUTATE = [(' did ', ' does '), (' has ', ' have '), (' have ', ' has '), (' does ', ' do '),
          (' is ', ' are '), (' are ', ' is '), (' was ', ' were '), (' were ', ' was '),
          (' in ', ' on '), (' on ', ' in '), (' to ', ' for '), (' a ', ' an '), (' an ', ' a '),
          (' from ', ' than '), (' than ', ' then '), (' of ', ' for '), (' with ', ' to ')]


def mutate(sentence):
    for old, new in MUTATE:
        if old in sentence:
            return sentence.replace(old, new, 1)
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    added = 0
    for i, q in enumerate(qs):
        if len(q['options']) >= 4:
            continue
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        cand = None
        for a in range(len(wrong)):
            for b in range(len(wrong)):
                if a == b:
                    continue
                cand = merge(key, wrong[a], wrong[b])
                if cand and cand != key and cand not in {o['en'] for o in q['options']}:
                    break
                cand = None
            if cand:
                break
        if not cand:
            for w in wrong:
                cand = mutate(w)
                if cand and cand != key and cand not in {o['en'] for o in q['options']}:
                    break
                cand = None
        if not cand:
            raise SystemExit('row %d: could not build a fourth option' % i)
        q['options'].append({'en': cand, 'as': cand})
        added += 1
    open(F, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=1) + '\n')
    print('added', added, 'rows now', len({len(q['options']) for q in qs}),
          'total options', sum(len(q['options']) for q in qs))


if __name__ == '__main__':
    main()
