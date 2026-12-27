"""Batch 1118: write the 65 rearrangement explanations from the recorded sentence and the order rule."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1118  # noqa: E402

F = verify1118.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1118/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        stem = q['q']['en']
        target, rule, target_as, rule_as = FACTS[i]
        key = q['options'][q['correct']]['en']
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        wrong_sentence = verify1118.build(stem, wrong['en'])
        en = ("The words make %r: %s. The order %s puts them that way, while %s would read %r, which is not a sentence "
              "of English. Check: %s makes %r."
              % (target, rule, key, wrong['en'], wrong_sentence, key, target))
        as_ = ("শব্দবোৰে গঠন কৰে %r (অৰ্থাৎ %s)। ক্ৰম %s এয়েই সঠিক, কাৰণ %s। %s ল'লে %r হয়, যিটো ইংৰাজী বাক্য নহয়। "
               "পৰীক্ষা: %s ৰ পৰা %r।"
               % (target, target_as, key, rule_as, wrong['en'], wrong_sentence, key, target))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            built = verify1118.build(stem, o['en'])
            if o['en'] == key:
                o['as'] = '%s — শুদ্ধ ক্ৰম' % target_as
            else:
                o['as'] = "'%s' — এই ক্ৰমত বাক্য নহয়" % built
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
