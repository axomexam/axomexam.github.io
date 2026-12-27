"""Batch 1088: time, speed and distance — the working, the near miss and the check, recomputed for all 23 rows."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1088')
import render

F = 'data/exams/assam-police-si/elementary-mathematics/time-speed-distance/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def load():
    spec = importlib.util.spec_from_file_location('texts', 'audit/pp1088/texts.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = load()
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    for i, q in enumerate(qs):
        work, rej, check, work_as, rej_as, check_as = texts[i]
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': '%s. %s. Check: %s. So %s is the choice that fits.' % (
                work.rstrip('.'), rej.rstrip('.'), check.rstrip('.'), key),
            'as': ('%s। %s। পৰীক্ষা: %s। সেয়ে %s শুদ্ধ পছন্দ।' % (
                work_as.rstrip('।'), rej_as.rstrip('।'), check_as.rstrip('।'), key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
