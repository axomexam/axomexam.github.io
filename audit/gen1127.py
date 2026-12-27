"""Batch 1127: build the fact table for the days, capitals and currencies bank."""
import json
import re

F = 'data/exams/assam-police/general-knowledge-current-affairs/important-days-capitals-currencies/question-001.json'
DAYS = json.load(open('audit/pp1127/days.json', encoding='utf8'))
TAILS = (' is observed on the birth anniversary of —', ' is celebrated on the birth anniversary of —',
         ' is observed on —', ' is celebrated on —', ' is celebrated in India on —')
PERSON_ROWS = (4, 74, 112)
EURO_ROWS = (205, 206, 207, 241, 242, 243, 244)


def day_name(stem):
    if stem == 'Which day is observed as World Asthma Day?':
        return 'World Asthma Day'
    for tail in TAILS:
        if stem.endswith(tail):
            return stem[:-len(tail)]
    raise SystemExit('no tail for %r' % stem)


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = {}
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != q['correct']][0]['en']
        if i < 134:
            day = day_name(q['q']['en'])
            reason_en, reason_as = DAYS[str(i)]
            fact_en = '%s %s' % (day, reason_en)
            fact_as = '%s %s' % (day, reason_as)
            if i in PERSON_ROWS:
                rej_en = '%s is a different leader, so it answers a different question' % wrong
                rej_as = '%s আন এজন নেতা, এই দিৱসে তেওঁক স্মৰণ নকৰে' % wrong
            else:
                rej_en = '%s is not the date of %s' % (wrong, day)
                rej_as = '%s এই দিৱসৰ তাৰিখ নহয়' % wrong
        else:
            cap = re.search(r'The (?:administrative )?capital of (.+?) is', q['q']['en'])
            cur = re.search(r'The currency of (.+?) is', q['q']['en'])
            if cap:
                country = cap.group(1)
                country_as = re.search(r'(.+?)ৰ (?:প্ৰশাসনিক )?ৰাজধানী কি', q['q']['as']).group(1)
                fact_en = '%s is the capital of %s' % (key, country)
                fact_as = '%s %sৰ ৰাজধানী' % (key_as, country_as)
                rej_en = '%s is not the capital of %s' % (wrong, country)
                rej_as = '%s %sৰ ৰাজধানী নহয়' % (wrong, country_as)
            elif cur:
                country = cur.group(1)
                country_as = re.search(r'(.+?)ৰ মুদ্ৰা কি', q['q']['as']).group(1)
                fact_en = '%s is the money of %s' % (key, country)
                fact_as = '%s %sৰ মুদ্ৰা' % (key_as, country_as)
                if i in EURO_ROWS:
                    rej_en = '%s was replaced by the euro in 2002' % wrong
                    rej_as = "%s 2002 ত ইউৰ'ই প্ৰতিস্থাপন কৰিছে" % wrong
                else:
                    rej_en = '%s is not the money of %s' % (wrong, country)
                    rej_as = '%s %sৰ মুদ্ৰা নহয়' % (wrong, country_as)
            else:
                raise SystemExit('no parse at row %d: %r' % (i, q['q']['en']))
        facts[str(i)] = [fact_en, fact_as, rej_en, rej_as]
    json.dump(facts, open('audit/pp1127/facts.json', 'w', encoding='utf8'), ensure_ascii=False, indent=0)
    print('rows', len(facts))
    for i in (0, 4, 78, 84, 132, 134, 143, 206, 266, 281):
        print(i, facts[str(i)][0], '||', facts[str(i)][2])


if __name__ == '__main__':
    main()
