"""Batch 1045: rebuild every explanation from the row's own verified fields."""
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


def cap(s):
    return s[:1].upper() + s[1:] if s else s


def as_date(en):
    en = en.strip()
    m = re.match(r'(\d{1,2})-(\d{1,2}) (\w+) (\d{4})$', en)
    if m:
        return '%s-%s %s %s' % (m.group(1), m.group(2), MON[m.group(3)], m.group(4))
    m = re.match(r'(\d{1,2}) (\w+) (\d{4})$', en)
    if m:
        return '%s %s %s' % (m.group(1), MON[m.group(2)], m.group(3))
    m = re.match(r'(\w+) (\d{4})$', en)
    if m:
        return '%s %s' % (MON[m.group(1)], m.group(2))
    return en


def main():
    opt, ev = {}, {}
    for p in sorted(glob.glob('audit/pp1045/o*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        opt.update(ns['AS'])
    for p in sorted(glob.glob('audit/pp1045/e*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        ev.update(ns['EV'])
    for old in ('Brazilian presidential election', 'Colombian presidential election',
                'Peruvian general election'):
        ev[{'Brazilian presidential election': 'Brazilian presidential election run-off',
            'Colombian presidential election': 'Colombian presidential election run-off',
            'Peruvian general election': 'Peruvian presidential election run-off'}[old]] = ev[old]

    qs = json.load(open(F, encoding='utf8'))
    row, name_by, place_by, date_by, actor_by, month_by = {}, {}, {}, {}, {}, {}
    for i, q in enumerate(qs):
        s, key = q['q']['en'], q['options'][q['correct']]['en']
        m = re.match(r'Which major event took place (?:in )?(.+?) (?:on|in) (.+?)\?', s)
        if m:
            row[i] = ('which', key, m.group(1), cap(m.group(2)))
            place_by[key], date_by[key] = m.group(1), cap(m.group(2))
            name_by[(m.group(1), cap(m.group(2)))] = key
            continue
        m = re.match(r'Where did the (.+?) take place\?', s)
        if m:
            row[i] = ('where', m.group(1), key, None)
            place_by[m.group(1)] = key
            continue
        m = re.match(r'Who was associated with the (.+?)\?', s)
        if m:
            row[i] = ('who', m.group(1), None, key)
            actor_by[m.group(1)] = key
            continue
        m = re.match(r'When did the (.+?) take place\?', s)
        if m:
            row[i] = ('when', m.group(1), None, key)
            date_by[m.group(1)] = key
            continue
        m = re.match(r'In which month was the (.+?) held\?', s)
        if m:
            row[i] = ('month', m.group(1), None, key)
            month_by[m.group(1)] = key
            continue
        m = re.match(r'Which place does the event of (.+?) belong to\?', s)
        if m:
            name = [k for k, v in date_by.items() if v == m.group(1)] or [
                k for k, _ in name_by.items() if k[1] == m.group(1)]
            nm = name[0] if name else key
            row[i] = ('where', nm, key, None)
            place_by[nm] = key
            continue
        m = re.match(r'Who or which body was at the centre of the event reported from (.+?) on (.+?)\?', s)
        if m:
            nm = name_by.get((m.group(1), m.group(2)))
            row[i] = ('who', nm or key, None, key)
            actor_by[nm or key] = key
    for i, q in enumerate(qs):
        kind, name, a, b = row[i]
        place = a if kind == 'which' else place_by.get(name, '')
        date = (b if kind == 'which' else date_by.get(name, '')) if kind != 'who' else date_by.get(name, '')
        if kind == 'when':
            date = b
        actor = b if kind == 'who' else actor_by.get(name, '')
        month = month_by.get(name, '')
        if kind == 'month':
            month = b
        clause_en, clause_as = ev[name]
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = [w for w in wrong if w not in (name, place, actor)]
        w1 = wrong[0] if wrong else ''
        w2 = wrong[1] if len(wrong) > 1 else ''
        w1a, w2a = opt.get(w1, w1), opt.get(w2, w2)
        tail_en = ('%s%s are other events of the list, each fixed on its own date.'
                   % (w1, (' and ' + w2) if w2 else ''))
        tail_as = ('%s%s একেই তালিকাৰ অন্য ঘটনা, সেইবোৰৰ তাৰিখ বেলেগ.'
                   % (w1a, (' আৰু ' + w2a) if w2 else ''))
        if kind == 'which':
            extra = (' The name to fix with it is %s.' % actor) if actor else ''
            en = ('On %s the list records this event at %s: %s. %s%s Check: "%s took place on %s."'
                  % (date, place, clause_en, tail_en, extra, name, date))
            extra_as = (' ইয়াৰ সৈতে জড়িত নাম %s.' % opt.get(actor, actor)) if actor else ''
            a_s = ('%s তাৰিখে %sত এই ঘটনাটো লিপিবদ্ধ: %s.%s %s পৰীক্ষা: "%s %sত সংঘটিত হৈছিল।"'
                   % (as_date(date), opt.get(place, place), clause_as, extra_as, tail_as, name,
                      as_date(date)))
        elif kind == 'where':
            en = ('%s, so the venue is %s and the date %s. %s Check: "%s took place in %s."'
                  % (cap(clause_en), place, date, tail_en.replace('are other events of the list, each fixed on '
                                                            'its own date.', 'are the venues of other items.'),
                     name, place))
            a_s = ('%s, সেয়ে স্থান %s আৰু তাৰিখ %s. %s%s তালিকাৰ অন্য ঘটনাৰ স্থান. পৰীক্ষা: "%s %sত সংঘটিত হৈছিল।"'
                   % (clause_as, opt.get(place, place), as_date(date), w1a, (' আৰু ' + w2a) if w2 else '',
                      name, opt.get(place, place)))
        elif kind == 'who':
            en = ('%s, and the event is fixed at %s on %s. The person or body to link with it is %s; %s '
                  'Check: "%s is the name linked with %s."'
                  % (cap(clause_en), place, date, actor,
                     'the other options belong to other events of the same list.', actor, name))
            a_s = ('%s, আৰু ঘটনাটো %sত %sত সংঘটিত হৈছিল. এই ঘটনাৰ সৈতে জড়িত ব্যক্তি বা সংস্থা %s; বাকী '
                   'বিকল্প একেই তালিকাৰ অন্য ঘটনাৰ. পৰীক্ষা: "%sৰ সৈতে %s জড়িত।"'
                   % (clause_as, opt.get(place, place), as_date(date), opt.get(actor, actor), name,
                      opt.get(actor, actor)))
        elif kind == 'when':
            en = ('%s, so the date to fix is %s and the venue %s. %s%s belong to other events. '
                  'Check: "%s took place on %s."'
                  % (cap(clause_en), date, place, w1, (' and ' + w2) if w2 else '', name, date))
            a_s = ('%s, সেয়ে তাৰিখ %s আৰু স্থান %s. %s%s অন্য ঘটনাৰ. পৰীক্ষা: "%s %sত সংঘটিত হৈছিল।"'
                   % (clause_as, as_date(date), opt.get(place, place), w1a,
                      (' আৰু ' + w2a) if w2 else '', name, as_date(date)))
        else:
            en = ('%s, so the event falls in %s; its date is %s and its venue %s. The other options name '
                  'months of other events in the list. Check: "%s was held in %s."'
                  % (cap(clause_en), month, date, place, name, month))
            a_s = ('%s, সেয়ে ঘটনাটো %s মাহত পৰে; তাৰিখ %s আৰু স্থান %s. বাকী বিকল্প তালিকাৰ অন্য '
                   'ঘটনাৰ মাহ. পৰীক্ষা: "%s %sত অনুষ্ঠিত হৈছিল।"'
                   % (clause_as, as_date(month), as_date(date), opt.get(place, place), name,
                      as_date(month)))
        q['explanation'] = {'en': en, 'as': a_s}
    render.save(F, qs)
    print('short EN', [(i, len(q['explanation']['en'].split())) for i, q in enumerate(qs)
                       if len(q['explanation']['en'].split()) < 35])
    print('short AS', [(i, len(q['explanation']['as'].split())) for i, q in enumerate(qs)
                       if len(q['explanation']['as'].split()) < 35])


if __name__ == '__main__':
    main()
