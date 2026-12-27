"""Batch 1060: read the comparison chain of a puzzle row and place all five people in order."""
import re

AXIS = [('height', 'উচ্চতা'), ('weight', 'ওজন'), ('age', 'বয়স'), ('floor', 'মহলা'), ('marks', 'নম্বৰ'),
        ('birthday', 'জন্মদিন'), ('queue', 'শাৰী'), ('race', 'দৌৰ'), ('shelf', 'তাক')]


def links(s):
    p = re.findall(r'([A-E]) is (?:shorter|lighter|younger|less)\w* than ([A-E])', s)
    p += re.findall(r'([A-E]) scored less than ([A-E])', s)
    p += re.findall(r'([A-E]) lives on a lower floor than ([A-E])', s)
    p += re.findall(r"([A-E])'s birthday is before ([A-E])'s", s)
    p += re.findall(r'([A-E]) is ahead of ([A-E]) in the queue', s)
    p += re.findall(r'([A-E]) finished before ([A-E])', s)
    p += re.findall(r"([A-E])'s book is above ([A-E])'s book", s)
    return p


def order(s):
    names = sorted(set(re.findall(r'\b([A-E])\b', s)))
    need = {n: set() for n in names}
    for a, b in links(s):
        need[b].add(a)
    out, done = [], set()
    while len(out) < len(names):
        ready = [n for n in names if n not in done and need[n] <= done]
        if not ready:
            return None
        out.append(ready[0])
        done.add(ready[0])
    return out


def read(s, order_):
    """Return (kind, place, extra): kind 'who' with the 0-based place, or 'gap' with the number of people between."""
    n = len(order_)
    m = re.search(r'between ([A-E]) and ([A-E])', s)
    if m:
        return ('gap', abs(order_.index(m.group(1)) - order_.index(m.group(2))) - 1, (m.group(1), m.group(2)))
    for word, i in [('tallest', n - 1), ('heaviest', n - 1), ('oldest', n - 1), ('highest', n - 1),
                    ('top floor', n - 1), ('top shelf', n - 1), ('latest', n - 1), ('last birthday', n - 1),
                    ('last month', n - 1), ('shortest', 0), ('lightest', 0), ('youngest', 0), ('lowest', 0),
                    ('bottom floor', 0), ('bottom shelf', 0), ('first in the queue', 0), ('earliest', 0),
                    ('first', 0)]:
        if word in s:
            return ('who', i, None)
    for word, i in [('third', 2), ('second', 1), ('fourth', 3)]:
        if word in s:
            return ('who', i, None)
    m = re.search(r'floor (\d)', s) or re.search(r'shelf (\d)', s)
    if m:
        return ('who', int(m.group(1)) - 1, None)
    return None


def axis(s):
    for en, as_ in AXIS:
        if en in s:
            return en, as_
    return 'order', 'ক্ৰম'
