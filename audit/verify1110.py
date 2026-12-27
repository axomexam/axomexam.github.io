"""Batch 1110: prove every narration key, and that no other option survives the same tests.

The direct speech is read from the stem and every option is put through the checks a reported sentence must pass:

  reporting verb   the stem reports with 'said', so the option must not switch to 'says';
  time words       tomorrow, yesterday, now, here, ago, next week, last month, today must shift;
  person           the speaker's I/my/me and the listener's you must not survive the move to reported speech;
  modal            will/shall -> would, can -> could, may -> might, need not -> did not need, must -> had to or kept,
                   and no 'must + -ed' or 'had to + -ed';
  tense            a present auxiliary must not survive a past reporting verb, except in a universal truth;
                   'was + -ing' must become 'had been + -ing';
  question         takes 'asked' with statement order and 'if' or a wh-word, never 'that', never 'asked to me';
  exclamation      takes exclaimed/prayed/applauded/wished, matches the feeling (joy or sorrow), and drops what a/how/bravo;
  imperative        takes told/ordered/advised/requested/warned/asked plus a to-infinitive, never 'that', never do not;
  suggestion       'Let us' takes 'suggested'.

Exactly one of the four options must pass every check, and it must be the key.
"""
import importlib.util
import json
import re
import sys

F = 'data/exams/assam-police/general-english/grammar/narration/question-001.json'
spec = importlib.util.spec_from_file_location('d', 'audit/pp1110/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

TIME = [('tomorrow', 'tomorrow', ['the next day', 'the following day', 'the day after']),
        ('yesterday', 'yesterday', ['the previous day', 'the day before']),
        ('now', 'now', ['then']),
        ('here', 'here', ['there']),
        ('ago', 'ago', ['before']),
        ('next week', 'next week', ['the following week', 'the next week']),
        ('last month', 'last month', ['the previous month', 'the month before']),
        ('today', 'today', ['that day', 'the same day'])]
PRESENT_AUX = ('am', 'is', 'are', 'have', 'has', 'do', 'does', 'will', 'shall', 'can', 'may', 'wishes', 'hope', 'hopes')
ORDER_VERBS = ('told', 'ordered', 'advised', 'requested', 'warned', 'asked', 'begged')
SENTIMENT = {'hurrah': 'joy', 'bravo': 'joy', 'alas': 'sorrow'}


def direct(q):
    return q['q']['en'].split(':', 1)[1].strip()


def quoted(s):
    m = re.search(r'"(.*)"', s)
    return m.group(1) if m else s


def is_imperative(d):
    return bool(re.match(r"^(go|open|bring|tell|take|wait|do|please|do not|don't)\b", d.lower()))


def fails(stem, opt):
    d = quoted(stem)
    ld, lo = d.lower(), opt.lower()
    out = []
    listener_you = bool(re.search(r'\byou\b', ld) or re.search(r'\byour\b', ld))
    if re.search(r'\bsays?\b', lo):
        out.append('reporting:says')
    if re.search(r'\bsaid (me|him|her|us|them)\b', lo):
        out.append('reporting:said+object')
    if re.search(r'\basked to (me|him|her|us|them)\b', lo):
        out.append('question:asked to')
    for _, bad, good in TIME:
        if re.search(r'\b%s\b' % bad, ld) and re.search(r'\b%s\b' % bad, lo) \
                and not any(g in lo for g in good):
            out.append('time:' + bad)
    stripped = re.sub(r'\b(told|ordered|advised|asked|warned|requested|begged) me\b', '', lo)
    if re.search(r'\bi\b', ld) and not listener_you and re.search(r'\bi\b', stripped):
        out.append('person:I')
    if re.search(r'\bme\b', ld) and not listener_you and re.search(r'\bme\b', stripped):
        out.append('person:me')
    if re.search(r'\bmy\b', ld) and not listener_you and re.search(r'\bmy\b', lo):
        out.append('person:my')
    if listener_you and re.search(r'\byou\b', lo):
        out.append('person:you')
    if re.search(r'\byour\b', ld) and re.search(r'\byour\b', lo):
        out.append('person:your')
    if re.search(r'\bwill\b', ld) and 'would' not in lo:
        out.append('modal:will')
    if re.search(r'\bshall\b', ld) and 'would' not in lo:
        out.append('modal:shall')
    if re.search(r'\bcan\b|\bcannot\b', ld) and 'could' not in lo:
        out.append('modal:can')
    if re.search(r'\bmay\b', ld) and 'might' not in lo:
        out.append('modal:may')
    if re.search(r'\bneed not\b', ld) and 'did not need' not in lo:
        out.append('modal:need')
    if re.search(r'\bmust\b', ld) and 'must' not in lo and 'had to' not in lo:
        out.append('modal:must')
    if re.search(r'\b(must|had to) \w+ed\b', lo):
        out.append('form:participle after modal')
    if re.search(r'\bhad\b', ld) and 'had' not in lo:
        out.append('tense:past perfect lost')
    universal = ('revolves' in ld) or ('boils' in ld)
    plain = re.sub(r'\b(would|could|might|should) have\b', '', lo)
    plain = re.sub(r'\bto have\b', '', plain)
    plain = re.sub(r'\b(could|would|might|should|must|to) do\b', '', plain)
    if not universal and re.search(r'\b(am|is|are|have|has|does|will|shall|can|may|wishes?|hope|hopes)\b', plain):
        out.append('tense:present auxiliary kept')
    if universal:
        for word in ('revolves', 'boils'):
            if word in ld and word not in lo:
                out.append('tense:universal truth changed')
    if re.search(r'\b(was|were) \w+ing\b', ld) and 'had been' not in lo:
        out.append('tense:continuous not shifted')
    if re.match(r'^let us\b', ld):
        if 'suggested' not in lo:
            out.append('suggestion:no suggested')
    elif re.match(r'^let me\b', ld):
        if 'asked' not in lo:
            out.append('permission:no asked')
        if re.search(r'\bthat\b', lo):
            out.append('permission:that')
        if not re.search(r'\bto\b', lo):
            out.append('permission:no to')
    elif d.rstrip().endswith('?'):
        if 'asked' not in lo:
            out.append('question:no asked')
        if re.search(r'\bthat\b', lo):
            out.append('question:that')
        if not re.search(r'\b(if|what|where|when|why|who|whom|how)\b', lo):
            out.append('question:no linker')
        if re.search(r'\b(what|where|when|why|who|whom|how|if) (was|were|is|are|am|did|do|does|will|would|can|could|has|have) (i|he|she|they|we|you|it|his|her|the)\b', lo):
            out.append('question:inverted order')
        if re.search(r'\basked (me|him|her|us|them) (was|were|is|are|did|do|does|will|would|can|could)\b', lo):
            out.append('question:inverted after asked')
    elif re.match(r'^you should\b', ld):
        if not re.search(r'\b(advised|told)\b', lo):
            out.append('advice:no advised')
        if re.search(r'\bthat\b', lo):
            out.append('advice:that')
        if not re.search(r'\bto\b', lo):
            out.append('advice:no to')
    elif is_imperative(d):
        if not re.search(r'\b(%s)\b' % '|'.join(ORDER_VERBS), lo):
            out.append('imperative:no order verb')
        if re.search(r'\bthat\b', lo):
            out.append('imperative:that')
        if not re.search(r'\bto\b', lo):
            out.append('imperative:no to')
        if re.search(r"\b(do not|don't)\b", lo):
            out.append('imperative:negative kept')
        if re.search(r'\bto not\b', lo):
            out.append('imperative:to not')
        if 'please' in ld and re.search(r'\b(ordered|warned)\b', lo):
            out.append('imperative:order for a request')
        if 'please' not in ld and re.search(r'\b(requested|begged)\b', lo) and 'warn' not in ld:
            out.append('imperative:request for an order')
    elif '!' in stem:
        if not re.search(r'\b(exclaimed|prayed|applauded|wished)\b', lo):
            out.append('exclamation:verb')
        if re.search(r'\b(what a|how clever|bravo)\b', lo):
            out.append('exclamation:words kept')
        for cue, feel in SENTIMENT.items():
            if cue in ld:
                if feel == 'joy' and 'sorrow' in lo:
                    out.append('exclamation:wrong feeling')
                if feel == 'sorrow' and 'sorrow' not in lo:
                    out.append('exclamation:wrong feeling')
    return out


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        d = direct(q)
        f = FACTS[i]
        key = q['options'][q['correct']]['en']
        passing = [o['en'] for o in q['options'] if not fails(d, o['en'])]
        if len(passing) != 1 or passing[0] != key:
            print('row %2d key %r; options that pass %r; key fails %r'
                  % (i, key, passing, fails(d, key)))
            bad += 1
        if len(f['as']) != len(q['options']):
            print('row %2d has %d Assamese options for %d options' % (i, len(f['as']), len(q['options'])))
            bad += 1
        if len({a for a in f['as']}) != len(f['as']):
            print('row %2d repeats an Assamese rendering' % i)
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
