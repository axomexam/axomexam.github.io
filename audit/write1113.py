"""Batch 1113: write the 65 agreement explanations and glosses from the subject the sentence carries."""
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1113  # noqa: E402

F = verify1113.F

GLOSS = {
    'have': 'আছে (বহুবচন কৰ্তাৰ সৈতে)', 'has': 'আছে (একবচন কৰ্তাৰ সৈতে)',
    'is': 'হয় (একবচন)', 'are': 'হয় (বহুবচন)', 'was': 'আছিল (একবচন)', 'were': 'আছিল (বহুবচন)',
    'am': 'হওঁ (মই)', 'be': 'হোৱা (মূল ৰূপ)', 'had': 'আছিল / হৈছিল',
    'lead': 'লৈ যায় (বহুবচন)', 'leads': 'লৈ যায় (একবচন)', 'leading': 'লৈ যোৱা (-ing)',
    'have led': 'লৈ গৈছে (বহুবচন)',
    'has won': 'জিকিছে (একবচন)', 'have won': 'জিকিছে (বহুবচন)', 'wins': 'জিকে (একবচন)',
    'win': 'জিকে (বহুবচন)', 'winning': 'জিকা (-ing)',
    'are winning': 'জিকি আছে (বহুবচন)', 'were winning': 'জিকি আছিল (বহুবচন)',
    'know': 'জানে (বহুবচন)', 'knows': 'জানে (একবচন)', 'knowing': 'জনা (-ing)',
    'have known': 'জানিছে (বহুবচন)', 'having': 'থকা (-ing)',
}
REASON = {
    'sg': 'The subject is singular, so the verb takes its singular form',
    'sg1': 'The subject is the first person singular "I", so the verb is "am"',
    'pl': 'The subject is plural, so the verb takes its plural form',
}
REASON_AS = {
    'sg': 'কৰ্তা একবচন, সেয়ে ক্ৰিয়াই একবচন ৰূপ লয়',
    'sg1': 'কৰ্তা প্ৰথম পুৰুষ একবচন "I", সেয়ে ক্ৰিয়া "am" হয়',
    'pl': 'কৰ্তা বহুবচন, সেয়ে ক্ৰিয়াই বহুবচন ৰূপ লয়',
}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        stem = verify1113.body(q)
        want = verify1113.decide(stem)
        key = q['options'][q['correct']]['en']
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        other = others[i % len(others)]
        filled = stem.replace('___', key)
        wrong = stem.replace('___', other)
        key_name, rule_en, rule_as = verify1113.rule_of(stem)
        subject = verify1113.subject_part(stem)
        if len(subject.split()) < 2:
            subject = (subject + ' ' + ' '.join(stem.split('___')[1].split()[:2])).strip()
        en = ("In %r the subject is settled by one rule: %s. So the verb here is %r, and %r would give %r, which that "
              "rule rules out. Check: %r." % (subject, rule_en, key, other, wrong, filled))
        as_ = ("%r ত কৰ্তা এটা নিয়মে নিৰ্ণয় কৰে: %s। সেয়ে ইয়াত ক্ৰিয়া %r, আৰু %r দিলে %r হয়, যিটো সেই নিয়মে "
               "অগ্ৰাহ্য। পৰীক্ষা: %r।" % (subject, rule_as, key, other, wrong, filled))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], GLOSS.get(o['en'], 'ইংৰাজী ক্ৰিয়া ৰূপ'))
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
