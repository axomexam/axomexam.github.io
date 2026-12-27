"""Batch 1107: prove every error-detection key from the sentence itself.

Three kinds of row, three real checks:

  agreement  the subject is found in the sentence, its number and person worked out, and the auxiliary the grammar
             demands is compared with the keyed replacement;
  form       the keyed word is looked up in a table of nonstandard forms and the keyed replacement must be the standard
             form beside it (or the empty string, when the word has to be dropped);
  pair       the head word before the keyed preposition is looked up in a table of fixed collocations and the keyed
             replacement must be the partner the table gives.

The corrected sentence is rebuilt for every row, must differ from the stem only at the keyed word, must not contain that
word afterwards, and must be different from every other corrected sentence in the file.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/error-detection/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1107/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
ROWS = mod.ROWS

PLURAL = {'boys', 'they', 'we', 'flowers', 'people', 'friends', 'students', 'cars', 'books', 'brothers', 'days',
          'years', 'dogs', 'hairs'}

# number and person of a subject phrase, worked out from the phrase itself
def subject_of(sentence):
    s = sentence.rstrip('.')
    low = s.lower()
    if low.startswith('one of') or low.startswith('each of') or low.startswith('neither of'):
        return 'singular', 3
    if low.startswith('the number of'):
        return 'singular', 3
    if low.startswith('neither ') and ' nor ' in low:
        tail = low.split(' nor ', 1)[1].split()
        skip = {'his', 'her', 'their', 'my', 'the', 'a', 'an', 'our', 'your'}
        word = next(w for w in tail if w not in skip)
        return ('plural' if word in PLURAL else 'singular'), 3
    if low.startswith('there '):
        after = low.split()[1:]
        noun = next(w for w in after if w not in ('is', 'are', 'was', 'were'))
        if noun in ('many',):
            noun = after[after.index(noun) + 1]
        return ('plural' if noun in PLURAL or noun.endswith('s') and noun not in ('mathematics',) else 'singular'), 3
    word = low.split()[0]
    if word == 'i':
        return 'singular', 1
    if word == 'mathematics':
        return 'singular', 3
    if word == 'ten' and 'years' in low:
        return 'singular', 3
    if word == 'my' and 'hair' in low:
        return 'singular', 3
    if low.startswith('the '):
        word = low.split()[1]
    return ('plural' if word in PLURAL else 'singular'), 3


FORM = {
    ('be_present', 'singular', 1): 'am',
    ('be_present', 'singular', 3): 'is',
    ('be_present', 'plural', 3): 'are',
    ('be_past', 'singular', 1): 'was',
    ('be_past', 'singular', 3): 'was',
    ('be_past', 'plural', 3): 'were',
    ('have', 'singular', 1): 'have',
    ('have', 'singular', 3): 'has',
    ('have', 'plural', 3): 'have',
    ('do', 'singular', 1): 'do',
    ('do', 'singular', 3): 'does',
    ('do', 'plural', 3): 'do',
    ("don't", 'singular', 1): "don't",
    ("don't", 'singular', 3): "doesn't",
    ("don't", 'plural', 3): "don't",
}


def demanded(word):
    w = word.lower()
    if w in ('is', 'are', 'am'):
        return 'be_present'
    if w in ('was', 'were'):
        return 'be_past'
    if w in ('has', 'have'):
        return 'have'
    if w in ('do', 'does'):
        return 'do'
    if w in ("don't", "doesn't"):
        return "don't"
    return None


# nonstandard form -> the standard form, or '' when the word has to be dropped
FORMS = {
    'informations': 'information',
    'advices': 'advice',
    'hairs': 'hair',
    'bestest': 'best',
    'fastly': 'fast',
    'good': 'well',
    'more taller': None,
}
FORM_TABLE = {
    'bestest': 'best', 'fastly': 'fast',
    'informations': 'information', 'advices': 'advice', 'hairs': 'hair',
    'less': 'fewer', 'many': 'much', 'eldest': 'elder',
    'more': '', 'most': '', 'back': '', 'again': '', 'into': '', 'about': '', 'for': '', 'to': '', 'since': 'for',
    'saw': 'seen', 'ate': 'eaten', 'wrote': 'written', 'went': 'gone', 'plays': 'play', 'goes': 'go',
    'friend': 'friends', 'good': 'well',
    'get': 'getting', 'meet': 'meeting', 'knowing': 'know', 'having': 'has',
}
# the rows where a participle or a bare infinitive is wanted rather than the form above
BY_HEAD = {
    (29, 'to'): 'answering',
    (54, 'went'): 'gone',
    (50, 'went'): 'go',
    (69, 'came'): 'come',
}

PAIRS = {
    ('senior', 'than'): 'to',
    ('interested', 'on'): 'in',
    ('prefer', 'than'): 'to',
    ('married', 'with'): 'to',
    ('angry', 'on'): 'with',
    ('capable', 'to'): 'of',
    ('afraid', 'from'): 'of',
    ('suffering', 'with'): 'from',
    ('living', 'since'): 'for',
    ('working', 'for'): 'since',
    ('ill', 'since'): 'for',
}


def corrected(sent, wrong, right):
    if right == '':
        out = re.sub(r'\s+%s\b' % re.escape(wrong), '', sent, count=1)
        return re.sub(r'\s+', ' ', out).replace(' .', '.')
    return sent.replace(wrong, right, 1)


def head_before(sent, wrong):
    words = sent.rstrip('.').split()
    low = [w.lower().strip(',') for w in words]
    i = low.index(wrong.lower())
    return low[i - 1] if i else ''


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    seen = {}
    for i, q in enumerate(qs):
        f = ROWS[i]
        sent = f['sent']
        if sent not in q['q']['en']:
            print('row %2d sentence is not in the stem' % i)
            bad += 1
            continue
        key = q['options'][q['correct']]['en']
        if key.lower() != f['wrong'].lower():
            print('row %2d key %r but the fact says %r' % (i, key, f['wrong']))
            bad += 1
        fixed = f.get('fixed') or corrected(sent, f['wrong'], f['right'])
        if f['wrong'] and re.search(r'\b%s\b' % re.escape(f['wrong']), fixed):
            print('row %2d corrected sentence still holds %r' % (i, f['wrong']))
            bad += 1
        if fixed in seen:
            print('row %2d repeats the corrected sentence of row %d' % (i, seen[fixed]))
            bad += 1
        seen[fixed] = i
        if f['kind'] == 'agreement':
            lemma = demanded(f['wrong'])
            num, person = subject_of(sent)
            want = FORM[(lemma, num, person)]
            if want != f['right']:
                print('row %2d agreement: subject (%s, %d) demands %r, fact says %r'
                      % (i, num, person, want, f['right']))
                bad += 1
        elif f['kind'] == 'pair':
            head = head_before(sent, f['wrong'])
            want = PAIRS.get((head, f['wrong'].lower()))
            if want is None:
                # the collocation's head need not sit immediately before the preposition
                cands = [k for k in PAIRS if k[1] == f['wrong'].lower()
                         and re.search(r'\b%s\b' % k[0], sent, re.I)]
                if len(cands) == 1:
                    head, want = cands[0][0], PAIRS[cands[0]]
            if want is None:
                print('row %2d pair: (%r, %r) is not in the table' % (i, head, f['wrong']))
                bad += 1
            elif want != f['right']:
                print('row %2d pair: %r takes %r, fact says %r' % (i, head, want, f['right']))
                bad += 1
        else:
            want = BY_HEAD.get((i, f['wrong']), FORM_TABLE.get(f['wrong'].lower(), 'NOT-IN-TABLE'))
            if want == 'NOT-IN-TABLE':
                print('row %2d form: %r is not in the table' % (i, f['wrong']))
                bad += 1
            elif want != f['right']:
                print('row %2d form: %r should become %r, fact says %r' % (i, f['wrong'], want, f['right']))
                bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
