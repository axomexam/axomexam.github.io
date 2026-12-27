"""Batch 1107: write the 70 error-detection explanations from the per-row rule."""
import importlib.util
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-english/error-detection/question-001.json'
AS_DIGITS = str.maketrans('0123456789', '০১২৩৪৫৬৭৮৯')


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1107/%s.py' % name)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def fixed_of(f):
    if f.get('fixed'):
        return f['fixed']
    if f['right'] == '':
        out = re.sub(r'\s+%s\b' % re.escape(f['wrong']), '', f['sent'], count=1)
        return re.sub(r'\s+', ' ', out).replace(' .', '.')
    return f['sent'].replace(f['wrong'], f['right'], 1)


def main():
    facts = load('facts').ROWS
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        f = facts[i]
        fixed = fixed_of(f)
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        other = others[i % len(others)]
        en = ('%s. Choosing %r would leave %r standing in the sentence, so that reading cannot be accepted. '
              'Check: %r.'
              % (f['rule_en'].rstrip('.'), other, f['wrong'], fixed))
        as_ = ('%s। %r বাছনি কৰিলে %r তেনেকৈয়ে ৰৈ যায়, সেয়ে সেই পাঠ শুদ্ধ নহয়। পৰীক্ষা: %r।'
               % (f['rule_as'].rstrip('।'), other, f['wrong'], fixed))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
