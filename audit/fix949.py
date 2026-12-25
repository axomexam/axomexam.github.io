"""Batch 949 applier: writes the rule-based explanations into the data file.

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

P = ('data/exams/adre-grade-4/general-english/vocabulary/error-detection/'
     'question-001.json')
FACTS = 'audit/facts949.py'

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
    if 'should read: ' in f_en:
        fixed_en = f_en.rsplit('should read: ', 1)[-1].split(' The words')[0]
    fixed_as = fixed_en
    if 'শুদ্ধ বাক্য: ' in f_as:
        fixed_as = f_as.rsplit('শুদ্ধ বাক্য: ', 1)[-1].split('।')[0]
    c_en = (c[0] or fixed_en).strip().rstrip('।').rstrip('.')
    c_as = (c[1] or fixed_as).strip().rstrip('।').rstrip('.')
    # An error-detection explanation must also say which word to mark, so the
    # reader is never left to guess between four words that all appear in the
    # sentence.
    pick_en = "The form '%s' is what breaks this sentence." % key
    pick_as = "'%s' ৰূপটোৱেই এই বাক্যত ভুল।" % key
    en = ' '.join(x for x in (f_en.strip(), pick_en, rej_en, "Check: '%s'." % c_en) if x)
    asm = ' '.join(x for x in (f_as.strip(), pick_as, rej_as, "পৰীক্ষা: '%s'।" % c_as) if x)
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
