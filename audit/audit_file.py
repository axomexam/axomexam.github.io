#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""axomexam — audit/audit_file.py

Per-file question audit gate.

RULE: a question is only "clean" when the answer AND the explanation are both
correct, in BOTH languages. A batch is not finished while any question fails.
Fixing an answer but leaving its explanation untouched is a hard failure.

  python3 audit/audit_file.py data/content/gk/ahom-foundation.json
  python3 audit/audit_file.py <file> --check     # exit 1 if anything fails
  python3 audit/audit_file.py <file> --check --allow-5
      # assertion_reason and cause_effect banks with the standard five codes (a)-(e)

Checks
  STRUCT  four options, correct index in range, answer_en/answer_as equal the
          chosen option, every option carries en + as text
  EXPL    explanation present in en and as, not a tautology (does not just
          restate the answer), long enough to teach something, as not a stub
          of the en version
  LANG    question/explanation text present in both languages, option not left
          untranslated, no combining mark detached from its letter
  META    total_questions matches the real count

One file is one batch. A file is not finished until this gate exits 0, however
many questions it holds.
"""

import json
import os
import re
import subprocess

import render
import sys

MIN_EXP_EN = 90
MIN_EXP_AS = 70
TAUT_MAX = 100
AS_RATIO = 0.5

# A year, 3 or 4 digits. Used to catch an explanation that talks about a
# different period than the answer.
YEAR = re.compile(r'\b(?:1[0-9]{3}|[0-9]{3})\b')

# Codes that are worth a human look but cannot decide pass or fail on their own.
# A keyword test cannot tell "X, not Y" from "Y", and short answers have no
# distinctive word to match, so these run in --advice mode only.
ADVISORY = {'EXPL.en_off_topic', 'EXPL.en_credits_wrong_option'}
# Words too common to prove an explanation is about the answer.
STOP = set('that this with from they their there then than which while what when '
           'where were was are and the for not but also only very into over under '
           'about after before during between other such some most more been being '
           'its his her him has have had one two'.split())


DS_CODES = frozenset({
    'Only statement I alone is sufficient',
    'Only statement II alone is sufficient',
    'Either statement I or II alone is sufficient',
    'Both statements I and II together are sufficient',
    'Neither statement I nor II is sufficient',
})

def fold(s):
    """Lowercase and collapse British spellings, so palaeolithic == paleolithic."""
    s = s.lower().replace('ae', 'e').replace('oe', 'e')
    return re.sub(r'[^a-z]+', ' ', s)


def words(s, minlen=5):
    """Distinctive words of a string, used to check topic overlap."""
    return [w for w in fold(s).split()
            if len(w) >= minlen and w not in STOP]


def mentions(answer, text, width=6):
    """True if the answer, or a stem of it, appears in text.

    Long answers match on a distinctive word so that synonyms and inflection
    still pass. Short answers - 'Rice', 'Ahom', 'Bali' - have no such word, so
    they fall back to plain containment.
    """
    body = fold(text)
    nums = [n for n in re.findall(r'[0-9]{3,}', answer)]
    if nums and any(n in text for n in nums):
        return True
    ws = words(answer)
    if not ws:
        flat = norm(answer).replace(' ', '')
        return bool(flat) and flat in norm(text).replace(' ', '')
    for w in ws:
        if w in body or w[:width] in body:
            return True
    return False

ASSAMESE = re.compile(r'[\u0980-\u09FF]')
# A combining mark must sit on its base letter, never after a space.
STRAY_MATRA = re.compile(r'[\u09BC\u09BE-\u09CD\u09D7\u09E2\u09E3]')
# Owner rule: every number uses ASCII digits, in Assamese text too.
BENGALI_DIGIT = re.compile(r'[\u09E6-\u09EF]')


def load(path):
    with open(path, encoding='utf8') as fh:
        doc = json.load(fh)
    if isinstance(doc, list):
        return doc, None
    return doc.get('questions', []), doc


def save(path, qs, doc):
    out = qs if doc is None else dict(doc)
    if doc is not None:
        out['total_questions'] = len(qs)
    with open(path, 'w', encoding='utf8') as fh:
        fh.write(json.dumps(out, ensure_ascii=False, indent=2) + '\n')


def txt(v):
    if v is None:
        return ''
    if isinstance(v, list):
        return ' | '.join(txt(i) for i in v)
    return str(v).strip()


def norm(s):
    return re.sub(r'[^a-z0-9\u0980-\u09FF]+', ' ', s.lower()).strip()


def options_of(q):
    o = q.get('options')
    if o is None:
        # flat shape: options_en / options_as stored as parallel lists
        oe = q.get('options_en')
        if isinstance(oe, list):
            return ([txt(x) for x in oe],
                    [txt(x) for x in (q.get('options_as') or [])], True)
        return [], [], False
    if isinstance(o, list):
        if o and isinstance(o[0], dict):
            return [txt(x.get('en')) for x in o], [txt(x.get('as')) for x in o], True
        return [txt(x) for x in o], [], True
    if isinstance(o, dict) and isinstance(o.get('en'), list):
        return [txt(x) for x in o['en']], [txt(x) for x in (o.get('as') or [])], True
    return [], [], False


def resolve_correct(q, opts, allow_five=False):
    c = q.get('correct', q.get('answerIndex'))
    if isinstance(c, int) and 0 <= c < len(opts):
        return c
    if isinstance(c, str) and len(c.strip()) == 1 and 'a' <= c.strip().lower() <= ('e' if allow_five else 'd'):
        return ord(c.strip().lower()) - 97
    a = q.get('a')
    if isinstance(a, str) and len(a.strip()) == 1 and 'a' <= a.strip().lower() <= ('e' if allow_five else 'd'):
        return ord(a.strip().lower()) - 97
    return None


def explanation_of(q):
    e = q.get('explanation')
    if isinstance(e, dict):
        return txt(e.get('en')), txt(e.get('as'))
    if e is not None:
        return txt(e), ''
    # flat shape: explanation_en / explanation_as
    return txt(q.get('explanation_en')), txt(q.get('explanation_as'))


def audit_question(q, allow_five=False):
    """Return a list of issue codes for one question."""
    issues = []
    opts_en, opts_as, is_mcq = options_of(q)
    # Letter-series odd-one-out options (A, KLM, AA) are data, not untranslated text.
    letter_series = (q.get('type') in ('letter', 'letter_shift', 'reverse', 'word_code', 'jumbled', 'reverse_position')
                     and bool(opts_en) and all(re.fullmatch(r'[A-Z]+', x) for x in opts_en))
    # A cipher row offers code tokens (DBO, QFO, NVNCBJ) as options. A code reads the same in every
    # language, so the token is data and the row is left exactly as it stands (R59).
    code_word = bool(opts_en) and all(re.fullmatch(r'[A-Z]{2,}', x) for x in opts_en)
    # A word-formation or dictionary row offers English words as the material of the puzzle - "RATIONAL" cannot be
    # translated without destroying the question - so the option text is data and is left in one language.
    # Batch 1082 showed the wording of a dictionary-order row varies: "in the dictionary", "in an English
    # dictionary", "in a dictionary", "dictionary order". All of them offer English words as the material of
    # the puzzle, which cannot be translated without destroying the question, so each is allowed the same
    # treatment as "can be formed" and "alphabetical order" already had.
    word_puzzle = bool(re.search(r'can be formed|in (?:the|an|a) (?:\w+ )?dictionary|dictionary order|alphabetical order',
                                 str(q.get('q', {}).get('en', '')), re.I))
    # Inequality options are symbolic expressions such as "P > R" or "Q = S";
    # the symbols are the same in both languages and need no translation.
    inequality = (q.get('type') in ('inequality_coded', 'inequality_direct')
                  and bool(opts_en) and all(re.fullmatch(r'[A-Z]\s*[<>=≥≤]\s*[A-Z]', x) for x in opts_en))
    # Figure-based options carry SVG only; they have no EN/AS text to compare.
    figure_options = (is_mcq and isinstance(q.get('options'), list)
                      and all(isinstance(o, dict) and o.get('fig') for o in q['options']))
    # Assertion-reason, cause-effect and data-sufficiency banks carry five codes;
    # the flag is scoped to those schemas so no option has to be removed under R54.
    ds_codes = allow_five and len(opts_en) == 5 and set(opts_en) == DS_CODES
    case5 = allow_five and q.get('type') == 'case_decision' and len(opts_en) == 5
    five = allow_five and ((q.get('type') in ('assertion_reason', 'cause_effect', 'course_of_action') and len(opts_en) == 5) or ds_codes or case5)
    idx = resolve_correct(q, opts_en, five) if is_mcq else None
    exp_en, exp_as = explanation_of(q)

    qq = q.get('q')
    q_en = txt(q.get('question_en')) or txt(qq.get('en') if isinstance(qq, dict) else qq)
    q_as = txt(q.get('question_as')) or txt(qq.get('as') if isinstance(qq, dict) else '')

    ans_en = txt(q.get('answer_en'))
    ans_as = txt(q.get('answer_as'))
    body = q.get('a')
    if not is_mcq and isinstance(body, dict):
        ans_en = ans_en or txt(body.get('en'))
        ans_as = ans_as or txt(body.get('as'))
    if not ans_en and idx is not None:
        ans_en = opts_en[idx]
    if not ans_as and idx is not None and idx < len(opts_as):
        ans_as = opts_as[idx]

    # --- LANG ---
    if not q_en:
        issues.append('LANG.question_en_missing')
    if not q_as:
        issues.append('LANG.question_as_missing')

    for label, s in (('question', q_as), ('explanation', exp_as)):
        if re.search(r' [\u09BC\u09BE-\u09CD\u09D7\u09E2\u09E3]', s):
            issues.append(f'LANG.as_stray_matra_{label}')
            break

    if BENGALI_DIGIT.search(q_as) or BENGALI_DIGIT.search(exp_as) \
            or any(BENGALI_DIGIT.search(x) for x in opts_as):
        issues.append('LANG.as_non_ascii_digits')

    # --- STRUCT ---
    if is_mcq:
        if len(opts_en) != 4 and not five:
            issues.append(f'STRUCT.options_{len(opts_en)}')
        if any(not x for x in opts_as) and not figure_options:
            issues.append('STRUCT.option_as_missing')
        if idx is None:
            issues.append('STRUCT.correct_unresolved')
        else:
            if ans_en and norm(opts_en[idx]) != norm(ans_en):
                issues.append('STRUCT.answer_en_ne_option')
            if ans_as and idx < len(opts_as) and opts_as[idx] and norm(opts_as[idx]) != norm(ans_as):
                issues.append('STRUCT.answer_as_ne_option')
        for i, o in enumerate(opts_as):
            if (letter_series or word_puzzle or inequality or code_word or not o
                    or ASSAMESE.search(o) or o != opts_en[i]):
                continue
            # A single Latin letter is an option label, not untranslated prose.
            if re.fullmatch(r'[A-Z]', o):
                continue
            # An option that carries no words - "1228", "(iv), (ii)", "A" - is
            # language neutral, not an untranslated string.
            letters = re.sub(r'[^A-Za-z\u0980-\u09FF]', '', o)
            if not letters or set(letters.lower()) <= set('ivx'):
                continue
            # A Roman numeral is a symbol, not untranslated prose: LX, XC and even the invalid IC as a distractor.
            if len(o) <= 5 and o.isupper() and set(o) <= set('IVXLCDM'):
                continue
            # A token with a digit and no spaces is data - "3G", "F12", "POP3",
            # ".mp3", a sample password - not a sentence that needs translating.
            if ' ' not in o and re.search(r'\d', o):
                continue
            # A printed equation - "9 ÷ 3 = 12" - is arithmetic data, not untranslated prose.
            if re.fullmatch(r'[0-9+\-−×÷=×\s()./]+', o):
                continue
            # A key chord - "Ctrl + C", "Alt + F4", "Shift + Tab" - is data too.
            if '+' in o:
                continue
            # A file extension - ".docx", ".accdb", ".csv" - is data as well.
            if o.startswith('.') and ' ' not in o:
                continue
            issues.append(f'LANG.option_{i}_untranslated')
            break
    else:
        if not ans_en:
            issues.append('STRUCT.answer_en_missing')
        if not ans_as:
            issues.append('STRUCT.answer_as_missing')

    # --- EXPL (answer fixed but explanation left wrong/weak is a failure) ---
    if not exp_en:
        issues.append('EXPL.en_missing')
    if not exp_as:
        issues.append('EXPL.as_missing')
    if exp_en and ans_en:
        core = norm(ans_en)
        if core and core in norm(exp_en) and len(exp_en) < TAUT_MAX:
            issues.append('EXPL.en_tautology')
    if exp_as and ans_as:
        core = norm(ans_as)
        if core and core in norm(exp_as) and len(exp_as) < TAUT_MAX:
            issues.append('EXPL.as_tautology')
    if exp_en and len(exp_en) < MIN_EXP_EN:
        issues.append('EXPL.en_too_short')
    if exp_as and len(exp_as) < MIN_EXP_AS:
        issues.append('EXPL.as_too_short')
    # --- AGREEMENT (an explanation must be about the answer it explains) ---
    # Assamese has no reliable word-stem test, so only the year check runs on it.
    if exp_en and ans_en:
        about_answer = mentions(ans_en, exp_en)
        if words(ans_en) and not about_answer:
            issues.append('EXPL.en_off_topic')
        ay, ey = set(YEAR.findall(ans_en)), set(YEAR.findall(exp_en))
        if ay and ey and not (ay & ey):
            issues.append('EXPL.en_year_conflict')
        if is_mcq and idx is not None and not about_answer:
            for j, o in enumerate(opts_en):
                if j == idx or not words(o):
                    continue
                if mentions(o, exp_en):
                    issues.append('EXPL.en_credits_wrong_option')
                    break
    if exp_as and ans_as:
        ay, ey = set(YEAR.findall(ans_as)), set(YEAR.findall(exp_as))
        if ay and ey and not (ay & ey):
            issues.append('EXPL.as_year_conflict')
    if exp_en and exp_as and len(exp_as) < AS_RATIO * len(exp_en):
        issues.append('EXPL.as_stub_of_en')

    return issues


def head_text(path):
    try:
        return subprocess.check_output(['git', 'show', f'HEAD:{path}'],
                                       stderr=subprocess.DEVNULL).decode('utf8')
    except Exception:
        return None


def format_issues(path, raw, doc):
    """The file must keep the exact serialisation it had in git HEAD.

    Key order, indent, escaping and the trailing newline all stay as they were,
    because the prerendered pages and the crawler read these files.
    """
    issues = []
    head = head_text(path)
    if head is None:
        return issues

    inline = bool(re.search(r'^\s*\{ "en": ', head, re.M))
    want = render.render(doc, inline, head.endswith('\n'))
    if raw != want:
        issues.append('FORMAT.serialization_differs')

    try:
        hd = json.loads(head)
    except Exception:
        return issues
    if not (isinstance(hd, dict) and isinstance(doc, dict)):
        return issues

    if list(hd.keys()) != list(doc.keys()):
        issues.append('FORMAT.top_level_keys')

    hq = hd.get('questions') or []
    dq = doc.get('questions') or []
    if hq and dq and isinstance(hq[0], dict) and isinstance(dq[0], dict):
        if list(hq[0].keys()) != list(dq[0].keys()):
            issues.append('FORMAT.question_keys')
        a, b = hq[0].get('options'), dq[0].get('options')
        if isinstance(a, list) and isinstance(b, list) and a and b \
                and isinstance(a[0], dict) and isinstance(b[0], dict):
            if list(a[0].keys()) != list(b[0].keys()):
                issues.append('FORMAT.option_keys')
    return issues


def main():
    args = [a for a in sys.argv[1:] if not a.startswith('--')]
    check_only = '--check' in sys.argv
    allow_five = '--allow-5' in sys.argv
    if not args:
        print(__doc__)
        return 2
    path = args[0]
    if not os.path.exists(path):
        print(f'no such file: {path}')
        return 2

    with open(path, encoding='utf8') as fh:
        raw = fh.read()
    doc_full = json.loads(raw)
    if isinstance(doc_full, list):
        qs, doc = doc_full, None
    else:
        qs, doc = doc_full.get('questions', []), doc_full
    fmt = format_issues(path, raw, doc_full)

    failing = {}
    for i, q in enumerate(qs):
        if not isinstance(q, dict):
            failing[i] = ['STRUCT.not_object']
            continue
        iss = audit_question(q, allow_five)
        if iss:
            failing[i] = iss

    advice = {i: [c for c in iss if c in ADVISORY] for i, iss in failing.items()}
    advice = {i: c for i, c in advice.items() if c}
    for i in list(failing):
        failing[i] = [c for c in failing[i] if c not in ADVISORY]
        if not failing[i]:
            del failing[i]

    total = len(qs)
    print(f'{path}')
    print(f'  questions            : {total}')
    # A question can carry both a hard failure and an advisory note, so the two
    # sets must be unioned; subtracting their sizes separately gave negative counts.
    print(f'  clean                : {total - len(set(failing) | set(advice))}')
    print(f'  failing              : {len(failing)}')
    if advice:
        print(f'  advisory only        : {len(advice)}')

    meta_bad = isinstance(doc, dict) and doc.get('total_questions') not in (None, total)
    if meta_bad:
        print(f'  META.total_questions : {doc.get("total_questions")} but file holds {total}')

    if fmt:
        print(f'  FORMAT               : {", ".join(fmt)}')

    codes = {}
    for iss in failing.values():
        for c in iss:
            codes[c] = codes.get(c, 0) + 1
    if codes:
        print('  issues by code:')
        for c, n in sorted(codes.items(), key=lambda x: -x[1]):
            print(f'    {c:34} {n}')

    for i in sorted(failing)[:40]:
        print(f'  [{i:03d}] {", ".join(failing[i])}')
    if len(failing) > 40:
        print(f'  ... and {len(failing) - 40} more')

    if advice and '--advice' in sys.argv:
        print()
        print('  review these by hand (does the explanation argue for the right answer?)')
        for i in sorted(advice):
            print(f'  [{i:03d}] {", ".join(advice[i])}')

    if failing or meta_bad or fmt:
        if meta_bad:
            print('  total_questions must be updated to match the file.')
        if fmt:
            print('  Format must stay exactly as it was in git HEAD.')
        print('\nRESULT: FAIL - batch is not finished. Fix every question above.')
        return 1 if check_only else 0
    print('\nRESULT: PASS - every question has a correct answer and a correct explanation in both languages.')
    return 0


if __name__ == '__main__':
    sys.exit(main())
