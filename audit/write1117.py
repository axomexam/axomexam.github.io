"""Batch 1117: write the 120 one-word explanations and the Assamese gloss of all 480 options."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-english/one-word-substitution/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1117/words.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
WORDS = mod.WORDS


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        stem_en, stem_as = q['q']['en'], q['q']['as']
        key = q['options'][q['correct']]
        others = [o for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = others[i % len(others)]
        k_en, k_as = WORDS[key['en']]
        w_en, w_as = WORDS[wrong['en']]
        definition = stem_en.rstrip(' —').replace(' is called', '').strip()
        en = ("The definition in the stem is %s. The word for it is %r, whose meaning is %s. %r would mean %s, so it "
              "answers a different definition. Check: '%s' is %r."
              % (definition, key['en'], k_en, wrong['en'], w_en, definition, key['en']))
        definition_as = stem_as.rstrip(' —').replace('কি বোলা হয়', '').strip()
        as_ = ("প্ৰশ্নত দিয়া সংজ্ঞা: %s। ইয়াৰ বাবে শব্দ %r, যাৰ অৰ্থ %s। %r ৰ অৰ্থ %s, সেয়ে সি আন সংজ্ঞাৰ উত্তৰ। "
               "পৰীক্ষা: '%s' ৰ বাবে %r।"
               % (definition_as, key['en'], k_as, wrong['en'], w_as, definition_as, key['en']))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            meaning_en, meaning_as = WORDS[o['en']]
            o['as'] = '%s (%s)' % (meaning_as, meaning_en)
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
