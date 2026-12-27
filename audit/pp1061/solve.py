"""Batch 1061: seat the five/six people of a seating row from its own statements, then answer the question asked."""
import re

WHO = re.compile(r'Who sits|Which person|How many people')


def layout(s):
    """Return (kind, order or ring) where kind is 'row' (left to right) or 'ring' (clockwise left-neighbour chain)."""
    names = sorted(set(re.findall(r'\b([A-F])\b', s)))
    if 'circular' in s:
        nxt = {}
        for a, b in re.findall(r'([A-F]) sits immediately to the left of ([A-F])', s):
            nxt[a] = b
        if len(nxt) < len(names):
            return None
        start = names[0]
        ring = [start]
        cur = nxt[start]
        while cur != start and len(ring) <= len(names):
            ring.append(cur)
            cur = nxt[cur]
        return ('ring', ring) if len(ring) == len(names) else None
    need = {n: set() for n in names}
    for a, b in re.findall(r'([A-F]) sits somewhere to the left of ([A-F])', s):
        need[b].add(a)
    for a, b in re.findall(r'([A-F]) sits immediately to the left of ([A-F])', s):
        need[b].add(a)
    out, done = [], set()
    while len(out) < len(names):
        ready = [n for n in names if n not in done and need[n] <= done]
        if not ready:
            return None
        out.append(ready[0])
        done.add(ready[0])
    return ('row', out)


def answer(s, lay):
    kind, seq = lay
    n = len(seq)
    tail = s.split('. ')[-1]
    m = re.search(r'How many people sit between ([A-F]) and ([A-F])', tail)
    if m:
        a, b = seq.index(m.group(1)), seq.index(m.group(2))
        return 'gap', abs(a - b) - 1, (m.group(1), m.group(2))
    m = re.search(r'exactly between ([A-F]) and ([A-F])', tail)
    if m:
        a, b = sorted((seq.index(m.group(1)), seq.index(m.group(2))))
        return 'who', seq[(a + b) // 2], (m.group(1), m.group(2))
    m = re.search(r'Who sits opposite ([A-F])', tail)
    if m:
        return 'who', seq[(seq.index(m.group(1)) + n // 2) % n], m.group(1)
    m = re.search(r'Who sits (immediately|second) to the (left|right) of ([A-F])', tail)
    if m:
        step = 1 if m.group(1) == 'immediately' else 2
        i = seq.index(m.group(3))
        j = (i - step) % n if m.group(2) == 'left' else (i + step) % n
        return 'who', seq[j], (m.group(3), m.group(1) + ' ' + m.group(2))
    m = re.search(r'Who sits (third|second) from the (left|right)', tail)
    if m:
        step = 3 if m.group(1) == 'third' else 2
        return 'who', seq[step - 1] if m.group(2) == 'left' else seq[n - step], (m.group(1), m.group(2))
    if 'extreme left' in tail:
        return 'who', seq[0], 'left end'
    if 'extreme right' in tail:
        return 'who', seq[-1], 'right end'
    return None
