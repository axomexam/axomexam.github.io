"""Batch 1128: write the 450 explanations for the history, polity and economy bank."""
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402

F = 'data/exams/assam-police/general-knowledge-current-affairs/indian-history-polity-economy/question-001.json'
FACTS = json.load(open('audit/pp1128/facts.json', encoding='utf8'))
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def main():
    qs = json.load(open(F, encoding='utf8'))
    missing = [i for i in range(len(qs)) if str(i) not in FACTS]
    if missing:
        raise SystemExit('facts missing: %s' % missing)
    for i, q in enumerate(qs):
        fact_en, fact_as = FACTS[str(i)]
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        en = "Asked: %s %s. The answer is %s, not %s. Check: '%s'." % (
            q['q']['en'], fact_en, key, wrong[0], fact_en)
        as_ = "%s %s। উত্তৰ %s, %s নহয়। পৰীক্ষা: '%s'।" % (
            q['q']['as'], fact_as, key, wrong[0], fact_as)
        q['explanation'] = {'en': en, 'as': as_.translate(AS_DIGITS)}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
