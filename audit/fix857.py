"""Batch 857: decision-making bank, 70 rows.

Findings: 13 rows keyed "No, does not qualify" although the candidate met every stated condition, three rows
repeated the same age condition twice, the outcome "Cannot be decided" (a required fact simply not given) was
never the key although it was offered as an option, and 11 rows carried an untranslated first option.

The bank is rebuilt from a condition model: each row lists 2-3 conditions, states the candidate's facts, and the
decision is Yes, No (naming the failing condition) or Cannot be decided (one required fact withheld).
"""
import json
import random

P = 'data/exams/adre-grade-3/logical-reasoning/analytical-critical-reasoning/decision-making/question-001.json'
d = json.load(open(P, encoding='utf8'))

FEMALE = ['Rina', 'Nita', 'Bina', 'Sita', 'Mira', 'Puja']
MALE = ['Raja', 'Rahim', 'Anil', 'Bikash', 'Dinesh', 'Kamal']
NAME_AS = {'Rina': 'ৰিনা', 'Nita': 'নীতা', 'Bina': 'বীণা', 'Sita': 'সীতা', 'Mira': 'মীৰা', 'Puja': 'পূজা',
           'Raja': 'ৰাজা', 'Rahim': 'ৰহিম', 'Anil': 'অনিল', 'Bikash': 'বিকাশ',
           'Dinesh': 'দীনেশ', 'Kamal': 'কমল'}

COND = {
    'age18': dict(cond_en="a minimum age of 18 years", cond_as="সৰ্বনিম্ন বয়স 18 বছৰ",
                  fact_en="{n} is {v} years old.", fact_as="{n}ৰ বয়স {v} বছৰ।",
                  reason_en="No, {pr} is under 18 years", reason_as="নহয়, {p}ৰ বয়স 18 বছৰৰ কম", kind='num'),
    'age21': dict(cond_en="a minimum age of 21 years", cond_as="সৰ্বনিম্ন বয়স 21 বছৰ",
                  fact_en="{n} is {v} years old.", fact_as="{n}ৰ বয়স {v} বছৰ।",
                  reason_en="No, {pr} is under 21 years", reason_as="নহয়, {p}ৰ বয়স 21 বছৰৰ কম", kind='num'),
    'marks': dict(cond_en="at least 60 per cent marks", cond_as="অন্তত 60 শতাংশ নম্বৰ",
                  fact_en="{n} scored {v} per cent marks.", fact_as="{n}য়ে {v} শতাংশ নম্বৰ পাইছে।",
                  reason_en="No, {pr} scored below 60 per cent",
                  reason_as="নহয়, {pn}য়ে 60 শতাংশৰ তলত নম্বৰ পাইছে", kind='num'),
    'height': dict(cond_en="a height of at least 160 cm", cond_as="অন্তত 160 চে.মি. উচ্চতা",
                   fact_en="{n} is {v} cm tall.", fact_as="{n}ৰ উচ্চতা {v} চে.মি.।",
                   reason_en="No, {pr} is shorter than 160 cm",
                   reason_as="নহয়, {p}ৰ উচ্চতা 160 চে.মি.তকৈ কম", kind='num'),
    'exp': dict(cond_en="two years of work experience", cond_as="দুই বছৰৰ কৰ্ম অভিজ্ঞতা",
                fact_en="{n} has {v} years of experience.", fact_as="{n}ৰ {v} বছৰৰ অভিজ্ঞতা আছে।",
                reason_en="No, {pr} has less than two years of experience",
                reason_as="নহয়, {p}ৰ অভিজ্ঞতা দুই বছৰতকৈ কম", kind='num'),
    'licence': dict(cond_en="a valid driving licence", cond_as="বৈধ ড্ৰাইভিং অনুজ্ঞাপত্ৰ",
                    fact_en="{n} has a valid driving licence.", fact_as="{n}ৰ বৈধ ড্ৰাইভিং অনুজ্ঞাপত্ৰ আছে।",
                    neg_fact_en="{n} does not have a valid driving licence.",
                    neg_fact_as="{n}ৰ বৈধ ড্ৰাইভিং অনুজ্ঞাপত্ৰ নাই।",
                    reason_en="No, {pr} has no valid driving licence",
                    reason_as="নহয়, {p}ৰ বৈধ ড্ৰাইভিং অনুজ্ঞাপত্ৰ নাই", kind='cat'),
    'assamese': dict(cond_en="fluency in Assamese", cond_as="অসমীয়াত সাৱলীলতা",
                     fact_en="{n} is fluent in Assamese.", fact_as="{n} অসমীয়াত সাৱলীল।",
                     neg_fact_en="{n} is not fluent in Assamese.", neg_fact_as="{n} অসমীয়াত সাৱলীল নহয়।",
                     reason_en="No, {pr} is not fluent in Assamese",
                     reason_as="নহয়, {pn} অসমীয়াত সাৱলীল নহয়", kind='cat'),
    'diploma': dict(cond_en="a diploma in computer applications", cond_as="কম্পিউটাৰ এপ্লিকেশ্যনত ডিপ্লোমা",
                    fact_en="{n} has a diploma in computer applications.",
                    fact_as="{n}ৰ কম্পিউটাৰ এপ্লিকেশ্যনত ডিপ্লোমা আছে।",
                    neg_fact_en="{n} does not have a diploma in computer applications.",
                    neg_fact_as="{n}ৰ কম্পিউটাৰ এপ্লিকেশ্যনত ডিপ্লোমা নাই।",
                    reason_en="No, {pr} has no diploma in computer applications",
                    reason_as="নহয়, {p}ৰ কম্পিউটাৰ এপ্লিকেশ্যনত ডিপ্লোমা নাই", kind='cat'),
    'degree': dict(cond_en="a degree in science", cond_as="বিজ্ঞানত স্নাতক ডিগ্ৰী",
                   fact_en="{n} has a degree in science.", fact_as="{n}ৰ বিজ্ঞানত স্নাতক ডিগ্ৰী আছে।",
                   neg_fact_en="{n} does not have a degree in science.",
                   neg_fact_as="{n}ৰ বিজ্ঞানত স্নাতক ডিগ্ৰী নাই।",
                   reason_en="No, {pr} has no degree in science",
                   reason_as="নহয়, {p}ৰ বিজ্ঞানত স্নাতক ডিগ্ৰী নাই", kind='cat'),
    'citizen': dict(cond_en="Indian citizenship", cond_as="ভাৰতীয় নাগৰিকত্ব",
                    fact_en="{n} is an Indian citizen.", fact_as="{n} ভাৰতীয় নাগৰিক।",
                    neg_fact_en="{n} is not an Indian citizen.", neg_fact_as="{n} ভাৰতীয় নাগৰিক নহয়।",
                    reason_en="No, {pr} is not an Indian citizen",
                    reason_as="নহয়, {pn} ভাৰতীয় নাগৰিক নহয়", kind='cat'),
}

PASS = {'age18': [18, 19, 20], 'age21': [21, 22, 23, 24], 'marks': [60, 65, 70, 80],
        'height': [160, 162, 165, 170], 'exp': [2, 3, 5]}
FAIL = {'age18': [16, 17], 'age21': [18, 19, 20], 'marks': [50, 55, 59],
        'height': [150, 155, 159], 'exp': [0, 1]}

YES_EN, YES_AS = "Yes, the requirements are met", "হয়, চৰ্তবোৰ পূৰণ হৈছে"
CANT_EN, CANT_AS = "Cannot be decided", "নিৰ্ণয় কৰিব নোৱাৰি"

rng = random.Random(857)
outcomes = ['yes'] * 28 + ['no'] * 24 + ['cant'] * 18
rng.shuffle(outcomes)
cond_keys = list(COND)
rows = []

for i, outcome in enumerate(outcomes):
    female = i % 2 == 0
    name = (FEMALE if female else MALE)[(i // 2) % 6]
    name_as = NAME_AS[name]
    pr, p, pn = ('she', 'তাই', 'তাই') if female else ('he', 'তা', 'সি')

    conds = rng.sample(cond_keys, 2 + i % 2)
    if 'age18' in conds and 'age21' in conds:
        conds.remove('age21')
        conds.append(rng.choice([c for c in cond_keys if c not in conds and c != 'age21']))

    num_conds = [c for c in conds if COND[c]['kind'] == 'num']
    cat_conds = [c for c in conds if COND[c]['kind'] == 'cat']
    values, failing, withheld = {}, None, None

    if outcome == 'no':
        failing = num_conds[0] if num_conds and rng.random() < 0.6 else rng.choice(conds)
        for c in num_conds:
            values[c] = rng.choice(FAIL[c]) if c == failing else rng.choice(PASS[c])
    elif outcome == 'yes':
        for c in num_conds:
            values[c] = rng.choice(PASS[c])
    else:
        withheld = rng.choice(conds)
        for c in num_conds:
            if c != withheld:
                values[c] = rng.choice(PASS[c])

    facts_en, facts_as = [], []
    for c in conds:
        if c in values:
            facts_en.append(COND[c]['fact_en'].format(n=name, v=values[c]))
            facts_as.append(COND[c]['fact_as'].format(n=name_as, v=values[c]))
        elif c in cat_conds:
            if c == failing:
                facts_en.append(COND[c]['neg_fact_en'].format(n=name))
                facts_as.append(COND[c]['neg_fact_as'].format(n=name_as))
            elif c != withheld:
                facts_en.append(COND[c]['fact_en'].format(n=name))
                facts_as.append(COND[c]['fact_as'].format(n=name_as))

    order_facts = list(range(len(facts_en)))
    rng.shuffle(order_facts)
    facts_en = [facts_en[j] for j in order_facts]
    facts_as = [facts_as[j] for j in order_facts]

    stem = ("A candidate must have " + ', '.join(COND[c]['cond_en'] for c in conds) + ". "
            + ' '.join(facts_en) + " Which decision is correct?")
    stem_as = ("প্ৰাৰ্থীৰ " + ', '.join(COND[c]['cond_as'] for c in conds) + " থাকিব লাগে। "
               + ' '.join(facts_as) + " কোনটো সিদ্ধান্ত শুদ্ধ?")

    if outcome == 'yes':
        key_pair = (YES_EN, YES_AS)
        why_en = (f"{name} satisfies every requirement listed: "
                  + ', '.join(COND[c]['cond_en'] for c in conds)
                  + ". No required fact is missing, so the application has to be accepted.")
        why_as = (f"{name_as}য়ে তালিকাৰ প্ৰতিটো চৰ্ত পূৰণ কৰিছে: "
                  + ', '.join(COND[c]['cond_as'] for c in conds)
                  + "। প্ৰয়োজনীয় একো তথ্য বাকী নাই, সেয়ে আবেদন গ্ৰহণ কৰিব লাগে।")
    elif outcome == 'no':
        key_pair = (COND[failing]['reason_en'].format(pr=pr), COND[failing]['reason_as'].format(p=p, pn=pn))
        why_en = (f"{name} meets the other requirements, but fails the condition of "
                  f"{COND[failing]['cond_en']}. A single unmet condition is enough to reject the application, so "
                  f"the 'No' option naming that shortfall is correct.")
        why_as = (f"{name_as}য়ে বাকী চৰ্ত পূৰণ কৰিলেও {COND[failing]['cond_as']}ৰ চৰ্তত বিফল হৈছে। এটা চৰ্ত "
                  f"অসম্পূৰ্ণ হ'লেই আবেদন নাকচ হয়, সেয়ে সেই অভাৱ কোৱা 'নহয়' বিকল্পটোৱেই শুদ্ধ।")
    else:
        key_pair = (CANT_EN, CANT_AS)
        why_en = (f"The notice demands {COND[withheld]['cond_en']}, but the facts given never say whether {name} "
                  f"meets it. With that fact missing the application can be neither accepted nor rejected, so the "
                  f"decision cannot be settled.")
        why_as = (f"বিজ্ঞাপনে {COND[withheld]['cond_as']} দাবী কৰে, কিন্তু দিয়া তথ্যত {name_as}ৰ সেই বিষয়ে একো "
                  f"নাই। সেই তথ্য নথকাত আবেদন গ্ৰহণো কৰিব নোৱাৰি, নাকচো কৰিব নোৱাৰি, সেয়ে সিদ্ধান্ত নিৰ্ণয় কৰিব "
                  f"নোৱাৰি।")

    wrong = []
    for c in cond_keys:
        if outcome == 'no' and c == failing:
            continue
        wrong.append((COND[c]['reason_en'].format(pr=pr), COND[c]['reason_as'].format(p=p, pn=pn)))
    if outcome != 'yes':
        wrong.append((YES_EN, YES_AS))
    if outcome != 'cant':
        wrong.append((CANT_EN, CANT_AS))
    rng.shuffle(wrong)

    opts = [key_pair]
    seen = {key_pair[0]}
    for e, a in wrong:
        if e in seen:
            continue
        seen.add(e)
        opts.append((e, a))
        if len(opts) == 4:
            break
    assert len(opts) == 4, (i, opts)
    rows.append((stem, stem_as, opts, key_pair[0], why_en, why_as))

for i, (q, (stem, stem_as, opts, key, why_en, why_as)) in enumerate(zip(d, rows)):
    idx = next(j for j, (e, a) in enumerate(opts) if e == key)
    rest = [o for j, o in enumerate(opts) if j != idx]
    t = i % 4
    final = rest[:t] + [opts[idx]] + rest[t:]
    q['q'] = {'en': stem, 'as': stem_as}
    q['options'] = [{'en': e, 'as': a} for e, a in final]
    q['correct'] = t
    q['explanation'] = {
        'en': why_en + " The other three options claim an outcome the stated facts do not support.",
        'as': why_as + " বাকী তিনিটা বিকল্পই এনে ফলাফল কয় যিটো দিয়া তথ্যই সমৰ্থন নকৰে।"}

json.dump(d, open(P, 'w', encoding='utf8'), indent=2, ensure_ascii=False)
from collections import Counter
print(Counter('ABCD'[q['correct']] for q in d))
print(Counter(q['options'][q['correct']]['en'].split(',')[0] for q in d))
