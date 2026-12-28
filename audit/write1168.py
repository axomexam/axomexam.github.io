"""Batch 1168: Assamese sentence meaning, option glosses and reasons for the correction bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import rule1168 as R  # noqa: E402
import sent1168 as S  # noqa: E402

F = 'data/exams/dhs-dme-technical/general-english/grammar/sentence-correction/question-001.json'
TAIL_EN = 'The other three options keep a mistake of the same kind, so only one sentence stands.'
TAIL_AS = 'বাকী তিনিটা বিকল্পত এই ধৰণৰ ভুলয়েই থাকে, সেয়ে কেৱল এটাই শুদ্ধ বাক্য।'


def src_sentence(q):
    m = re.search(r"'(.+)'", q['q']['en'])
    if m:
        return m.group(1)
    return next(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])


def error_text(src, key):
    sw, kw = R.words(src), R.words(key)
    if sorted(sw) == sorted(kw) and sw != kw:
        n = next(n for n in range(len(sw)) if sw[n] != kw[n])
        return 'the position of “%s”' % sw[n], '“%s” ৰ স্থান' % sw[n]
    pairs = R.diff_pairs(src, key)
    gone = [a for a, b in pairs if a and not b]
    wrong = [a for a, b in pairs if a and b]
    words_out = gone + wrong
    if words_out:
        return 'the form “%s”' % ' '.join(words_out), '“%s” ৰ ৰূপ' % ' '.join(words_out)
    return 'the given form', 'দিয়া ৰূপ'


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        src = src_sentence(q)
        cat = R.rule(src, key)
        tpl_en, tpl_as = R.T[cat]
        err, err_as = error_text(src, key)
        meaning = S.MEANING[i]
        q['explanation'] = {
            'en': 'In “%s” %s is the error, because %s. %s Check: “%s”' % (key, err, tpl_en, TAIL_EN, key),
            'as': '“%s” — %s। ভুল হৈছে %s। %s পৰীক্ষা: “%s”' % (key, tpl_as, err_as, TAIL_AS, key),
        }
        kw = R.words(key)
        for o in q['options']:
            ow = R.words(o['en'])
            bad_idx = [n for n in range(max(len(kw), len(ow)))
                       if n >= len(kw) or n >= len(ow) or kw[n] != ow[n]]
            groups = []
            for n in bad_idx:
                if groups and n - groups[-1][1] <= 2:
                    groups[-1][1] = n
                else:
                    groups.append([n, n])
            phrases = [' '.join(ow[max(0, a - 1):b + 3]) for a, b in groups[:2]]
            note = (' — “%s”' % ' / '.join(phrases)) if phrases else ''
            o['as'] = meaning + note
    texts = [q['explanation']['en'] for q in qs]
    assert len(set(texts)) == len(texts), 'dup reason %r' % [t for t in texts if texts.count(t) > 1][:1]
    bad = [(i, [o['as'] for o in q['options']]) for i, q in enumerate(qs)
           if len({o['as'] for o in q['options']}) != 4]
    assert not bad, 'repeated Assamese options %r' % bad[:2]
    bad = [i for i, q in enumerate(qs) if q['options'][q['correct']]['en'] not in q['explanation']['en']]
    assert not bad, 'key not named %r' % bad
    render.save(F, qs)
    print('rows', len(qs), 'min en', min(len(t) for t in texts),
          'min as', min(len(q['explanation']['as']) for q in qs))


if __name__ == '__main__':
    main()
