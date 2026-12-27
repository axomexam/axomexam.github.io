"""Batch 1056: option glosses and explanations for the sentence-improvement bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1056')
import render
from glosses import gloss
from fixes import FIXES

F = ('data/exams/assam-police-combo/general-english/usage-comprehension/sentence-improvement/'
     'question-001.json')

# The rule that decides each kind of repair, keyed by the pair the row turns on.
PAIR = {
    ('a', 'an'): 'the article is chosen by the sound that follows, and a vowel sound takes "an"',
    ('an', 'a'): 'the article is chosen by the sound that follows, and a consonant sound takes "a"',
    ('the', 'a'): 'the noun is one of many, so the indefinite article is the one that fits',
    ('no article', 'a'): 'the noun is countable and singular, so it cannot stand without an article',
    ('a', 'no article'): 'a proper name or an abstract noun takes no article at all',
    ('to', 'of'): 'the adjective has one fixed partner, and here it is "of"',
    ('of', 'to'): 'the adjective has one fixed partner, and here it is "to"',
    ('to', 'from'): 'the fixed pair is "superior to", never "superior from"',
    ('from', 'to'): 'the fixed pair takes "to" and drops "from"',
    ('than', 'to'): 'a Latin comparative such as superior or senior takes "to", not "than"',
    ('to', 'than'): 'this comparison is made with "than", not the Latin "to"',
    ('on', 'in'): '"in" marks the enclosed space, "on" the surface',
    ('in', 'on'): '"on" marks the surface the thing rests on, "in" the enclosed space',
    ('for', 'in'): 'the verb here takes "in" and not "for"',
    ('with', 'to'): 'the verb here takes "to" and not "with"',
    ('is', 'are'): 'a plural subject takes "are", not the singular "is"',
    ('are', 'is'): 'the subject is singular or uncountable, so it takes "is" and not "are"',
    ('was', 'were'): 'a plural subject needs "were" in the past',
    ('were', 'was'): 'the singular subject takes "was" in the past',
    ('do', 'does'): 'a third-person singular subject takes "does" as the helping verb',
    ('does', 'do'): 'a plural or first-person subject takes "do" as the helping verb',
    ('has', 'have'): 'the perfect tense of a plural or first-person subject is built with "have"',
    ('have', 'has'): 'a third-person singular subject builds the perfect tense with "has"',
    ('many', 'much'): 'an uncountable noun takes "much", a countable one takes "many"',
    ('much', 'many'): 'a countable plural noun takes "many", not "much"',
}
GENERIC = 'the printed fragment is the form that does not fit this sentence, and "%s" is the one that does'


def sentence_of(stem):
    m = re.search(r"Improve the sentence: '(.*)'\s*$", stem)
    return m.group(1) if m else None


def find_span(sent, wrong):
    pat = r'(?<![\w])' + re.escape(wrong) + r'(?![\w])'
    m = re.search(pat, sent, re.I)
    return (m.start(), m.end()) if m else None


def main():
    qs = json.load(open(F, encoding='utf8'))
    hard = []
    for i, q in enumerate(qs):
        for o in q['options']:
            g = gloss(o['en'])
            assert g, (i, o['en'])
            o['as'] = g
        sent = sentence_of(q['q']['en'])
        key = q['options'][q['correct']]['en']
        wrongs = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        fx = FIXES.get(i)
        if fx:
            wrong, fixed, rule_en, rule_as = fx
            other = [w for w in wrongs if w != wrong][:2]
            q['explanation'] = {
                'en': ('The printed sentence "%s" carries the wrong form "%s"; %s, so the sentence is improved '
                       'by "%s", which gives "%s". Choosing "%s" instead would leave "%s" in the same error, and '
                       '"%s" answers a different point altogether. Check: "%s".'
                       % (sent, wrong, rule_en, key, fixed, other[0], other[0],
                          other[1] if len(other) > 1 else wrongs[-1], fixed)),
                'as': ('ছপা বাক্য "%s" ত ভুল ৰূপ "%s" আছে; %s, সেয়ে "%s" দিলে বাক্যটো শুদ্ধ হয় — "%s"। "%s" ললে '
                       'একেই ভুল থাকি যায়। পৰীক্ষা: "%s"।'
                       % (sent, wrong, rule_as, key, fixed, other[0] if other else wrongs[0], fixed)),
            }
            continue
        span = wrong = None
        if key.lower() not in sent.lower():
            for w in wrongs:
                sp = find_span(sent, w)
                if sp:
                    span, wrong = sp, w
                    break
        if span:
            fixed = sent[:span[0]] + key + sent[span[1]:]
        else:
            fixed = sent
            hard.append(i)
        other = [w for w in wrongs if w != wrong][:2]
        rule = PAIR.get((wrong, key)) or PAIR.get((wrongs[0], key)) or (GENERIC % key)
        q['explanation'] = {
            'en': ('The printed sentence "%s" carries the wrong fragment "%s"; %s, so the sentence is improved '
                   'by "%s", which gives "%s". Choosing "%s" instead would leave "%s" in the same error, and "%s" '
                   'answers a different point altogether. Check: "%s".'
                   % (sent, wrong or '("%s")' % q['options'][q['correct']]['en'], rule, key, fixed,
                      other[0] if other else wrongs[0], other[0] if other else wrongs[0],
                      other[1] if len(other) > 1 else wrongs[-1], fixed)),
            'as': ('ছপা বাক্য "%s" ত ভুল অংশ "%s" আছে; %s, সেয়ে "%s" দিলে বাক্যটো শুদ্ধ হয় — "%s"। "%s" ললে একেই '
                   'ভুল থাকি যায়। পৰীক্ষা: "%s"।'
                   % (sent, wrong or key, 'ইয়াত "%s" ৰ ৰূপহে খাপ খায়' % key, key, fixed,
                      other[0] if other else wrongs[0], fixed)),
        }
    render.save(F, qs)
    short_en = [i for i, q in enumerate(qs) if len(q['explanation']['en'].split()) < 35]
    print('rows', len(qs), 'no span found', hard, 'short EN', short_en[:6])
    print(qs[0]['explanation']['en'])


if __name__ == '__main__':
    main()
