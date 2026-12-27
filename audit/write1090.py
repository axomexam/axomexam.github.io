"""Batch 1090: general science and technology — 200 explanations, and five option lists given Assamese text."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1090')
import render

F = ('data/exams/assam-police-si/general-knowledge-science-current-affairs/'
     'general-science-technology/question-001.json')
AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')

OPTIONS_AS = {
 114: ['হাইড্ৰ’ক্ল’ৰিক এচিড (HCl)', 'ছালফিউৰিক এচিড (H2SO4)', 'নাইট্ৰিক এচিড (HNO3)',
       'মেগনেছিয়াম হাইড্ৰ’ক্সাইড (Mg(OH)2)'],
 152: ['ভুল সংকেত CCl3', 'ক্ল’ৰ’ফৰ্ম (CHCl3)', 'কাৰ্বন টেট্ৰাক্ল’ৰাইড (CCl4)', 'ভুল সংকেত CCl'],
 153: ['কাৰ্বন মন’ক্সাইড (CO)', 'কাৰ্বন ডাইঅক্সাইড (CO2)', 'ভুল সংকেত C2O', 'নাইট্ৰ’জেন ডাইঅক্সাইড (NO2)'],
 159: ['ভুল সংকেত MgCl', 'ভুল সংকেত Mg2Cl', 'মেগনেছিয়াম ক্ল’ৰাইড (MgCl2)', 'ভুল সংকেত Mg2Cl2'],
 160: ['ভুল সংকেত AlO', 'এলুমিনিয়াম অক্সাইড (Al2O3)', 'ভুল সংকেত Al3O2', 'ভুল সংকেত AlO3'],
}


EXTRA = {
 14: ('Only plants, bacteria and fungi build a cell wall',
      'কেৱল উদ্ভিদ, বেক্টেৰিয়া আৰু ভেঁকুৰেহে কোষকোষ্ঠ গঢ়ে'),
 23: ('The heart muscle works without rest and is not under our will',
      'হৃদপেশীয়ে বিশ্ৰাম নোলোৱাকৈ কাম কৰে আৰু আমাৰ ইচ্ছাধীন নহয়'),
 33: ('A resting heart moves about five litres of blood in a minute',
      'বিশ্ৰামত হৃদযন্ত্ৰই মিনিটত প্ৰায় পাঁচ লিটাৰ তেজ চলাচল কৰায়'),
 40: ('Enamel cannot grow back once it is worn away',
      'এবাৰ ক্ষয় হ’লে ইনামেল আকৌ নগজে'),
 42: ('The first seven pairs are true ribs and the last five are false ribs',
      'প্ৰথম সাত যোৰ প্ৰকৃত ৰিব আৰু শেষৰ পাঁচ যোৰ অপ্রকৃত ৰিব'),
 47: ('Smell and taste work together while we eat',
      'খোৱাৰ সময়ত ঘ্ৰাণ আৰু স্বাদ একেলগে কাম কৰে'),
 48: ('Twelve pairs leave the brain and thirty-one pairs leave the spinal cord',
      'বাৰ যোৰ মগজুৰ পৰা আৰু একত্ৰিশ যোৰ মেৰুদণ্ডৰ পৰা ওলায়'),
 54: ('The skull has eight cranial bones and fourteen facial bones',
      'কৰোটিৰ আঠখন কৰ’টিক আৰু চৈধ্য খন মুখৰ হাড়'),
 59: ('Iron gives haemoglobin its colour and lets it carry oxygen',
      'লোৱে হিম’গ্ল’বিনক ৰং দিয়ে আৰু অক্সিজেন কঢ়িয়াব দিয়ে'),
 63: ('Its lack causes scurvy, with bleeding gums and slow healing',
      'ইয়াৰ অভাৱত স্কাৰ্ভি হয়, মাৰিৰ পৰা তেজ ওলায় আৰু ঘা লাহে শুকায়'),
 64: ('Its lack causes night blindness and dry eyes',
      'ইয়াৰ অভাৱত ৰাতি নেদেখা আৰু চকু শুকান হয়'),
 65: ('It is needed in early pregnancy to prevent birth defects',
      'গৰ্ভাৱস্থাৰ আৰম্ভণিত জন্ম-ত্ৰুটি ৰোধ কৰিবলৈ ই লাগে'),
 68: ('Green leafy vegetables and gut bacteria supply it',
      'পাচলিৰ সেউজীয়া পাত আৰু অন্ত্ৰৰ বেক্টেৰিয়াই ইয়াক যোগায়'),
 76: ('Cholera spreads through contaminated water and food',
      'কলিৰা দূষিত পানী আৰু খাদ্যৰ মাজেৰে বিয়পে'),
 81: ('Jaggery, dates and liver also carry a good deal of iron',
      'গুড়, খেজুৰ আৰু যকৃততো যথেষ্ট লো থাকে'),
 84: ('The sepals and petals protect it while the stamens and pistil do the work',
      'বৃতি আৰু দলমণ্ডলে ইয়াক ৰক্ষা কৰে আৰু পুংকেশৰ-গৰ্ভকেশৰে কাম কৰে'),
 88: ('The fruit protects the seeds and helps them spread',
      'ফলে বীজ ৰক্ষা কৰে আৰু বিয়পিবলৈ সহায় কৰে'),
 89: ('The seed holds the embryo and the stored food',
      'বীজত ভ্ৰূণ আৰু সাঁচি ৰখা খাদ্য থাকে'),
 92: ('The zygote formed then divides into the embryo',
      'হোৱা জাইগ’ট পিছত ভাগ হৈ ভ্ৰূণ হয়'),
 97: ('Ferns have fronds with spore cases on the underside',
      'ফাৰ্ণৰ পাতেৰে তলত ৰেণু-থলি থাকে'),
 111: ('It is a pale blue liquid used as a disinfectant',
      'ই পাতল নীলা জুলীয়া, নিৰ্মূলকাৰী হিচাপে ব্যৱহাৰ হয়'),
 163: ('The shells are named K, L, M and N from the centre outwards',
      'কক্ষবোৰ কেন্দ্ৰৰ পৰা বাহিৰলৈ K, L, M আৰু N নামেৰে নামাকৰণ কৰা হয়'),
 186: ('Tannins give tea its colour and a slightly bitter taste',
      'টেনিনে চাহক ৰং আৰু অলপ তিতা সোৱাদ দিয়ে'),
}


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1090/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3', 'texts4'):
        texts.update(load(name))
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    fixed = []
    for i, opts in OPTIONS_AS.items():
        assert len(opts) == len(qs[i]['options']), (i, len(opts))
        for o, as_ in zip(qs[i]['options'], opts):
            if o['as'] != as_:
                o['as'] = as_
        fixed.append(i)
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
    print('rows', len(qs), 'options translated', fixed)


if __name__ == '__main__':
    main()
