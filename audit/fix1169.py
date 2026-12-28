"""Batch 1169: rows where the past or the other number was also grammatical.

Two repairs:
  * the plain present-tense rows get "(simple present)" in the instruction, so the past form no longer fits;
  * where the key is a form of be or have, the option carrying the same subject but the other tense is replaced,
    because "The news was shocking" is as correct as "The news is shocking".
"""

PAIR = {'is': 'was', 'was': 'is', 'are': 'were', 'were': 'are', 'has': 'had', 'had': 'has', 'have': 'had'}
PRESENT_ROWS = set(range(3, 43)) | {49, 57}
WRONG = ['have', 'are', 'is', 'had', 'were', 'was', 'be']


def repairs(qs):
    out = {}
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        partner = PAIR.get(key)
        if not partner:
            continue
        hits = [j for j, o in enumerate(q['options']) if o['en'] == partner and j != q['correct']]
        if not hits:
            continue
        used = {o['en'] for o in q['options']}
        new = next(w for w in WRONG if w not in used)
        out[i] = (partner, new)
    return out

STEM = {
 45: 'Choose the correct verb: Each of the boys ___ a ticket.',
}
