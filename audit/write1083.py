"""Batch 1083: world physical geography — every explanation states the fact and the near miss in both languages."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1083')
import render

F = 'data/exams/assam-police-combo/world-geography/world-physical-geography/question-001.json'


def load(name):
    spec = importlib.util.spec_from_file_location(name, 'audit/pp1083/%s.py' % name)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.TEXTS


def repair_143(q):
    """Row 85 keys Marajo as the largest river island, so row 143 must not claim the world record for Majuli."""
    old = 'The world\'s largest river island, Majuli, is located in India in the state of:'
    new = ('Majuli, the largest freshwater river island in the world, is located in India in the state of:')
    if q['q']['en'] == old:
        q['q']['en'] = new
        q['q']['as'] = ('মাজুলি, পৃথিৱীৰ আটাইতকৈ ডাঙৰ মিঠা পানীৰ নদী দ্বীপ, ভাৰতৰ কোন ৰাজ্যত অৱস্থিত?')


AS_DIGITS = str.maketrans('০১২৩৪৫৬৭৮৯', '0123456789')


def repair_144(q):
    """Wikipedia calls Huangguoshu the largest waterfall in China and one of the largest in Asia."""
    old = 'The largest waterfall in Asia is:'
    if q['q']['en'] == old:
        q['q']['en'] = 'The largest waterfall of China, often counted among the largest in Asia, is:'
        q['q']['as'] = 'চীনৰ আটাইতকৈ ডাঙৰ জলপ্ৰপাত, যাক প্ৰায়ে এছিয়াৰ ভিতৰত আটাইতকৈ ডাঙৰবোৰৰ এটা বুলি গণ্য কৰা হয়, সেয়া হৈছে:'


def main():
    qs = json.load(open(F, encoding='utf8'))
    texts = {}
    for name in ('texts', 'texts2', 'texts3'):
        texts.update(load(name))
    assert sorted(texts) == list(range(len(qs))), (len(texts), len(qs))
    repair_143(qs[143])
    repair_144(qs[144])
    for i, q in enumerate(qs):
        fact, rej, fact_as, rej_as = texts[i]
        fact, rej = fact.rstrip('.'), rej.rstrip('.')
        fact_as, rej_as = fact_as.rstrip('।').translate(AS_DIGITS), rej_as.rstrip('।').translate(AS_DIGITS)
        key_en = q['options'][q['correct']]['en']
        key_as = q['options'][q['correct']]['as']
        q['explanation'] = {
            'en': '%s. %s. So %s is the choice that fits.' % (fact, rej, key_en),
            'as': '%s। %s। সেয়ে %s শুদ্ধ পছন্দ।' % (fact_as, rej_as, key_as),
        }
    render.save(F, qs)
    print('rows', len(qs), 'texts', len(texts))


if __name__ == '__main__':
    main()
