"""Batch 1159: Assamese stems and reasons for the sentence-completion bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import gloss1155 as G5  # noqa: E402
import gloss1159 as G  # noqa: E402
import render  # noqa: E402
import sent1159 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/comprehension-usage/sentence-completion/question-001.json'
STEM_AS = 'বাক্যটো সম্পূৰ্ণ কৰা শুদ্ধ শব্দ বাছনি কৰা: '


def gloss(w):
    return G.GLOSS.get(w) or G5.GLOSS[w]


FORM_EN = {
 'ক্ৰিয়া': 'verb', 'বিশেষ্য': 'noun', 'বিশেষণ': 'adjective', 'ক্ৰিয়া বিশেষণ': 'adverb',
 'গত কাল': 'past-tense form', 'অতীত কাল': 'past-tense form', 'বৰ্তমান ক্ৰিয়া': 'present participle',
 'বৰ্তমান কাল': 'present-tense form', 'বহুবচন': 'plural form', 'পূৰ্ণ কৃদন্ত': 'past participle',
 'সংখ্যা': 'number', 'পূৰ্বসৰ্গ': 'preposition', 'তুলনামূলক': 'comparative', 'শব্দ': 'word',
}


def form(w):
    m = re.search(r'\(([^)]+)\)', gloss(w))
    return m.group(1) if m else 'শব্দ'


def form_en(w):
    return FORM_EN.get(form(w), 'word')


def art(w):
    return 'an' if form_en(w)[0] in 'aeiou' else 'a'


def short(w):
    return re.sub(r'\s*\([^)]*\)\s*$', '', gloss(w))


def main():
    qs = json.load(open('/tmp/b1159.json', encoding='utf8'))
    for q in qs:
        sent = re.sub(r'^Choose the word that best completes the sentence:\s*', '', q['q']['en']).strip()
        key = q['options'][q['correct']]['en']
        kf = form(key)
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        same_form = all(form(o) == kf for o in others)
        filled = sent.replace('___', key)
        filled_as = S.SENT[sent].replace('___', '%s (%s)' % (key, short(key)))
        if same_form:
            en = ('All four options are %ss, so the form does not settle it; the sense does, and “%s” is the sense this '
                  'sentence needs: “%s”. The other three each mean something else, so the sentence would lose its meaning.'
                  % (form_en(key), key, filled.rstrip('.')))
            as_ = ('চাৰিওটা বিকল্পই %s, সেয়ে ৰূপেৰে নিৰ্ণয় নহয়; অৰ্থই নিৰ্ণয় কৰে, আৰু এই বাক্যই বিচৰা অৰ্থ “%s” য়েই '
                   'দিয়ে: “%s”। বাকী তিনিটাই আন অৰ্থ দিয়ে, সেয়ে বাক্যটো অৰ্থহীন হ’ব।'
                   % (kf, key, filled_as.rstrip('।')))
        else:
            diff = [o for o in others if form(o) != kf]
            same = [o for o in others if form(o) == kf]
            en = ('The blank has to hold %s %s, and “%s” is that, so the sentence reads “%s”.'
                  % (art(key), form_en(key), key, filled))
            as_ = ('খালী ঠাইত %s বহিব লাগে, আৰু “%s” য়েই সেয়া, সেয়ে বাক্যটো হয় “%s”।'
                   % (kf, key, filled_as))
            if diff:
                en += (' Of the other three, %s, so none of them fits the grammar of this place.'
                       % ' and '.join('%s is %s %s' % (o, art(o), form_en(o)) for o in diff))
                as_ += (' বাকী তিনিটাৰ ভিতৰত %s - ইহঁতৰ এটাও এই ঠাইত নিমিলে।'
                        % ' আৰু '.join('%s (%s)' % (o, form(o)) for o in diff))
            if same:
                en += (' %s is %s %s too, but it carries a different sense, so the sentence would change meaning.'
                       % (' and '.join(same), art(same[0]), form_en(key)))
                as_ += (' %s ৱো %s, কিন্তু অৰ্থ বেলেগ, সেয়ে বাক্যৰ অৰ্থ সলনি হৈ যাব।'
                        % (' আৰু '.join(same), kf))

        q['explanation'] = {'en': en, 'as': as_}
        q['q']['as'] = STEM_AS + S.SENT[sent]
    texts = [q['explanation']['en'] for q in qs]
    if len(set(texts)) != len(texts):
        raise SystemExit('duplicate: %r' % [t for t in texts if texts.count(t) > 1][:1])
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        if key not in q['explanation']['en'].split(':')[0] and key not in q['explanation']['en'].split('.')[0]:
            raise SystemExit('row %d: first sentence does not name %r' % (i, key))
    for q in qs:
        for o in q['options']:
            o['as'] = gloss(o['en'])
    bad = [(o['en'], o['as']) for q in qs for o in q['options'] if not re.search(r'[\u0980-\u09FF]', o['as'])]
    if bad:
        raise SystemExit('option without Assamese: %r' % bad[:3])
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
