"""Batch 1127: write the 286 explanations for the days, capitals and currencies bank."""
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-knowledge-current-affairs/important-days-capitals-currencies/question-001.json'
FACTS = json.load(open('audit/pp1127/facts.json', encoding='utf8'))
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        fact_en, fact_as, reject_en, reject_as = FACTS[str(i)]
        key = q['options'][q['correct']]['en']
        if key.lower() not in fact_en.lower() and key.lower() not in reject_en.lower():
            bad.append((i, key, fact_en, reject_en))
        en = "Asked: %s %s. %s, so it answers a different question. Check: '%s'." % (
            q['q']['en'], fact_en, reject_en, key)
        as_ = "%s %s। %s, সেয়ে সেয়া আন প্ৰশ্নৰহে উত্তৰ। পৰীক্ষা: '%s'।" % (
            q['q']['as'], fact_as, reject_as, key)
        q['explanation'] = {'en': en, 'as': as_.translate(AS_DIGITS)}
    render.save(F, qs)
    print('rows', len(qs), 'key not named', len(bad))
    for b in bad:
        print('  ', b)


if __name__ == '__main__':
    main()
