#!/usr/bin/env python3
"""Memory-free consistency checks across the whole question corpus.

These rules never need a fact checked against a source. They only ask whether
the file contradicts itself, or whether the answer is already printed in the
stem. They catch a different class of defect from audit_file.py, which works
one question at a time.

Usage:
    python3 audit/crosscheck.py              # summary for all files
    python3 audit/crosscheck.py --file X     # one file
    python3 audit/crosscheck.py --show A     # list hits for rule A
"""
import argparse
import collections
import glob
import json
import re

YEAR = re.compile(r'\b(1[0-9]{3}|20[0-2][0-9])\b')
NEG = re.compile(r'\b(NOT|INCORRECT|FALSE|EXCEPT)\b')
# Lower-case negation only counts inside an exclusion frame ("which ... is not",
# "and not"); "whether a Bill is a Money Bill or not" and "not to proceed" are
# ordinary phrasing and must not be flagged.
# "and not" is dropped: it is a qualifier ("available to citizens and not to foreigners"), not the NOT-question that
# this rule is about.
NEG_LOWER = re.compile(r'\b(which|who|select|choose|identify|name)\b[^?]{0,60}\b(is|are|was|were)\s+not\b', re.I)
NEG_ANS = re.compile(r'\b(not|no|never|cannot|false|except)\b')
STOP = {'the', 'a', 'an', 'of', 'in', 'and', 'is', 'was', 'by', 'to', 'his', 'at', 'on', 'for', 'it', 'with'}


def norm(s):
    return re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 ]', ' ', str(s).lower())).strip()


def tokens(s):
    return set(norm(s).split()) - STOP


def correct_index(q):
    c = q['correct']
    return 'abcd'.index(c.lower()) if isinstance(c, str) else c


def options(q):
    if 'options_en' in q:
        return q['options_en'], q['options_as']
    o = q['options']
    if isinstance(o, dict):
        return o['en'], o['as']
    # figure-only options (a digit drawn inside an SVG) carry no text, so read the number out of the picture
    def text_of(x):
        if 'en' in x:
            return x['en']
        m = re.search(r'>([^<>]{1,20})</text>', x.get('fig', '') or '')
        return m.group(1).strip() if m else ''
    return [text_of(x) for x in o], [text_of(x) for x in o]


def stem(q):
    return q.get('question_en') or q['q']['en']


def answer(q):
    en, _ = options(q)
    return en[correct_index(q)]


def check_file(path):
    """Return a list of (rule, index, detail) for one file."""
    out = []
    try:
        d = json.load(open(path, encoding='utf8'))
    except Exception:
        return out
    qs = d if isinstance(d, list) else d['questions']
    for i, q in enumerate(qs):
        if 'correct' not in q or not ('options' in q or 'options_en' in q):
            continue
        s = stem(q)
        a = answer(q)
        en, _ = options(q)
        ns, na = norm(s), norm(a)

        # A selection row lists its options in the stem by construction ("find the odd one out: a, b, c, d"),
        # so the answer is bound to appear there and rule A says nothing about it.
        selection = len(en) >= 3 and all(norm(o) and norm(o) in ns for o in en)
        # A comparison chain asks "who is taller than whom", so every name it can answer with is named in the stem;
        # that is the shape of the question, not a leak.
        comparison = (bool(re.search(r'\bwho\b', s, re.I)) and ' than ' in s.lower()
                      and bool(re.fullmatch(r'[A-Za-z]+', str(a).strip())))
        # A word-formation row hands out the letters of one long word and asks which shorter word they spell, so the
        # answer is often a run of letters inside the stem. That is the puzzle, not a leak.
        formation = bool(re.search(r'can be formed', s, re.I))
        # A sentence-improvement row quotes the faulty sentence and asks which fragment repairs it, so the
        # repaired fragment is by construction a run inside the quoted sentence ("more taller" -> "taller",
        # "discussed about" -> "discussed"). That is the shape of the question, not a leak.
        improvement = bool(re.search(r'improve the sentence', s, re.I))
        # A paragraph-ordering row hands over the very sentences it asks the reader to rank ("arrange the sentences in
        # the correct order", "which sentence comes first"), so the answer is one of the sentences printed in the stem
        # by construction. That is the task, not a leak.
        # A blood-relation row states its facts with the same handful of kinship words it must answer with
        # ("B is the sister of C" can only be answered Sister or Brother), and a coded row has to define the very
        # relation it asks for ("'A - B' means A is the mother of B"). Printing the word is the chain, not the answer:
        # knowing that a symbol means "mother of" still leaves the reader to walk the chain.
        kinship = bool(re.search(r'\b(mother|father|sister|brother|son|daughter|wife|husband|uncle|aunt|'
                                 r'nephew|niece|cousin|grandfather|grandmother|grandson|granddaughter|'
                                 r'related to|brother-in-law|sister-in-law|daughter-in-law)\b', s, re.I))
        decoding = kinship and bool(re.search(r'\bmeans\b|\bis the (?:son|daughter|mother|father|sister|brother|'
                                             r'wife|husband) of\b|\bof my\b|\bmy (?:father|mother|brother|'
                                             r'sister|uncle|aunt)\b', s, re.I))
        ordering = bool(re.search(r'arrange the sentences in the correct order|which sentence comes|'
                                  r'immediately after this sentence|which pair of sentences', s, re.I))
        # A "which is greater: X or Y" row prints both candidates in the stem, so whichever one wins is already
        # written there. That is the shape of the question, not a leak.
        pair = bool(re.search(r'which (?:\w+ )?is (?:greater|larger|smaller)', s, re.I))
        # A comprehension row prints the passage it asks about, so its title, its summary and its "which sentence is
        # true" answer are phrases of the stem by construction. That is the task, not a leak.
        # A row that prints its own passage has the answer inside the stem by design: that is what reading
        # comprehension asks. Any such stem is exempt, whatever the question line says.
        comprehension = bool(re.match(r'\s*read the passage\b', s, re.I))
        # A plain substring hit is not a leak: "4 cm" sits inside "24 cm" and "8" inside "18". The match must stand
        # as a whole token, not continue a longer number or word.
        # A hyphenated compound is one word: the "East" of "North-East" is not the answer East being printed, so a
        # match that sits inside a compound is skipped and the rule looks at the next one.
        # The hyphen is kept for this test because a hyphenated compound is one word: the "East" of "North-East"
        # is not the answer East being printed in the stem.
        nsh = re.sub(r'\s+', ' ', re.sub(r'[^a-z0-9 -]', ' ', str(s).lower())).strip()
        token = re.search(r'(?<![\d\w-])' + re.escape(na) + r'(?![\d\w-])', nsh) if na else None
        if len(na) > 3 and token and not (selection or comparison or formation or improvement or ordering
                                     or comprehension or pair or decoding):
            out.append(('A', i, f'answer text is printed in the stem: {a}'))
        # Only a four-digit year in the answer is compared: "500 and 1000 rupee notes" is a correct answer to a stem
        # that mentions 2016, and the digits there are a denomination, not a year.
        # In a rupees sum a four-digit amount reads as a year to the pattern ("Rs 1800 sold at 10% profit" answers
        # 1980), so a stem that prices things in rupees is not compared as a year at all.
        money = bool(re.search(r'\bRs\b|%|per cent|percent', s))
        sy, ay = set(YEAR.findall(s)), {y for y in YEAR.findall(str(a)) if 1900 <= int(y) <= 2100}
        if sy and ay and not (sy & ay) and not money and 'trap' not in s.lower():
            out.append(('C', i, f'stem says {sorted(sy)} but answer says {sorted(ay)}: {a}'))
        # Options are compared case-sensitively: in punctuation and capitalisation
        # questions the case is the point, so folding it creates false duplicates.
        exact = [re.sub(r'\s+', ' ', o).strip() for o in en]
        if all('fig' in o for o in q.get('options', [])):
            # a figure option is identified by its picture: two mirror-image letters share the glyph
            # but not the drawing, so comparing the glyph alone would call them identical
            pics = [re.sub(r'\s+', ' ', o['fig']).strip() for o in q['options']]
            if len(pics) != len(set(pics)):
                out.append(('F', i, 'two options draw the same picture'))
        elif len(en) != len(set(exact)):
            out.append(('F', i, 'two options are word-for-word identical'))
        # "Which of the following is NOT a word in the Preamble?" must be answered with the word that fails, so a
        # positive-looking option is right whenever the sentence says so; the explanation is what settles it.
        negated_expl = bool(re.search(r'\b(not|no|never|cannot|absent|except)\b',
                                      str(q.get('explanation', {}).get('en', '')), re.I))
        # Rule E is about the "which of the following is NOT" shape; a negation that merely describes the subject
        # ("a Minister who is not a member ... must become one within") says nothing about the answer's polarity.
        not_question = bool(re.search(r'(which|all)\s+of\s+the\s+following|select\s+the|choose\s+the', s, re.I))
        if not_question and (NEG.search(s) or NEG_LOWER.search(s)) and not NEG_ANS.search(str(a)) and not negated_expl:
            out.append(('E', i, f'negative stem, answer reads positive: {a}'))
        # G: the explanation names an answer that is not the keyed option. A bank
        # can carry the right explanation next to the wrong key, and no other
        # check looks at both at once.
        ex = q.get('explanation')
        ex = ex.get('en', '') if isinstance(ex, dict) else (ex or '')
        m = re.search(r'the answer is\s+([^.;]+)', ex, re.I)
        if m:
            said, key = norm(m.group(1)), norm(a)
            if said and key and said not in key and key not in said:
                out.append(('G', i, f'explanation says "{m.group(1).strip()}" but the key is {a}'))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--file')
    ap.add_argument('--show')
    args = ap.parse_args()

    paths = [args.file] if args.file else sorted(glob.glob('data/content/**/*.json', recursive=True))
    totals = collections.Counter()
    hits = collections.defaultdict(list)

    for p in paths:
        for rule, i, detail in check_file(p):
            totals[rule] += 1
            hits[rule].append((p.split('/')[-1], i, detail))

    names = {'A': 'answer printed in stem', 'C': 'stem year vs answer year',
             'G': 'explanation names a different answer',
             'E': 'negative stem, positive answer',
             'F': 'duplicate option text'}
    for rule in sorted(names):
        print(f'{rule}. {names[rule]:<32} {totals[rule]}')

    if args.show:
        print()
        for f, i, detail in hits[args.show][:40]:
            print(f'  {f:<44} Q{i:<5} {detail[:90]}')


if __name__ == '__main__':
    main()
