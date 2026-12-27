"""Batch 1125: write the 210 current-affairs explanations from the fact table."""
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-knowledge-current-affairs/current-affairs/question-001.json'
FACTS = json.load(open('audit/pp1125/facts.json', encoding='utf8'))
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        fact_en, fact_as, reject_en, reject_as = FACTS[str(i)]
        key = q['options'][q['correct']]['en']
        if key.lower() not in fact_en.lower():
            bad.append((i, key, fact_en))
        fact_en = fact_en.rstrip('.')
        fact_en = fact_en[0].upper() + fact_en[1:]
        en = "Asked: %s %s. %s. Check: '%s'." % (q['q']['en'], fact_en, reject_en, key)
        as_ = "%s %s। %s। পৰীক্ষা: '%s'।" % (q['q']['as'], fact_as.rstrip('।'), reject_as, key)
        as_ = as_.translate(AS_DIGITS)
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs), 'fact/key mismatches', len(bad))
    for b in bad[:15]:
        print('  row %d key %r not named in %r' % b)


if __name__ == '__main__':
    main()
