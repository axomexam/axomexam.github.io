"""Batch 1053: Assamese options and explanations for the error-spotting bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1053')
import render
from data import CAT, CORR

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/error-spotting/'
     'question-001.json')
PRON = {'he', 'she', 'i', 'me', 'my', 'his', 'you', 'we', 'they', 'it', 'there', 'this', 'that',
        'these', 'those', 'nobody', 'who', 'what', 'when', 'where', 'why', 'how', 'both', 'him',
        'her', 'us', 'them', 'myself', 'yourself', 'himself', 'herself', 'it\'s', 'were'}
AUX = {'is', 'are', 'was', 'were', 'has', 'have', 'had', 'do', 'does', 'did', 'will', 'would',
       'can', 'could', 'must', 'may', 'might', 'should', 'shall', 'being', 'been'}
PREP = {'in', 'on', 'at', 'with', 'about', 'of', 'from', 'to', 'into', 'between', 'than', 'for',
        'by', 'until', 'unless', 'during', 'near', 'over', 'under', 'after', 'before'}
CONJ = {'and', 'but', 'so', 'because', 'although', 'if', 'that', 'or', 'yet', 'while', 'when'}
ADV = {'again', 'always', 'now', 'here', 'very', 'loudly', 'beautifully', 'sweetly', 'quickly',
       'softly', 'carefully', 'never', 'nowhere', 'nothing', 'anything', 'anywhere', 'hard'}
ART = {'a', 'the', 'an'}
RULE = {
 'agr': ('the verb must agree with its subject in number and person',
         'verb এ কৰ্তাৰ সংখ্যা আৰু পুৰুষৰ লগত মিলিব লাগে'),
 'art': ('the article must match the sound of the next word or mark the definite noun',
         'article এ পিছৰ শব্দৰ ধ্বনিৰ লগত মিলিব লাগে নাইবা নিৰ্দিষ্টতা দেখুৱাব লাগে'),
 'prep': ('each verb and adjective takes its own fixed preposition',
          'প্ৰতিটো verb আৰু adjective ৰ নিজা নিৰ্দিষ্ট preposition থাকে'),
 'tense': ('the tense must match the time shown in the sentence',
           'tense এ বাক্যৰ সময়ৰ লগত মিলিব লাগে'),
 'pron': ('the pronoun must take the case the sentence gives it, and the possessive its own form',
          'pronoun এ বাক্যত থকা case ল\u2019ব লাগে, possessive ৰ নিজা ৰূপ থাকে'),
 'adjadv': ('an adjective describes a noun while an adverb describes a verb or another adjective',
            'adjective এ noun ক বৰ্ণায়, adverb এ verb বা অন্য adjective ক'),
 'comp': ('a comparative takes -er or more, never both, and the comparative word is "than"',
          'comparative ত -er বা more ৰ এটাহে লাগে, আৰু শব্দটো "than"'),
 'quant': ('much and less go with uncountable nouns, many and fewer with countable ones',
           'much/less অগণনীয়ৰ লগত, many/fewer গণনীয়ৰ লগত'),
 'conj': ('only one connector may carry a pair of clauses',
          'দুটা clause ত এটাহে সংযোজক থাকিব পাৰে'),
 'dneg': ('one negative is enough; a second negative reverses the meaning',
          'এটা নঞৰ্থকেই যথেষ্ট, দ্বিতীয়টোৱে অৰ্থ ওলোটাই দিয়ে'),
 'modal': ('a modal takes the base verb after it, never "to"',
           'modal ৰ পিছত base verb, "to" নহয়'),
 'gerund': ('the verb after this word must be a gerund or an infinitive, as that word demands',
            'এই শব্দৰ পিছত gerund নাইবা infinitive লাগে'),
 'narr': ('a past reporting verb pulls the reported verb one step back and takes the right verb',
          'অতীত reporting verb এ reported verb ক এখোজ পিছলৈ নিয়ে'),
 'pass': ('the passive needs be with the past participle',
          'passive ত be ৰ লগত past participle লাগে'),
 'qorder': ('a question puts the auxiliary before the subject',
            'প্ৰশ্নত auxiliary subject ৰ আগত যায়'),
 'cond': ('the if-clause and the result clause must belong to the same conditional type',
          'if-clause আৰু ফলৰ clause এটে একে চৰ্তত হ\u2019ব লাগে'),
 'word': ('the sentence carries a word that adds nothing or the wrong word',
           'বাক্যত এটা অতিৰিক্ত নাইবা ভুল শব্দ আছে'),
 'spell': ('the word is misspelt',
           'শব্দটো ভুল বানানত আছে'),
 'conf': ('the word used is a different word that sounds alike',
           'ব্যৱহৃত শব্দটো একে ধ্বনিৰ আন এটা শব্দ'),
 'poss': ('a possessive needs its apostrophe in the right place',
           'possessive ত apostrophe সঠিক ঠাইত লাগে'),
}


WHY2 = {
 'agr': 'কৰ্তাৰ লগত verb নিমিলিলে বাক্যটো অশুদ্ধ হৈ পৰে',
 'art': 'article ভুল হ\u2019লে বিশেষ্যটোৰ নিৰ্দিষ্টতা নাইবা ধ্বনিৰ মিল নোহোৱা হয়',
 'prep': 'ভুল preposition লগালে verb ৰ অৰ্থটোৱেই সলনি হয়',
 'tense': 'tense নিমিলিলে কাৰ্য কেতিয়া ঘটিছিল সেই কথাই পোহৰৰ পৰা যায়',
 'pron': 'case ভুল হ\u2019লে pronoun এ কৰ্তা নে কৰ্ম সেইটো নিশ্চিত নহয়',
 'adjadv': 'adjective ৰ ঠাইত adverb নাইলেও কাৰ্য কেনেকৈ হ\u2019ল সেইটো স্পষ্ট নহয়',
 'comp': 'দুটা comparative একেলগে লগালে তুলনাটো দ্বিগুণ হৈ ভুল হয়',
 'quant': 'গণনীয় আৰু অগণনীয়ৰ শব্দ সলনি হ\u2019লে সংখ্যাটোৰ অৰ্থ ভুল হয়',
 'conj': 'সংযোগক দুটা থাকিলে clause ৰ সংযোগ দুবাৰ হৈ যায়',
 'dneg': 'নঞৰ্থক দুটা থাকিলে বাক্যটোৱে ওলোটা অৰ্থ দিয়ে',
 'modal': 'modal ৰ পিছত "to" থাকিলে ৰূপটো modal ৰ নিয়মৰ বাহিৰ হয়',
 'gerund': 'এই verb ৱে বিচৰা ৰূপটো নহ\u2019লে বাক্য অশুদ্ধ',
 'narr': 'reported ৰূপ ভুল হ\u2019লে কথাটো আন সময়ত ঘটা যেন লাগে',
 'pass': 'passive ৰ ৰূপ ভুল হ\u2019লে কৰ্তা আৰু কৰ্ম ওলোটপালট হয়',
 'qorder': 'প্ৰশ্নৰ ক্ৰম ভুল হ\u2019লে বাক্যটো প্ৰশ্নই নহয়',
 'cond': 'চৰ্ত আৰু ফলৰ কাল নিমিলিলে অৰ্থটো অসম্ভৱ হয়',
 'word': 'অতিৰিক্ত নাইবা ভুল শব্দ থাকিলে বাক্যৰ অৰ্থ দুবাৰ কোৱা হয়',
 'spell': 'বানান ভুল হ\u2019লে শব্দটো আন এটা যেন পঢ়া যায়',
 'conf': 'একে ধ্বনিৰ শব্দ লগালে বাক্যটোৰ অৰ্থ সলনি হয়',
 'poss': 'apostrophe ভুল ঠাইত থাকিলে সংখ্যা নে অধিকাৰ সেইটো নিশ্চিত নহয়',
}


def tag(word):
    w = word.lower()
    if w in ART:
        return 'article'
    if w in AUX:
        return 'সহায়ক verb'
    if w in PREP and w not in ('when',):
        return 'পদান্বয়ী অব্যয়'
    if w in CONJ:
        return 'সংযোজক'
    if w in ('nothing', 'anything', 'anywhere', 'nowhere', 'nobody', 'never'):
        return 'নঞৰ্থক শব্দ'
    if w in ADV:
        return 'ক্ৰিয়া বিশেষণ'
    if w in PRON:
        return 'সৰ্বনাম'
    return 'বাক্যাংশ'


def apply_corr(sent, key, corr):
    if corr.startswith('--drop'):
        word = corr.strip('-').replace('drop ', '')
        return re.sub(r'\s*\b' + re.escape(word) + r'\b', '', sent, count=1).replace('  ', ' ')
    if key in sent:
        idx = sent.index(key)
        before = sent[:idx].rstrip()
        first = corr.split()[0]
        if before.endswith(' ' + first):
            before = before[: -len(first) - 1]
        return (before + ' ' + corr + sent[idx + len(key):]).strip()
    return sent + ' (→ %s)' % corr


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        sent = re.search(r'"(.+)"', q['q']['en']).group(1)
        corr = CORR[i]
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], tag(o['en']))
        rule_en, rule_as = RULE[CAT[i]]
        shown = corr.strip('-').replace('drop ', '') if corr.startswith('--drop') else corr
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        fixed = apply_corr(sent, key, corr)
        q['explanation'] = {
            'en': ('In "%s" the faulty element is "%s": %s. The correct form is "%s". Every other word stands as '
                   'it is, so "%s", "%s" and "%s" cannot take the blame. Check: "%s"'
                   % (sent, key, rule_en, shown, *others, fixed)),
            'as': ('"%s" বাক্যটোত দোষী অংশ "%s": %s, কাৰণ %s. শুদ্ধ ৰূপ "%s". বাকী শব্দবোৰ ঠিকেই আছে, সেয়ে '
                   '"%s", "%s" আৰু "%s" দোষী নহয়. পৰীক্ষা: "%s"'
                   % (sent, key, rule_as, WHY2[CAT[i]], shown, *others, fixed)),
        }
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()
