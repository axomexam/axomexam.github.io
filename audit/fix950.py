"""Batch 950 applier: writes the rule-based explanations into the data file.

The explanation is
    <rule and why it decides this row> <why the other three forms fail>
    Check: '<the sentence with the verb filled in>'.
The check line is the test itself: read the finished sentence back.
"""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render

P = ('data/exams/adre-grade-4/general-english/vocabulary/fill-in-the-blanks/'
     'question-001.json')
FACTS = 'audit/facts950.py'

KIND = {
    'verbs': ('verb form', 'verb forms', 'ক্ৰিয়াৰ ৰূপ'),
    'nouns': ('noun form', 'noun forms', 'বিশেষ্যৰ ৰূপ'),
}
REJECT_EN = [
    'The other three choices — {a}, {b} and {c} — are other {kp}, and none of them agrees with this subject.',
    '{a}, {b} and {c} are other {kp} in the list, so the sentence cannot take any of the three.',
    'Only one {ks} fits here, and {a}, {b} and {c} are the remaining {kp} in the same list.',
]
REJECT_AS = [
    'বাকী তিনিটা — {a}, {b} আৰু {c} — অন্য {ka}, আৰু এটাও এই কৰ্তাৰ সৈতে নিমিলে।',
    '{a}, {b} আৰু {c} তালিকাৰ অন্য {ka}, গতিকে বাক্যই এই তিনিওটাৰ এটাও ল\'ব নোৱাৰে।',
    'ইয়াত এটা {ka}হে বহে, আৰু {a}, {b} আৰু {c} একেখন তালিকাৰ বাকী {ka}।',
]


def load(path):
    spec = importlib.util.spec_from_file_location('m', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def item_of(q):
    stem = q['q']['en']
    return stem.split(': ', 1)[1] if ': ' in stem else stem


def compose(i, q, row, facts):
    f_en, f_as, kind = row[0], row[1], row[2]
    src = row[3] if len(row) > 3 else ('', '')
    x = facts.X.get(i, (None, None))
    c = facts.C.get(i, (None, None))
    wrong = [j for j in range(len(q['options'])) if j != q['correct']]
    we = [q['options'][j]['en'] for j in wrong]
    # The Assamese clause names the English forms, as an Assamese grammar book does;
    # the gloss would read as a sentence and hide which forms are being rejected.
    wa = we
    ks, kp, ka = KIND.get(kind, ('form', 'forms', 'ৰূপ'))
    named = True  # every fact names this row's three faults itself
    if x[0]:
        rej_en, rej_as = x
    elif named:
        # Every wrong form is already named with its own reason in the fact
        # sentence, so a second list would only repeat it.
        rej_en = rej_as = ''
    else:
        rej_en = REJECT_EN[i % 3].format(a=we[0], b=we[1], c=we[2], ks=ks, kp=kp)
        rej_as = REJECT_AS[i % 3].format(a=wa[0], b=wa[1], c=wa[2], ka=ka)
    key = q['options'][q['correct']]['en']
    # The check line is the corrected sentence, which each fact closes with.
    # The correction is the sentence after "should read:", up to the note that
    # follows it, so the check line holds the corrected sentence alone.
    fixed_en = key
    if 'sentence reads: ' in f_en:
        fixed_en = f_en.rsplit('sentence reads: ', 1)[-1]
    fixed_as = fixed_en
    if 'সম্পূৰ্ণ বাক্য: ' in f_as:
        fixed_as = f_as.rsplit('সম্পূৰ্ণ বাক্য: ', 1)[-1]
    c_en = (c[0] or fixed_en).strip().rstrip('।').rstrip('.')
    c_as = (c[1] or fixed_as).strip().rstrip('।').rstrip('.')
    # An error-detection explanation must also say which word to mark, so the
    # reader is never left to guess between four words that all appear in the
    # sentence.
    # The finished sentence already carries the filler, so no extra clause is
    # needed to name the answer.
    pick_en = pick_as = ''
    # The completed sentence appears once, in the check line, so the fact body
    # carries only the rule and the reasons the other three fail.
    body_en = f_en.split('The sentence reads:')[0].strip() if 'The sentence reads:' in f_en else f_en.strip()
    body_as = f_as.split('সম্পূৰ্ণ বাক্য:')[0].strip() if 'সম্পূৰ্ণ বাক্য:' in f_as else f_as.strip()
    ex = load('audit/ex950.py').EX.get(i)
    if ex:
        body_en = body_en + ' ' + ex[0]
        body_as = body_as + ' ' + ex[1]
    en = ' '.join(x for x in (body_en, pick_en, rej_en, "Check: '%s'." % c_en) if x)
    asm = ' '.join(x for x in (body_as, pick_as, rej_as, "পৰীক্ষা: '%s'।" % c_as) if x)
    return en, asm, src


def main():
    facts = load(FACTS)
    doc = json.load(open(P, encoding='utf8'))
    qs = doc if isinstance(doc, list) else doc['questions']
    rows = facts.ROWS
    missing = [i for i in range(len(qs)) if i not in rows]
    print('rows written:', len(rows), 'missing:', len(missing), missing[:10])
    if '--dry' in sys.argv:
        for i in sorted(rows)[:3]:
            en, asm, _ = compose(i, qs[i], rows[i], facts)
            print('\n[%d]\nEN: %s\nAS: %s' % (i, en, asm))
        return
    for i, row in rows.items():
        q = qs[i]
        en, asm, _ = compose(i, q, row, facts)
        q['explanation']['en'] = en
        q['explanation']['as'] = asm
    render.save(P, doc)
    print('written to', P)


if __name__ == '__main__':
    main()
