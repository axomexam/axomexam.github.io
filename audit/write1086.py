"""Batch 1086: Assam geography — explanations from the verified facts, plus the four stem repairs."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1086')
import render

F = 'data/exams/assam-police-si/assam-history-geography-culture/assam-geography/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

REPAIRS = {
 27: ('Which river gives its name to the valley system of southern Assam?',
      'দক্ষিণ অসমৰ উপত্যকা প্ৰণালীক কোনখন নদীয়ে নিজৰ নাম দিছে?'),
 56: ('The national park in western Assam on the Bhutan border lies on the bank of which river?',
      'ভূটান সীমাৰ পশ্চিম অসমৰ ৰাষ্ট্ৰীয় উদ্যানখন কোনখন নদীৰ পাৰত?'),
 134: ('Which district of central Assam has its headquarters at the town of the same name on the Kolong?',
       'মধ্য অসমৰ কোনখন জিলাৰ সদৰ কলং নদীৰ পাৰৰ একে নামৰ চহৰত?'),
 145: ('Which town, on the Dhansiri, is the headquarters of the district that shares its name?',
       'ধনশিৰিৰ পাৰৰ কোনখন চহৰ নিজৰ নামৰে জিলাৰ সদৰ?'),
 154: ('Which island in the Brahmaputra is regarded as the largest freshwater river island in the world?',
       'ব্ৰহ্মপুত্ৰৰ কোনখন দ্বীপক পৃথিৱীৰ আটাইতকৈ ডাঙৰ মিঠা পানীৰ নদী দ্বীপ বুলি গণ্য কৰা হয়?'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1086/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def load_extra():
    spec = importlib.util.spec_from_file_location('extra', 'audit/pp1086/extra.py')
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.EXTRA


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3', 'texts4'):
        texts.update(load(name))
    extra = load_extra()
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    done = []
    for i, (en, as_) in REPAIRS.items():
        if qs[i]['q']['en'] != en:
            qs[i]['q']['en'] = en
            qs[i]['q']['as'] = as_
            done.append(i)
    for i, q in enumerate(qs):
        fact, rej, fact_as, rej_as = texts[i]
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        en = '%s. %s.' % (fact.rstrip('.'), rej.rstrip('.'))
        as_ = '%s। %s।' % (fact_as.rstrip('।'), rej_as.rstrip('।'))
        if i in extra:
            en += ' %s.' % extra[i][0].rstrip('.')
            as_ += ' %s।' % extra[i][1].rstrip('।')
        q['explanation'] = {
            'en': '%s So %s is the choice that fits.' % (en, key),
            'as': ('%s সেয়ে %s শুদ্ধ পছন্দ।' % (as_, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs), 'texts', len(texts), 'repaired', done)


if __name__ == '__main__':
    main()
