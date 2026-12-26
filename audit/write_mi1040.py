"""Batch 1040: rewrite every explanation in the modern India bank from its stem."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/indian-history-polity/'
     'modern-india/question-001.json')

STEM_FIX = {
    3: "Which province was created in the north-west as a buffer against Afghanistan?",
    6: "How did the Congress mark its protest when the Second World War broke out in 1939?",
    10: "Which revolutionary party was founded in 1924 by Sachindra Nath Sanyal and others?",
    29: "Which Congress session of 1931 adopted the resolution on fundamental rights?",
    49: "Which organisation did Shyamji Krishna Varma set up in London in 1905 to spread Indian nationalist ideas?",
    56: "What administrative policy did the British adopt after the Revolt of 1857 to prevent another joint uprising?",
    63: "Which issue lay behind Mangal Pandey's outbreak at Barrackpore in March 1857?",
    84: "What did Gandhi do as a mark of mourning after the Jallianwala Bagh massacre?",
    102: "What did the Government of India Act 1935 do about separate electorates?",
    118: ("Which Indian painting style, Mughal-derived and provincial, absorbed European influence to "
          "become 'Company painting'?"),
    122: "Which party was founded at Kanpur in 1925 by a group of Indian communists?",
    126: ("Which state was annexed by Lord Dalhousie in 1848 when its ruler died without a natural heir?"),
    154: "Which Mughal emperor's sons were shot by Hodson after the fall of Delhi in 1857?",
    158: "Which Mughal emperor was tried by a military commission in 1858 and exiled to Rangoon?",
    183: "Which veteran Congress leader is called the Grand Old Man of India?",
    193: "In which year did the Congress hold the Calcutta session that preceded the Surat split?",
    198: "Who presided over the Congress session at Lucknow in 1936?",
    222: "Which body was boycotted by the Congress under the slogan 'Simon go back'?",
    225: ("Which mission offered dominion status after the war and was rejected by both the Congress "
          "and the League?"),
    230: ("Which plan of 1946 provided that a constituent assembly would draft the constitution while "
          "an interim government ran the country?"),
    246: "Which governor general's resolution of 1835 made English the medium of higher education in India?",
    264: "Which movement's programme included the surrender of titles and the boycott of councils?",
    277: "Which Act of 1892 gave the legislative councils the right to discuss the budget?",
    279: "Which Act of 1909 brought elected Indians into the Imperial Legislative Council?",
    287: "Which governor general is remembered for the abolition of sati and for his social reforms?",
    288: ("Which leader was interned by the British in 1917 for her nationalist writings during the "
          "Home Rule agitation?"),
    296: "Which reformer's Central Hindu College later became the nucleus of the Banaras Hindu University?",
    297: "Which reformer published the journal 'Sambad Kaumudi'?",
    299: "Which woman was the first Indian woman to preside over the Indian National Congress?",
    300: "Who founded the Theosophical Society in 1875 along with Henry Steel Olcott?",
    309: "Who founded the Naujawan Bharat Sabha in 1926?",
}

OPT_FIX = {
    12: {1: ('The introduction of dyarchy at the centre', 'কেন্দ্ৰত দ্বৈতশাসনৰ প্ৰৱৰ্তন')},
    37: {2: ('A bicameral legislature with two houses at the centre',
             'কেন্দ্ৰত দুটা সদনযুক্ত দ্বিসদনী বিধানসভা')},
    49: {0: ('The Indian Home Rule Society', 'ভাৰতীয় স্বৰাজ সংঘ')},
    102: {0: ('It extended separate electorates to Sikhs, Indian Christians, Anglo-Indians and Europeans',
              'ই শিখ, ভাৰতীয় খ্ৰীষ্টান, আংগ্লো-ইণ্ডিয়ান আৰু ইউৰোপীয়ানলৈ পৃথক নিৰ্বাচক মণ্ডলী বিস্তাৰ কৰিলে'),
          1: ('It abolished separate electorates for Muslims', 'ই মুছলিমৰ পৃথক নিৰ্বাচক মণ্ডলী বিলোপ কৰিলে'),
          2: ('It ended separate electorates for Sikhs', 'ই শিখৰ পৃথক নিৰ্বাচক মণ্ডলী শেষ কৰিলে'),
          3: ('It left the 1919 electoral system unchanged', 'ই 1919 ৰ নিৰ্বাচন ব্যৱস্থা অপৰিৱৰ্তিত ৰাখিলে')},
    300: {2: ('Helena Petrovna Blavatsky', "হেলেনা পেট্ৰ'ভনা ব্লাভাটস্কী")},
}

CORRECT_FIX = {126: 0, 183: 2, 246: 1, 299: 0, 300: 2}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/mi1040/g*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        facts.update(ns['FACTS'])
    return facts


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = load()
    assert len(facts) == len(qs), (len(facts), len(qs))
    for i, q in enumerate(qs):
        en, asm = facts[i]
        q['explanation'] = {'en': en, 'as': asm}
        if i in STEM_FIX:
            q['q']['en'] = STEM_FIX[i]
        for idx, (e, a) in OPT_FIX.get(i, {}).items():
            q['options'][idx] = {'en': e, 'as': a}
        if i in CORRECT_FIX:
            q['correct'] = CORRECT_FIX[i]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
