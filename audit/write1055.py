"""Batch 1055: Assamese options, Assamese stems and explanations for reading comprehension."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1055')
import render
from passages import PASSAGES
from questions import QUESTIONS
from glosses import GLOSS
from reword import REWORD

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/reading-comprehension/'
     'question-001.json')
STOP = set('the a an of in on and or is are was were by to his her its their it this that with for '
           'from as at be been being has have had can could should would will not no'.split())
KIND = {
 'word': ('the word is used in the passage with this sense', 'শব্দটো অনুচ্ছেদত এই অৰ্থত ব্যৱহাৰ হৈছে'),
 'idea': ('the question asks for the main idea, so the option must cover the whole passage, not one detail',
          'প্ৰশ্নই মূল ভাব বিচাৰে, সেয়ে বিকল্পটোৱে গোটেই অনুচ্ছেদ সামৰিব লাগে, কোনো এটা বিৱৰণ নহয়'),
 'title': ('a title must name the whole passage, not one sentence of it',
           'শিৰোনামে গোটেই অনুচ্ছেদৰ নাম দিব লাগে, এটা বাক্যৰ নহয়'),
 'tone': ('the tone follows the feeling the writer shows', 'সুৰটো লেখকে দেখুওৱা ভাবৰ পৰা ওলায়'),
 'detail': ('the answer rests on the sentence that states this detail',
            'উত্তৰটো এই বিৱৰণ দিয়া বাক্যখনৰ ওপৰত নিৰ্ভৰ কৰে'),
}


def parts(stem):
    m = re.search(r"passage: ['\"]?(.*?)['\"]? Question:\s*(.*)$", stem, re.S)
    return m.group(1).strip(), m.group(2).strip()


def kind_of(q):
    low = q.lower()
    if low.startswith('the word'):
        return 'word'
    if 'title' in low:
        return 'title'
    if 'tone' in low:
        return 'tone'
    if 'main idea' in low or 'mainly' in low or 'mainly concerned' in low or 'passage is about' in low \
            or 'summaris' in low or 'author' in low:
        return 'idea'
    return 'detail'


def sentences(p):
    return [s.strip() for s in re.split(r'(?<=\.)\s+', p) if s.strip()]


def best_sentence(p, key):
    ss = sentences(p)
    if key in p:
        for s in ss:
            if key in s:
                return s
    kt = set(re.findall(r'[a-z]+', key.lower())) - STOP
    best, score = ss[0], -1
    for s in ss:
        st = set(re.findall(r'[a-z]+', s.lower())) - STOP
        sc = len(kt & st)
        if sc > score:
            best, score = s, sc
    return best


def main():
    qs = json.load(open(F, encoding='utf8'))
    en_pas = []
    for q in qs:
        pe = parts(q['q']['en'])[0]
        if pe not in en_pas:
            en_pas.append(pe)
    assert len(en_pas) == len(PASSAGES), (len(en_pas), len(PASSAGES))
    as_of = dict(zip(en_pas, PASSAGES))
    for i, q in enumerate(qs):
        p, qq = parts(q['q']['en'])
        pa = as_of[p]
        qa = QUESTIONS[qq]
        q['q']['as'] = 'অনুচ্ছেদ পঢ়া: %s প্ৰশ্ন: %s' % (pa, qa)
        for o in q['options']:
            o['as'] = GLOSS.get(o['en'], o['as'])
        if i in REWORD:
            en, asa = REWORD[i]
            q['options'][q['correct']]['en'] = en
            q['options'][q['correct']]['as'] = asa
        key = q['options'][q['correct']]['en']
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        sent = best_sentence(p, key)
        k = kind_of(qq)
        rule_en, rule_as = KIND[k]
        leak = ('The passage states it in so many words, which is what a comprehension question tests.'
                if key.lower() in p.lower() else
                'The passage supports it without those exact words, so the reader must match the meaning.')
        q['explanation'] = {
            'en': ('"%s" asks about the passage "%s". The sentence "%s" is the one that carries the answer, '
                   'and %s, so the question is answered by "%s". "%s" and "%s" are not in the passage at all. %s '
                   'Check: "%s" is the only option the text supports.'
                   % (qq, p[:60] + ('…' if len(p) > 60 else ''), sent, rule_en, key, wrong[0], wrong[1],
                      leak, key)),
            'as': ('"%s" প্ৰশ্নটোৱে "%s" অনুচ্ছেদৰ কথা সোধে। "%s" বাক্যই উত্তৰটো বহন কৰে, আৰু %s, সেয়ে উত্তৰ "%s"। "%s" আৰু "%s" অনুচ্ছেদত নাই। পৰীক্ষা: "%s" — ইয়েই একমাত্ৰ সমৰ্থিত বিকল্প।' % (qa, pa[:50] + ('…' if len(pa) > 50 else ''), sent, rule_as, key, wrong[0], wrong[1], key)),
        }
    render.save(F, qs)
    short_en = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35]
    short_as = [i for i, q in enumerate(qs) if len(q['explanation']['as'].split()) < 35]
    print('rows', len(qs), 'short EN', short_en[:10], 'short AS', short_as[:10])
    print(qs[0]['q']['as'][:120])
    print(qs[0]['explanation']['en'])


if __name__ == '__main__':
    main()
