"""Batch 1087: Assam history — explanations from the verified facts, plus the one stem repair."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1087')
import render

F = 'data/exams/assam-police-si/assam-history-geography-culture/assam-history/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

EXTRA = {
 55: ('Sutanphaa is the Tai name of Rajeswar Singha and Sukhrungphaa that of Rudra Singha',
      'চুতানফা ৰাজেশ্বৰ সিংহৰ আৰু সুখ্ৰুংফা ৰুদ্ৰ সিংহৰ তাই নাম'),
 93: ('The Mughal retreat that year ended their hold on Guwahati for good',
      'সেই বছৰৰ মোগল প্ৰত্যাৱৰ্তনে গুৱাহাটীত তেওঁলোকৰ দখল চিৰদিনৰ বাবে শেষ কৰে'),
 123: ('The rising began at the Moamoria satras of Upper Assam and spread across the valley',
      'বিদ্ৰোহ ওপৰ অসমৰ মোৱামৰীয়া সত্ৰত আৰম্ভ হৈ উপত্যকাজুৰি বিয়পি পৰিছিল'),
 126: ('That first incursion was followed by heavier invasions in the 1820s',
      'সেই প্ৰথম আক্ৰমণৰ পিছত 1820 ৰ দশকত আৰু বেছি ভয়ংকৰ আক্ৰমণ হয়'),
 138: ('It carried tea and coal from the gardens of Upper Assam to the Brahmaputra ghats',
      'ইয়ে ওপৰ অসমৰ বাগিচাৰ চাহ আৰু কয়লা ব্ৰহ্মপুত্ৰৰ ঘাটলৈ কঢ়িয়াইছিল'),
 146: ('It grew out of the Cotton College School and became a college of the province',
      'ই কটন কলেজ স্কুলৰ পৰা গঢ় লৈ প্ৰদেশৰ কলেজ হয়'),
 149: ('The state capital moved from Shillong to Dispur after Meghalaya was carved out',
      'মেঘালয় গঠন হোৱাৰ পিছত ৰাজ্যৰ ৰাজধানী শ্বিলঙৰ পৰা দিছপুৰলৈ আহে'),
 168: ('The peasants rose against a new income and house tax imposed by the British',
      'ব্ৰিটিছে আৰোপ কৰা নতুন আয় আৰু ঘৰ কৰৰ বিৰুদ্ধে কৃষকসকলে বিদ্ৰোহ কৰিছিল'),
 170: ('The police firing there killed many peasants and became a symbol of rural protest',
      'তাত পুলিচৰ গুলিত বহু কৃষক নিহত হয় আৰু ই গ্ৰাম্য প্ৰতিবাদৰ প্ৰতীক হয়'),
 174: ('It was the first political organisation of the province and later joined the Congress',
      'ই প্ৰদেশৰ প্ৰথম ৰাজনৈতিক সংস্থা আছিল আৰু পিছত কংগ্ৰেছত যোগ দিয়ে'),
 183: ('He was hanged at Jorhat for a derailment he was never shown to have ordered',
      'তেওঁৰ নিৰ্দেশ নাছিল বুলি প্ৰমাণিত নোহোৱাকৈয়ে যোৰহাটত তেওঁক ফাঁসি দিয়া হয়'),
}

REPAIRS = {
 121: ("Which kingdom's rulers took Vaishnava titles such as Narayan under the influence of Sankardeva's movement?",
       'শংকৰদেৱৰ আন্দোলনৰ প্ৰভাৱত কোনখন ৰাজ্যৰ ৰজাই নাৰায়ণৰ দৰে বৈষ্ণৱ উপাধি লৈছিল?'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1087/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3', 'texts4', 'texts5'):
        texts.update(load(name))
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
        if i in EXTRA:
            en += ' %s.' % EXTRA[i][0].rstrip('.')
            as_ += ' %s।' % EXTRA[i][1].rstrip('।')
        q['explanation'] = {
            'en': '%s So %s is the choice that fits.' % (en, key),
            'as': ('%s সেয়ে %s শুদ্ধ পছন্দ।' % (as_, key_as)).translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs), 'texts', len(texts), 'repaired', done)


if __name__ == '__main__':
    main()
