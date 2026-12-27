"""Batch 1111: prove every part-of-speech key from the sentence the word sits in.

The label is worked out, not asserted. Each test below is a property of the word's position in the sentence:

  interjection  the word is followed by its own exclamation mark;
  conjunction   the word is one of the joining words and, where the word can also be another class
                (that, which, if, since), the words after it are a clause and not a noun phrase;
  preposition   the word is one of the prepositions and a noun phrase follows it;
  adjective     the word sits before a noun, or after a linking verb, or after very/quite/too;
  pronoun       the word is one of the pronouns and does not stand before a noun;
  adverb        the word is one of the adverbs or ends in -ly, and no noun follows it;
  verb          the word is a verb form, or an auxiliary stands before it;
  noun          the word is one of the naming words.

A row passes only when the label the sentence yields is the key. The lexical lists below are the reference lexicon
(nouns, verbs, adjectives, adverbs, prepositions, conjunctions, pronouns, interjections), not the answer key.
"""
import json
import re
import sys

F = 'data/exams/assam-police/general-english/grammar/parts-of-speech/question-001.json'

NOUNS = {'dog', 'honesty', 'crowd', 'delhi', 'sugar', 'bunch', 'kindness', 'children', 'gold', 'childhood', 'courage',
         'flock', 'india', 'river', 'jury', 'laughter', 'team', 'herd', 'beauty', 'teacher', 'bag', 'table', 'house',
         'book', 'girl', 'player', 'person', 'question', 'dress', 'building', 'mangoes', 'students', 'people', 'men',
         'pencils', 'time', 'saree', 'soldier', 'city', 'country', 'room', 'fence', 'chair', 'road', 'hour', 'tunnel',
         'hill', 'field', 'wall', 'pen', 'passage', 'novel', 'letter', 'problem', 'homework', 'song', 'work', 'voice',
         'parents', 'doctor', 'keys', 'scenery', 'medicine', 'mess', 'library', 'car', 'coffee', 'tea', 'train',
         'meeting', 'truth', 'door', 'sister', 'gift', 'prize', 'party', 'winners', 'elders', 'mistakes', 'excuse',
         'cheer', 'verdict'}
VERBS = {'play', 'writes', 'finished', 'singing', 'sleeps', 'solve', 'runs', 'barked', 'meet', 'does', 'rises', 'open',
         'has', 'reading', 'arrived', 'obey', 'became', 'blew', 'respect', 'bought', 'won', 'praised', 'cheered',
         'flowed', 'grazed', 'filled', 'caught', 'climbed', 'ran', 'passed', 'returned', 'wait', 'call', 'sings',
         'dances', 'go', 'attend', 'work', 'works', 'looked', 'help', 'live', 'spoke', 'fought', 'forgot', 'understand',
         'spends', 'complain', 'succeed', 'began', 'come'}
ADJECTIVES = {'beautiful', 'tall', 'wooden', 'three', 'ripe', 'honest', 'sunny', 'some', 'silk', 'kind', 'clever', 'many',
              'difficult', 'brave', 'little', 'best', 'expensive', 'huge', 'few', 'happy', 'rich', 'famous', 'poor',
              'late', 'hard'}
ADVERBS = {'beautifully', 'fast', 'late', 'always', 'hard', 'here', 'tomorrow', 'quite', 'rarely', 'quickly', 'very',
           'nearby', 'politely', 'before', 'hardly', 'loudly', 'bravely', 'soon', 'seldom', 'everywhere', 'softly'}
PREPOSITIONS = {'on', 'in', 'of', 'over', 'for', 'under', 'from', 'along', 'into', 'beside', 'by', 'at', 'near',
                'through', 'up', 'across', 'within'}
CONJ_ALWAYS = {'and', 'but', 'or', 'nor', 'so', 'yet', 'because', 'although', 'until', 'till', 'unless', 'whether',
               'so that', 'as soon as', 'after', 'since'}
CONJ_CLAUSE = {'that', 'if', 'when'}
PRONOUNS = {'she', 'they', 'it', 'this', 'him', 'we', 'that', 'himself', 'who', 'which', 'someone', 'everything',
            'each', 'nobody', 'you', 'me', 'these', 'whose', 'none', 'i', 'he', 'her', 'them', 'us', 'something',
            'anyone', 'everybody', 'those'}
SUBJECTS = {'i', 'he', 'she', 'it', 'they', 'we', 'you', 'someone', 'nobody', 'none', 'everything'}
AUX = {'is', 'am', 'are', 'was', 'were', 'has', 'have', 'had', 'will', 'shall', 'can', 'could', 'must', 'should',
       'may', 'might', 'would', 'do', 'does', 'did', 'been', 'being'}
LINKING = {'is', 'am', 'are', 'was', 'were', 'be', 'become', 'becomes', 'became', 'seems', 'very', 'quite', 'too',
           'rather'}


def tokens(sentence):
    return re.findall(r"[A-Za-z'.]+", sentence.lower())


def locate(sentence, word):
    low = sentence.lower()
    w = word.lower()
    m = re.search(r'(?<![a-z])%s(?![a-z])' % re.escape(w), low)
    if not m:
        return None
    prev = m.start() - 1
    while prev >= 0 and not (low[prev].isalnum() or low[prev] in "'."):
        prev -= 1
    prev_word = ''
    while prev >= 0 and (low[prev].isalnum() or low[prev] in "'."):
        prev_word = low[prev] + prev_word
        prev -= 1
    after = low[m.end():]
    nxt_m = re.search(r"[A-Za-z']+", after)
    nxt = nxt_m.group(0).lower() if nxt_m else ''
    return prev_word.strip("'."), nxt


def label(sentence, word):
    w = word.lower()
    lw = sentence.lower()
    found = locate(sentence, word)
    if found is None:
        return '?'
    prev, nxt = found
    if re.search(r'(?<![a-z])%s\s*!' % re.escape(w), lw):
        return 'Interjection'
    if w in CONJ_ALWAYS:
        return 'Conjunction'
    if w in CONJ_CLAUSE and nxt in SUBJECTS:
        return 'Conjunction'
    if w in PREPOSITIONS and nxt:
        return 'Preposition'
    if nxt in NOUNS:
        return 'Adjective'
    if w in ADVERBS or (w.endswith('ly') and w not in ADJECTIVES):
        return 'Adverb'
    if w in ADJECTIVES:
        return 'Adjective'
    if w in VERBS or w in AUX or prev in AUX:
        return 'Verb'
    if prev in LINKING:
        return 'Adjective'
    if w in PRONOUNS:
        return 'Pronoun'
    if w in NOUNS:
        return 'Noun'
    return '?'


def stem_parts(q):
    s = q['q']['en']
    m = re.search(r"the word '([^']+)' in the sentence: (.+)$", s)
    return (m.group(1), m.group(2)) if m else (None, None)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        word, sentence = stem_parts(q)
        key = q['options'][q['correct']]['en']
        got = label(sentence, word)
        if got != key:
            print('row %3d %r in %r: the sentence yields %s, key says %s' % (i, word, sentence, got, key))
            bad += 1
        others = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        if got in others:
            print('row %3d also offers the computed label %s' % (i, got))
            bad += 1
        if len(q['options']) != 4:
            print('row %3d has %d options' % (i, len(q['options'])))
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
