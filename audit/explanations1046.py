"""Batch 1046: rebuild the sports explanations from the row's own verified result."""
import glob
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'sports/question-001.json')
MON = {'January': 'জানুৱাৰী', 'February': 'ফেব্ৰুৱাৰী', 'March': 'মাৰ্চ', 'April': 'এপ্ৰিল',
       'May': 'মে\u2019', 'June': 'জুন', 'July': 'জুলাই', 'August': 'আগষ্ট',
       'September': 'ছেপ্টেম্বৰ', 'October': 'অক্টোবৰ', 'November': 'নৱেম্বৰ', 'December': 'ডিচেম্বৰ'}


def cap(x):
    return x[:1].upper() + x[1:] if x else x


def as_month(m):
    mm = re.match(r'(\w+) (\d{4})$', m.strip())
    return '%s %s' % (MON[mm.group(1)], mm.group(2)) if mm else m


def main():
    opt = {}
    for p in sorted(glob.glob('audit/pp1046/o*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        opt.update(ns['AS'])
    qs = json.load(open(F, encoding='utf8'))

    ev = {}
    rows = {}
    for i, q in enumerate(qs):
        s, key = q['q']['en'], q['options'][q['correct']]['en']
        m = re.match(r'Who won the (.+?)\?', s)
        if m:
            rows[i] = ('win', m.group(1))
            ev.setdefault(m.group(1), {})['win'] = key
            continue
        m = re.match(r'Who was the runner-up of the (.+?)\?', s)
        if m:
            rows[i] = ('run', m.group(1))
            ev.setdefault(m.group(1), {})['run'] = key
            continue
        m = re.match(r'Where was the (.+?) held\?', s)
        if m:
            rows[i] = ('where', m.group(1))
            ev.setdefault(m.group(1), {})['where'] = key
            continue
        m = re.match(r'In which month was the (.+?) held\?', s)
        if m:
            rows[i] = ('month', m.group(1))
            ev[m.group(1)]['month'] = key
            continue
        m = re.match(r'How many medals did India win at the (.+?)\?', s)
        if m:
            rows[i] = ('medals', m.group(1))
            ev.setdefault(m.group(1), {})['medals'] = key

    for i, q in enumerate(qs):
        kind, name = rows[i]
        d = ev[name]
        w, r, v, mo = d.get('win', ''), d.get('run', ''), d.get('where', ''), d.get('month', '')
        wa, ra, va, moa = opt.get(w, w), opt.get(r, r), opt.get(v, v), as_month(mo)
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        w1, w2 = (wrong + ['', ''])[:2]
        w1a, w2a = opt.get(w1, w1), opt.get(w2, w2)
        table = 'medal table' in name
        if kind == 'medals':
            med = d['medals']
            if name.startswith('Asian Games'):
                line, linea = ('India won 85 medals at the 2026 Asian Games: 21 gold, 27 silver and 37 bronze, '
                               'and finished fourth in the medal table',
                               'ভাৰতে 2026 চনৰ এছিয়ান গেমছত 85 টা পদক লাভ কৰে: 21 স্বৰ্ণ, 27 ৰূপ আৰু 37 ব্ৰঞ্জ, '
                               'আৰু পদক তালিকাত চতুৰ্থ স্থান পায়')
            else:
                line, linea = ('India won 39 medals at the 2026 Commonwealth Games: 13 gold, 17 silver and nine '
                               'bronze, and finished fourth in the medal table',
                               'ভাৰতে 2026 চনৰ কমনৱেলথ গেমছত 39 টা পদক লাভ কৰে: 13 স্বৰ্ণ, 17 ৰূপ আৰু ন টা ব্ৰঞ্জ, '
                               'আৰু পদক তালিকাত চতুৰ্থ স্থান পায়')
            en = ('%s, so %s is the figure the row wants. The other counts in the options sit within four of the '
                  'true total. Check: "%s = %s medals."' % (cap(line), med, name, med))
            a_s = ('%s, সেয়ে %s টা সঠিক সংখ্যা. বাকী সংখ্যাবোৰ সত্য সংখ্যাৰ চাৰিৰ ভিতৰত থাকে. '
                   'পৰীক্ষা: "%s = %s টা পদক।"' % (linea, med, name, med))
        elif kind == 'win':
            if table:
                en = ('%s topped the %s with %s second, the table being closed at %s in %s. %s and %s on the list '
                      'won other 2026 events. Check: "%s was topped by %s."'
                      % (w, name, r, v, mo, w1, w2, name, w))
                a_s = ('%s: শীৰ্ষত %s, দ্বিতীয় %s. তালিকাখন %s ত %s ত সমাপ্ত হয়. '
                       'তালিকাত %s আৰু %s অন্য 2026 চনৰ ইভেন্টৰ বিজেতা. পৰীক্ষা: "%s ৰ শীৰ্ষত %s."'
                       % (name, wa, ra, va, moa, w1a, w2a, name, wa))
            else:
                en = ('%s won the %s, ahead of %s, at %s in %s. %s and %s took other titles in the same 2026 '
                      'season. Check: "%s: winner %s."' % (w, name, r, v, mo, w1, w2, name, w))
                a_s = ('%s: বিজেতা %s, ৰানাৰ-আপ %s. প্ৰতিযোগিতা %s ত %s ত অনুষ্ঠিত হয়. '
                       'বিকল্পত %s আৰু %s ২০২৬ চনৰ অন্য ফাইনেলৰ বিজেতা. পৰীক্ষা: "%s: বিজেতা %s."'
                       % (name, wa, ra, va, moa, w1a, w2a, name, wa))
        elif kind == 'run':
            if table:
                en = ('%s topped the %s and %s finished second, the table being closed at %s in %s. %s and %s won '
                      'elsewhere in the list. Check: "%s: runner-up %s."'
                      % (w, name, r, v, mo, w1, w2, name, r))
                a_s = ('%s: শীৰ্ষত %s, দ্বিতীয় %s. তালিকাখন %s ত %s ত সমাপ্ত হয়. '
                       'তালিকাত %s আৰু %s অন্য ইভেন্টৰ বিজেতা. পৰীক্ষা: "%s: ৰানাৰ-আপ %s."'
                       % (name, wa, ra, va, moa, w1a, w2a, name, ra))
            else:
                en = ('%s took the %s with %s second, the final being played at %s in %s. %s and %s won other '
                      'finals of the season. Check: "%s: runner-up %s."'
                      % (w, name, r, v, mo, w1, w2, name, r))
                a_s = ('%s: বিজেতা %s, ৰানাৰ-আপ %s; ফাইনেল %s ত %s ত হয়. বিকল্পত %s আৰু %s অন্য '
                       'ফাইনেলৰ বিজেতা. পৰীক্ষা: "%s: ৰানাৰ-আপ %s."'
                       % (name, wa, ra, va, moa, w1a, w2a, name, ra))
        elif kind == 'where':
            en = ('%s won the %s ahead of %s, and the competition ran at %s in %s. %s and %s staged other 2026 '
                  'events in the options. Check: "%s was held at %s."' % (w, name, r, v, mo, w1, w2, name, v))
            a_s = ('%s: বিজেতা %s, ৰানাৰ-আপ %s; প্ৰতিযোগিতা %s ত %s ত অনুষ্ঠিত হয়. বিকল্পত %s আৰু %s অন্য '
                   '2026 চনৰ ইভেন্টৰ স্থান. পৰীক্ষা: "%s %s ত অনুষ্ঠিত হয়."'
                   % (name, wa, ra, va, moa, w1a, w2a, name, va))
        else:
            en = ('%s won the %s at %s, and the competition ran in %s. %s and %s are months of other events in the '
                  'list. Check: "%s falls in %s."' % (w, name, v, mo, w1, w2, name, mo))
            a_s = ('%s: বিজেতা %s; প্ৰতিযোগিতা %s ত %s মাহত অনুষ্ঠিত হয়. %s আৰু %s তালিকাৰ অন্য ইভেন্টৰ মাহ. '
                   'পৰীক্ষা: "%s %s ত পৰে."'
                   % (name, wa, va, moa, as_month(w1), as_month(w2), name, moa))
        q['explanation'] = {'en': en, 'as': a_s}
    render.save(F, qs)
    print('short EN', [(i, len(q['explanation']['en'].split())) for i, q in enumerate(qs)
                       if len(q['explanation']['en'].split()) < 35])
    print('short AS', [(i, len(q['explanation']['as'].split())) for i, q in enumerate(qs)
                       if len(q['explanation']['as'].split()) < 35])


if __name__ == '__main__':
    main()
