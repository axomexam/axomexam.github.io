"""Batch 1045: repair the current-affairs bank — dates, option Assamese, explanations."""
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
RENAME = {
 'Brazilian presidential election': 'Brazilian presidential election run-off',
 'Colombian presidential election': 'Colombian presidential election run-off',
 'Peruvian general election': 'Peruvian presidential election run-off',
}
EXTRA_AS = {
 'Brazilian presidential election run-off': 'ব্ৰাজিলৰ ৰাষ্ট্ৰপতি নিৰ্বাচনৰ দ্বিতীয় পৰ্ব',
 'Colombian presidential election run-off': 'কলম্বিয়াৰ ৰাষ্ট্ৰপতি নিৰ্বাচনৰ দ্বিতীয় পৰ্ব',
 'Peruvian presidential election run-off': 'পেৰুৰ ৰাষ্ট্ৰপতি নিৰ্বাচনৰ দ্বিতীয় পৰ্ব',
 '3 August 2026': '3 আগষ্ট 2026',
 'August 2026': 'আগষ্ট 2026',
}
WHO_NEW = [14, 26, 29, 32, 44, 50, 56, 65, 89, 92, 116, 149, 152, 172, 241, 277, 282]
WHERE_NEW = [106, 176, 246]


def load():
    opt, ev = {}, {}
    for p in sorted(glob.glob('audit/pp1045/o*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        opt.update(ns['AS'])
    for p in sorted(glob.glob('audit/pp1045/e*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        ev.update(ns['EV'])
    opt.update(EXTRA_AS)
    for old, new in RENAME.items():
        if old in ev:
            ev[new] = ev[old]
    return opt, ev


def as_date(en):
    m = re.match(r'(\d{1,2}) (\w+) (\d{4})$', en)
    if m:
        return '%s %s %s' % (m.group(1), MON[m.group(2)], m.group(3))
    m = re.match(r'(\d{1,2})-(\d{1,2}) (\w+) (\d{4})$', en)
    if m:
        return '%s-%s %s %s' % (m.group(1), m.group(2), MON[m.group(3)], m.group(4))
    return en


def main():
    qs = json.load(open(F, encoding='utf8'))
    opt, ev = load()

    # --- event strings that must carry "run-off"
    for q in qs:
        for o in q['options']:
            if o['en'] in RENAME:
                o['en'] = RENAME[o['en']]
        for f in ('en', 'as'):
            q['q'][f] = q['q'][f]
        for old, new in RENAME.items():
            q['q']['en'] = q['q']['en'].replace(old, new)
    # --- dates that were wrong
    qs[9]['q']['en'] = qs[9]['q']['en'].replace('29 April 2026', '4 May 2026')
    qs[9]['q']['as'] = qs[9]['q']['as'].replace('29 এপ্ৰিল 2026', '4 মে\u2019 2026')
    qs[135]['q']['en'] = qs[135]['q']['en'].replace('27 April 2026', '28 April 2026')
    qs[135]['q']['as'] = qs[135]['q']['as'].replace('27 এপ্ৰিল 2026', '28 এপ্ৰিল 2026')
    qs[245]['q']['en'] = qs[245]['q']['en'].replace('30 July 2026', '3 August 2026')
    qs[245]['q']['as'] = qs[245]['q']['as'].replace('30 জুলাই 2026', '3 আগষ্ট 2026')
    for i, old, new in ((248, '30 July 2026', '3 August 2026'), (249, 'April 2026', 'August 2026')):
        for o in qs[i]['options']:
            if o['en'] == old:
                o['en'], o['as'] = new, EXTRA_AS[new]
        qs[i]['correct'] = next(j for j, o in enumerate(qs[i]['options']) if o['en'] == new)

    # --- option Assamese
    for q in qs:
        for o in q['options']:
            if o['en'] in opt:
                o['as'] = opt[o['en']]

    # --- index of the event each row is about
    info = {}
    for i, q in enumerate(qs):
        s = q['q']['en']
        key = q['options'][q['correct']]['en']
        m = re.match(r'Which major event took place online on (.+?)\?', s)
        if m:
            info[i] = dict(kind='which', name=key, place='Online', date=m.group(1))
            continue
        m = re.match(r'Which major event took place in (.+?) on (.+?)\?', s)
        if m:
            info[i] = dict(kind='which', name=key, place=m.group(1), date=m.group(2))
            continue
        m = re.match(r'Which major event took place in (.+?) in (.+?)\?', s)
        if m:
            info[i] = dict(kind='which', name=key, place=m.group(1), date=m.group(2).capitalize())
            continue
        m = re.match(r'Where did the (.+?) take place\?', s)
        if m:
            info[i] = dict(kind='where', name=m.group(1), place=key)
            continue
        m = re.match(r'Who was associated with the (.+?)\?', s)
        if m:
            info[i] = dict(kind='who', name=m.group(1), actor=key)
            continue
        m = re.match(r'When did the (.+?) take place\?', s)
        if m:
            info[i] = dict(kind='when', name=m.group(1), date=key)
            continue
        m = re.match(r'In which month was the (.+?) held\?', s)
        if m:
            info[i] = dict(kind='month', name=m.group(1), month=key)

    # fill each event's date / place / actor from its siblings
    by = {}
    for i, d in info.items():
        by.setdefault(d['name'], {}).update({k: v for k, v in d.items() if k != 'kind'})
    for i, d in info.items():
        for k in ('date', 'place', 'actor', 'month'):
            if k not in d and k in by[d['name']]:
                d[k] = by[d['name']][k]

    # --- stems that leaked their own answer
    for i in WHO_NEW + WHERE_NEW:
        d = info[i]
        if d['kind'] == 'who':
            d['name'] = d['name']
            qs[i]['q']['en'] = ('Who or which body was at the centre of the event reported from %s on %s?'
                                % (d['place'], d['date']))
            qs[i]['q']['as'] = ('%sৰ পৰা %sত জনোৱা ঘটনাটোৰ সৈতে কোন ব্যক্তি বা সংস্থা জড়িত আছিল?'
                                % (opt.get(d['place'], d['place']), as_date(d['date'])))
        else:
            qs[i]['q']['en'] = 'Which place does the event of %s belong to?' % d['date']
            qs[i]['q']['as'] = '%sৰ ঘটনাটো কোন স্থানৰ সৈতে জড়িত?' % as_date(d['date'])

    # --- explanations
    for i, q in enumerate(qs):
        d = info[i]
        clause_en, clause_as = ev[d['name']]
        name, place = d['name'], d.get('place', '')
        date, month, actor = d.get('date', ''), d.get('month', ''), d.get('actor', '')
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        wrong = [w for w in wrong if w not in (name, place, actor)]
        w1 = wrong[0] if wrong else ''
        w2 = wrong[1] if len(wrong) > 1 else ''
        if d['kind'] == 'which':
            en = ('On %s the list records this event at %s: %s. %s%s are other events of the same list, '
                  'fixed on their own dates. Check: "%s took place on %s."'
                  % (date, place, clause_en, w1, (' and ' + w2) if w2 else '', name, date))
            a_s = ('%s তাৰিখে %sত এই ঘটনাটো লিপিবদ্ধ হৈছে: %s. %s%s একেই তালিকাৰ অন্য ঘটনা, সেইবোৰৰ '
                   'তাৰিখ বেলেগ. পৰীক্ষা: "%s %sত সংঘটিত হৈছিল।"'
                   % (as_date(date), opt.get(place, place), clause_as, w1, (' আৰু ' + w2) if w2 else '',
                      name, as_date(date)))
        elif d['kind'] == 'where':
            en = ('%s, so the venue of %s is %s. %s%s are the venues of other events in the list. '
                  'Check: "%s took place in %s."'
                  % (clause_en.capitalize(), name, place, w1, (' and ' + w2) if w2 else '', name, place))
            a_s = ('%s, সেয়ে %sৰ স্থান %s. %s%s তালিকাৰ অন্য ঘটনাৰ স্থান. পৰীক্ষা: "%s %sত সংঘটিত হৈছিল।"'
                   % (clause_as, name, opt.get(place, place), w1, (' আৰু ' + w2) if w2 else '',
                      name, opt.get(place, place)))
        elif d['kind'] == 'who':
            en = ('%s, so the person or body to fix with this event is %s. The other options belong to '
                  'other events of the same list. Check: "%s is the name linked with %s."'
                  % (clause_en.capitalize(), actor, actor, name))
            a_s = ('%s, সেয়ে এই ঘটনাৰ সৈতে জড়িত ব্যক্তি বা সংস্থা %s. বাকী বিকল্প একেই তালিকাৰ অন্য '
                   'ঘটনাৰ. পৰীক্ষা: "%s %sৰ সৈতে জড়িত।"' % (clause_as, opt.get(actor, actor), actor, name))
        elif d['kind'] == 'when':
            en = ('%s, so the date to fix for this event is %s. %s%s belong to other events. '
                  'Check: "%s took place on %s."'
                  % (clause_en.capitalize(), date, w1, (' and ' + w2) if w2 else '', name, date))
            a_s = ('%s, সেয়ে এই ঘটনাৰ তাৰিখ %s. %s%s অন্য ঘটনাৰ. পৰীক্ষা: "%s %sত সংঘটিত হৈছিল।"'
                   % (clause_as, as_date(date), w1, (' আৰু ' + w2) if w2 else '', name, as_date(date)))
        else:
            en = ('%s, so the event falls in %s. The other options name months of other events in the '
                  'list. Check: "%s was held in %s."' % (clause_en.capitalize(), month, name, month))
            a_s = ('%s, সেয়ে ঘটনাটো %s মাহত পৰে. বাকী বিকল্প তালিকাৰ অন্য ঘটনাৰ মাহ. '
                   'পৰীক্ষা: "%s %sত অনুষ্ঠিত হৈছিল।"'
                   % (clause_as, as_date(month), name, as_date(month)))
        q['explanation'] = {'en': en, 'as': a_s}
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
