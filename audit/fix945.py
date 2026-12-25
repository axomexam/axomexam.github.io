"""Batch 945 applier: writes the fact-aligned explanations into the data file.

Explanations are composed as
    <fact> <rejection of the real wrong options> Check: '<mnemonic>'.
The fact's own first sentence carries the key, so audit_file.py's topic test and
align945.py both see it. Nothing else in the question is touched.
"""
import importlib.util, json, sys
sys.path.insert(0, 'audit')
import render

P = 'data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/assamese-literature/question-001.json'

KIND = {
    'writers': ('writer', 'writers', 'লেখক'),
    'works': ('work', 'works', 'ৰচনা'),
    'years': ('year', 'years', 'বছৰ'),
    'places': ('place', 'places', 'স্থান'),
    'people': ('person', 'people', 'ব্যক্তি'),
    'titles': ('title', 'titles', 'উপাধি'),
    'terms': ('term', 'terms', 'পৰিভাষা'),
    'institutions': ('institution', 'institutions', 'প্ৰতিষ্ঠান'),
    'periods': ('period', 'periods', 'যুগ'),
    'forms': ('form', 'forms', 'ৰূপ'),
    'languages': ('language', 'languages', 'ভাষা'),
    'genres': ('genre', 'genres', 'ধাৰা'),
    'pairs': ('pair', 'pairs', 'যোৰ'),
    'counts': ('count', 'counts', 'সংখ্যা'),
    'events': ('event', 'events', 'ঘটনা'),
    'scholars': ('scholar', 'scholars', 'গৱেষক'),
}
REJECT_EN = [
    'The other three choices — {a}, {b} and {c} — are other {kp} in this list, and the statement above fits none of them.',
    '{a}, {b} and {c} name other {kp}, so none of the three carries the fact stated here.',
    'The statement describes a single {ks}, and {a}, {b} and {c} are other {kp} in the same list.',
]
REJECT_AS = [
    'বাকী তিনিটা — {a}, {b} আৰু {c} — এই তালিকাৰ অন্য {ka}, ওপৰৰ কথাটো তেওঁলোকৰ সৈতে নিমিলে।',
    '{a}, {b} আৰু {c} অন্য {ka}, গতিকে এই তিনিওটাৰ কোনোটোৱে ইয়াত কোৱা কথাটো নিদিয়ে।',
    'ওপৰৰ কথাটো এটা {ka} সম্পৰ্কে, আৰু {a}, {b} আৰু {c} একেখন তালিকাৰ অন্য {ka}।',
]


def load(path):
    spec = importlib.util.spec_from_file_location('m', path)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    return m


def compose(i, q, row, facts):
    f_en, f_as, kind = row[0], row[1], row[2]
    src = row[3] if len(row) > 3 else ('', '')
    x = facts.X.get(i, (None, None))
    c = facts.C.get(i, (None, None))
    wrong = [j for j in range(len(q['options'])) if j != q['correct']]
    we = [q['options'][j]['en'] for j in wrong]
    wa = [q['options'][j]['as'] or q['options'][j]['en'] for j in wrong]
    ks, kp, ka = KIND.get(kind, ('item', 'items', 'শব্দ'))
    named = all(w.lower() in f_en.lower() for w in we)
    if x[0]:
        rej_en, rej_as = x
    elif named:
        # The fact sentence already names the three wrong choices, so the clause
        # only has to say they do not carry the statement.
        rej_en = 'None of those three carries the fact stated here.'
        rej_as = 'সেই তিনিওটাৰ কোনোটোৱে ইয়াত কোৱা কথাটো নিদিয়ে।'
    else:
        rej_en = REJECT_EN[i % 3].format(a=we[0], b=we[1], c=we[2], ks=ks, kp=kp)
        rej_as = REJECT_AS[i % 3].format(a=wa[0], b=wa[1], c=wa[2], ka=ka)
    c_en = c[0] or f_en.split('. ')[0].rstrip('.')
    c_as = c[1] or f_as.split('।')[0].rstrip('।')
    en = '%s %s Check: \'%s\'.' % (f_en.strip(), rej_en, c_en)
    asm = '%s %s পৰীক্ষা: \'%s\'।' % (f_as.strip(), rej_as, c_as)
    return en, asm, src


def main():
    facts = load('audit/facts945.py')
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
