"""Batch 1085: Assamese culture — explanations rewritten from the verified fact, plus the three stem repairs."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1085')
import render

F = 'data/exams/assam-police-si/assam-history-geography-culture/assam-culture/question-001.json'
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

REPAIRS = {
 22: ('Which saint carried Srimanta Sankardeva\'s Vaishnavite order forward and spread it after him?',
      'শ্ৰীমন্ত শংকৰদেৱৰ বৈষ্ণৱ মতবাদ কোনগৰাকী সন্তই তেওঁৰ পিছত আগবঢ়াই বিয়পাইছিল?'),
 90: ('Which literary magazine, launched in 1889, gave its name to an era of Assamese writing?',
      '1889 চনত আৰম্ভ হোৱা কোনখন আলোচনীয়ে অসমীয়া সাহিত্যৰ এটা যুগৰ নাম দিছিল?'),
 111: ('Which tribal community of Assam has its own autonomous district council in the two hill districts named after it?',
       'অসমৰ কোন জনগোষ্ঠীৰ নিজৰ নামেৰে নামকৰণ কৰা দুখন পাহাৰীয়া জিলাত নিজৰ স্বায়ত্তশাসিত জিলা পৰিষদ আছে?'),
 113: ('The sour ingredient that gives the Assamese fish curry its tang is called what?',
       'অসমীয়া মাছৰ আঞ্জাৰ টেঙা সোৱাদ দিয়া উপাদানটোক কি বোলা হয়?'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1085/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3'):
        texts.update(load(name))
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    for i, (en, as_) in REPAIRS.items():
        qs[i]['q']['en'] = en
        qs[i]['q']['as'] = as_
    for i, q in enumerate(qs):
        fact, rej, fact_as, rej_as = texts[i]
        key = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': '%s. %s. So %s is the choice that fits.' % (fact.rstrip('.'), rej.rstrip('.'), key),
            'as': ('%s। %s। সেয়ে %s শুদ্ধ পছন্দ।' % (fact_as.rstrip('।'), rej_as.rstrip('।'), key_as))
                  .translate(AS_DIGITS),
        }
    render.save(F, qs)
    print('rows', len(qs), 'texts', len(texts), 'repaired', sorted(REPAIRS))


if __name__ == '__main__':
    main()
