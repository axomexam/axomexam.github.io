"""Batch 1303, word formation and roots: one fact tuple per row.

The file is built from paired rows: a root, prefix or suffix row gives its meaning and the
next row asks which word carries it. The generator reads the batch baseline so that each
explanation names the affix of its own row, its own meaning and its own wrong choices.
"""
import json
import re

BASE = '/tmp/b1303.json'
QS = json.load(open(BASE, encoding='utf8'))
ROWS = {}

ROOT_MEAN = re.compile(r"What does the (root|prefix|suffix) '([^']+)' mean\?")
ROOT_WORD = re.compile(r"Which word (?:contains the root|uses the (?:prefix|suffix)) '([^']+)'\?")


def wrongs(q):
    return [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]


def key(q):
    return q['options'][q['correct']]['en']


ROWS[0] = ('Happy, joyful and elated all express joy, while gloomy expresses sadness, so gloomy is the odd word.',
 'happy, joyful আৰু elated এ আনন্দ বুজায়, আনহাতে gloomy এ বিষণ্ণতা, সেয়ে gloomy বেলেগ শব্দ।',
 'Happy, joyful and elated belong to the same group of feeling, so none of them stands apart from the other three.',
 'Happy, joyful আৰু elated একে ভাৱৰ দলৰ, সেয়ে এটাও বেলেগ নহয়।')
ROWS[1] = ('UNO stands for United Nations Organization, the world body of member states.',
 'UNO ৰ পূৰ্ণ ৰূপ United Nations Organization, সদস্য ৰাষ্ট্ৰৰ বিশ্ব সংস্থা।',
 'Universal Nations Organization, Union of Nations Organization and United National Organization each change one word of the full form.',
 'Universal Nations Organization, Union of Nations Organization আৰু United National Organization ত এটা শব্দ সলনি হৈছে।')
ROWS[2] = ('Danger is the noun and dangerous is the adjective formed by adding the suffix ous.',
 'danger বিশেষ্য আৰু ous প্ৰত্যয় যোগেৰে গঠিত বিশেষণ dangerous।',
 'Dangerously is the adverb, danger is the noun itself and endangered means threatened with extinction.',
 'Dangerously ক্ৰিয়া-বিশেষণ, danger বিশেষ্য নিজেই আৰু endangered মানে বিলুপ্তিৰ ভাবুকি।')

for i, q in enumerate(QS):
    if i < 3:
        continue
    m_mean, m_word = ROOT_MEAN.search(q['q']['en']), ROOT_WORD.search(q['q']['en'])
    w = wrongs(q)
    w1, w2, w3 = (w + ['', '', ''])[:3]
    if m_mean:
        kind, affix = m_mean.group(1), m_mean.group(2)
        meaning = key(q)
        example = key(QS[i + 1]) if i + 1 < len(QS) else ''
        label = {'root': ('The root', 'মূল'), 'prefix': ('The prefix', 'উপসৰ্গ'),
                 'suffix': ('The suffix', 'প্ৰত্যয়')}[kind]
        ROWS[i] = (
            f"{label[0]} '{affix}' means {meaning}, the sense it carries in a word such as {example}. "
            f"Choosing {w1}, {w2} or {w3} would attach the sense of a different affix to '{affix}', "
            f"and none of those is what '{affix}' adds to a word. Check: {label[0]} '{affix}' means {meaning}.",
            f"'{affix}' {label[1]}ৰ অৰ্থ {meaning}, যি {example} আদি শব্দত পোৱা যায়। "
            f"{w1}, {w2} বা {w3} বাছিলে অন্য এটা {label[1]}ৰ অৰ্থ '{affix}' ৰ লগত লগা হয়, "
            f"আৰু সেয়া '{affix}' য়ে শব্দত যোগ কৰা অৰ্থ নহয়। পৰীক্ষা: '{affix}' {label[1]}ৰ অৰ্থ {meaning}।",
            f"None of {w1}, {w2} and {w3} carries the sense of '{affix}', so each of them would give the row a different affix.",
            f"{w1}, {w2} আৰু {w3} ৰ এটাও '{affix}' ৰ অৰ্থ নিদিয়ে, সেয়ে প্ৰতিটোৱে বেলেগ {label[1]} বুজায়।",
        )
    elif m_word:
        affix = m_word.group(1)
        word = key(q)
        meaning = key(QS[i - 1]) if i else ''
        label = ('root', 'মূল')
        for k, (en, as_) in (('root', ('root', 'মূল')), ('prefix', ('prefix', 'উপসৰ্গ')),
                             ('suffix', ('suffix', 'প্ৰত্যয়'))):
            if k in QS[i - 1]['q']['en']:
                label = (en, as_)
        ROWS[i] = (
            f"The word {word} is built on the {label[0]} '{affix}', which means {meaning}, so {word} is the one that carries it. "
            f"{w1}, {w2} and {w3} are built on other {label[0]}s and carry no '{affix}', so none of them answers the question. "
            f"Check: {word} contains the {label[0]} '{affix}'.",
            f"{word} শব্দটো '{affix}' {label[1]}ৰ ওপৰত গঢ় লৈছে, যাৰ অৰ্থ {meaning}, সেয়ে ইয়াতেই সেই {label[1]} আছে। "
            f"{w1}, {w2} আৰু {w3} অন্য {label[1]}ৰ, সেয়ে সিহঁতত '{affix}' নাই আৰু প্ৰশ্নৰ উত্তৰ নহয়। "
            f"পৰীক্ষা: {word} ত '{affix}' {label[1]} আছে।",
            f"The three other words would answer a row about a different {label[0]}, since none of them contains '{affix}'.",
            f"বাকী তিনি শব্দই অন্য {label[1]}ৰ প্ৰশ্নৰহে উত্তৰ হব, কাৰণ সিহঁতত '{affix}' নাই।",
        )
