"""Batch 1045: finish the Assamese explanations that run short, using the row's own fields."""
import glob
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'national-international-current-affairs/question-001.json')
MON = {'January': 'জানুৱাৰী', 'February': 'ফেব্ৰুৱাৰী', 'March': 'মাৰ্চ', 'April': 'এপ্ৰিল',
       'May': 'মে\u2019', 'June': 'জুন', 'July': 'জুলাই', 'August': 'আগষ্ট',
       'September': 'ছেপ্তেম্বৰ', 'October': 'অক্টোবৰ', 'November': 'নৱেম্বৰ', 'December': 'ডিচেম্বৰ'}


def as_date(en):
    m = re.match(r'(\d{1,2}) (\w+) (\d{4})$', en.strip())
    if m:
        return '%s %s %s' % (m.group(1), MON[m.group(2)], m.group(3))
    m = re.match(r'(\d{1,2})-(\d{1,2}) (\w+) (\d{4})$', en.strip())
    if m:
        return '%s-%s %s %s' % (m.group(1), m.group(2), MON[m.group(3)], m.group(4))
    return en.strip()


def main():
    opt = {}
    for p in sorted(glob.glob('audit/pp1045/o*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        opt.update(ns['AS'])
    qs = json.load(open(F, encoding='utf8'))
    info = {}
    for i, q in enumerate(qs):
        s = q['q']['en']
        key = q['options'][q['correct']]['en']
        for kind, pat in (('which', r'Which major event took place (?:in )?(.+?) (?:on|in) (.+?)\?'),
                          ('where', r'Which place does the event of (.+?) belong to\?'),
                          ('who', r'Who or which body was at the centre of the event reported from (.+?) on (.+?)\?')):
            m = re.match(pat, s)
            if m:
                info[i] = (kind, m.groups(), key)
                break
    by = {}
    for i, q in enumerate(qs):
        s = q['q']['en']
        m = re.match(r'Where did the (.+?) take place\?', s)
        if m:
            by.setdefault(m.group(1), {})['place'] = q['options'][q['correct']]['en']
            info[i] = ('where2', (m.group(1),), q['options'][q['correct']]['en'])
        m = re.match(r'Who was associated with the (.+?)\?', s)
        if m:
            by.setdefault(m.group(1), {})['actor'] = q['options'][q['correct']]['en']
            info[i] = ('who2', (m.group(1),), q['options'][q['correct']]['en'])
        m = re.match(r'When did the (.+?) take place\?', s)
        if m:
            by.setdefault(m.group(1), {})['date'] = q['options'][q['correct']]['en']
            info[i] = ('when', (m.group(1),), q['options'][q['correct']]['en'])
        m = re.match(r'In which month was the (.+?) held\?', s)
        if m:
            by.setdefault(m.group(1), {})['month'] = q['options'][q['correct']]['en']
            info[i] = ('month', (m.group(1),), q['options'][q['correct']]['en'])
        m = re.match(r'Which major event took place (?:in )?(.+?) (?:on|in) (.+?)\?', s)
        if m:
            by.setdefault(q['options'][q['correct']]['en'], {})['place'] = m.group(1)
            by[q['options'][q['correct']]['en']]['date'] = m.group(2).capitalize()
            info[i] = ('which', (m.group(1), m.group(2).capitalize()), q['options'][q['correct']]['en'])
        m = re.match(r'Which place does the event of (.+?) belong to\?', s)
        if m:
            info[i] = ('where', (m.group(1),), q['options'][q['correct']]['en'])
        m = re.match(r'Who or which body was at the centre of the event reported from (.+?) on (.+?)\?', s)
        if m:
            info[i] = ('who', (m.group(1), m.group(2)), q['options'][q['correct']]['en'])
    fixed = 0
    for i, q in enumerate(qs):
        note = q['explanation']['as']
        if len(note.split()) >= 35:
            continue
        kind, args, key = info[i]
        name = by.get(key, {})
        place, date, actor = name.get('place', ''), name.get('date', ''), name.get('actor', '')
        if kind == 'which':
            add = 'ঘটনাটোৰ সৈতে জড়িত নাম %s.' % opt.get(actor, actor)
        elif kind in ('where', 'where2'):
            add = '%s তাৰিখে এই ঘটনা সংঘটিত হৈছিল আৰু ইয়াৰ সৈতে %s জড়িত.' % (
                as_date(date), opt.get(actor, actor))
        elif kind in ('who', 'who2'):
            add = 'ঘটনাটো %sত সংঘটিত হৈছিল.' % opt.get(place, place)
        elif kind == 'when':
            add = 'স্থান %s.' % opt.get(place, place)
        else:
            add = 'সঠিক তাৰিখ %s আৰু স্থান %s.' % (as_date(date), opt.get(place, place))
        q['explanation']['as'] = note.rstrip() + ' ' + add
        fixed += 1
    render.save(F, qs)
    left = [i for i, q in enumerate(qs) if len(q['explanation']['as'].split()) < 35]
    print('appended', fixed, 'still short', len(left), left[:10])


if __name__ == '__main__':
    main()
