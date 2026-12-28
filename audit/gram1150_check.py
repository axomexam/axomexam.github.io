"""Batch 1150: derive the answer of every row from its rule and compare with the printed key."""
import json
import re
import sys

F = 'data/exams/dhs-dme-grade-4/general-english/grammar/question-001.json'
DEG = {'far': ('farther', 'farthest'), 'many': ('more', 'most'), 'good': ('better', 'best'),
       'little': ('less', 'least'), 'bad': ('worse', 'worst')}
PLURAL = {'datum': 'data', 'tooth': 'teeth', 'cactus': 'cacti', 'ox': 'oxen'}
ABSTRACT = {'free': 'freedom', 'know': 'knowledge'}
COLLECTIVE = {'lions': 'pride', 'bees': 'swarm', 'stars': 'constellation'}
# rows whose answer is fixed by the transformation or the agreement rule, written out from the rule
EXPECT = {
 1: 'who', 2: 'which', 3: 'himself', 4: 'ours', 7: 'on', 8: 'or', 9: 'were', 10: 'had finished',
 11: 'has been teaching', 12: 'My pen was stolen.', 13: 'She is singing the song.',
 14: 'She said that she would come the next day.', 15: 'May', 16: 'do they', 17: 'would have',
 18: 'She is taller than her sister.', 19: 'an', 20: 'The', 25: 'Whose', 26: 'whose', 27: 'themselves',
 28: 'me', 31: 'with', 32: 'over', 33: 'but', 34: 'is', 35: 'will have completed', 36: 'is crying',
 37: 'The wall is being painted.', 38: 'He has done the work.', 39: 'The teacher told me to open the door.',
 40: 'could', 41: 'shall we', 42: 'melts', 43: 'One of my friends is a doctor.', 44: 'an', 45: 'No article',
 50: 'myself', 51: 'whom', 52: 'Each', 53: 'his', 56: 'since', 57: 'to', 58: 'Although', 59: 'is',
 60: 'had written', 61: 'have lived', 62: 'The lesson will be explained by the teacher.',
 63: 'The police caught the thief.', 64: 'He said that he had finished his work.', 65: 'must',
 66: "can't he", 67: 'will', 68: 'He is senior to me.',
}


def derive(i, stem):
    m = re.search(r"(?:comparative|superlative) degree of '([a-z]+)'", stem)
    if m:
        return DEG[m.group(1)][0 if 'comparative' in stem else 1]
    m = re.search(r"The plural of '([a-z]+)'", stem)
    if m:
        return PLURAL[m.group(1)]
    m = re.search(r"The abstract noun of '([a-z]+)'", stem)
    if m:
        return ABSTRACT[m.group(1)]
    m = re.search(r'group of ([a-z]+)', stem)
    if m:
        return COLLECTIVE[m.group(1)]
    return EXPECT.get(i)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        want = derive(i, q['q']['en'])
        if want is None:
            bad.append((i, q['q']['en'][:60], key, 'NO RULE'))
        elif want != key:
            bad.append((i, q['q']['en'][:60], key, want))
    print('rows', len(qs), 'mismatch', len(bad))
    for b in bad:
        print('  ', b)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
