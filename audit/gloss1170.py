"""Batch 1170: Assamese of every verb form and of the five function-word rows."""

V = {
    'go': ('যোৱা', 'goes', 'went', 'gone', 'going'),
    'write': ('লিখা', 'writes', 'wrote', 'written', 'writing'),
    'eat': ('খোৱা', 'eats', 'ate', 'eaten', 'eating'),
    'read': ('পঢ়া', 'reads', 'read', 'read', 'reading'),
    'play': ('খেলা', 'plays', 'played', 'played', 'playing'),
    'work': ('কাম কৰা', 'works', 'worked', 'worked', 'working'),
    'study': ('পঢ়া', 'studies', 'studied', 'studied', 'studying'),
    'cook': ('ৰন্ধা', 'cooks', 'cooked', 'cooked', 'cooking'),
    'paint': ('আঁকা', 'paints', 'painted', 'painted', 'painting'),
    'sing': ('গোৱা', 'sings', 'sang', 'sung', 'singing'),
    'run': ('দৌৰা', 'runs', 'ran', 'run', 'running'),
    'swim': ('সাঁতৰা', 'swims', 'swam', 'swum', 'swimming'),
    'drive': ('গাড়ী চলোৱা', 'drives', 'drove', 'driven', 'driving'),
    'clean': ('পৰিষ্কাৰ কৰা', 'cleans', 'cleaned', 'cleaned', 'cleaning'),
    'watch': ('চোৱা', 'watches', 'watched', 'watched', 'watching'),
    'help': ('সহায় কৰা', 'helps', 'helped', 'helped', 'helping'),
}

FUNCTION = {
    'since': 'পৰা (নিৰ্দিষ্ট সময়ৰ পৰা)', 'for': 'বাবে / সময় ধৰি', 'from': 'পৰা', 'at': 'নিৰ্দিষ্ট সময়ত',
    'in': 'ভিতৰত / সময়ত', 'on': 'নিৰ্দিষ্ট দিনত', 'by': 'লৈকে', 'unless': 'যদি নহয়',
    'if': 'যদি', 'until': 'নহালৈকে', 'because': 'কাৰণে', 'which': 'যিটো (বস্তুৰ বাবে)',
    'who': 'যিজন (মানুহৰ বাবে)', 'whom': 'যাক (কৰ্ম)', 'whose': 'যাৰ (অধিকাৰ)',
}

LABEL = {'base': 'মূল ৰূপ', 'sg': 'একবচন বৰ্তমান', 'past': 'সৰল অতীত', 'pp': 'পূৰ্ণ কৃদন্ত',
         'ing': 'বৰ্তমান কৃদন্ত', 'pres_con': 'বৰ্তমান চলিত', 'past_con': 'অতীত চলিত',
         'pres_perf': 'পূৰ্ণ বৰ্তমান', 'pres_perf_con': 'পূৰ্ণ বৰ্তমান চলিত', 'past_perf': 'পূৰ্ণ অতীত',
         'fut': 'সৰল ভৱিষ্যৎ', 'fut_con': 'ভৱিষ্যৎ চলিত', 'fut_perf': 'পূৰ্ণ ভৱিষ্যৎ'}


def find(form):
    for verb, (meaning, sg, past, pp, ing) in V.items():
        for key, value in (('base', verb), ('sg', sg), ('past', past), ('pp', pp), ('ing', ing)):
            if form == value:
                return meaning, key
    return None, None


def gloss(text):
    low = text.strip()
    if low in FUNCTION:
        return FUNCTION[low]
    words = low.split()
    if len(words) == 1:
        meaning, key = find(words[0])
        if meaning:
            return '%s (%s)' % (meaning, LABEL[key])
        return None
    aux = words[0]
    rest = words[1:]
    num = 'একবচন' if aux in ('is', 'am', 'was', 'has') else 'বহুবচন'
    if aux in ('is', 'are', 'am') and len(rest) == 1:
        meaning, key = find(rest[0])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['pres_con'] + ' — ' + num)
    if aux in ('was', 'were') and len(rest) == 1:
        meaning, key = find(rest[0])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['past_con'] + ' — ' + num)
    if aux in ('has', 'have') and len(rest) == 1:
        meaning, key = find(rest[0])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['pres_perf'] + ' — ' + num)
    if aux in ('has', 'have') and len(rest) == 2 and rest[0] == 'been':
        meaning, key = find(rest[1])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['pres_perf_con'] + ' — ' + num)
    if aux == 'had' and len(rest) == 1:
        meaning, key = find(rest[0])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['past_perf'])
    if aux == 'will' and len(rest) == 1:
        meaning, key = find(rest[0])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['fut'])
    if aux == 'will' and len(rest) == 2 and rest[0] == 'be':
        meaning, key = find(rest[1])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['fut_con'])
    if aux == 'will' and len(rest) == 2 and rest[0] == 'have':
        meaning, key = find(rest[1])
        if meaning:
            return '%s (%s)' % (meaning, LABEL['fut_perf'])
    return None
