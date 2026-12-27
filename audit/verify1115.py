"""Batch 1115: rebuild the passive of every stem by rule and require the key to be exactly that sentence.

The stem is read as subject + auxiliary chain + verb + object, and the passive is rebuilt from the chain:

  simple present      is/are + V3                simple past         was/were + V3
  present continuous  is/are being + V3          past continuous     was/were being + V3
  present perfect     has/have been + V3         past perfect        had been + V3
  future              will be + V3               future perfect      will have been + V3
  modal               modal + be + V3            modal perfect       modal + have been + V3
  going to            is/are going to be + V3
  imperative          Let + object + be + V3     negative imperative  Let + object + not be + V3
  wh-question         By whom + aux + object + V3 ?    yes/no question  Aux + object + V3 by agent ?

The object of the active sentence becomes the passive subject, the active subject becomes the agent in its object form,
the agent is dropped for people, somebody, someone and nobody, 'nobody' also turns the verb negative, a verb with two
objects keeps the second one, and 'know' takes 'to' instead of 'by'. A row passes only when the rebuilt sentence is the key.
"""
import json
import re
import sys

F = 'data/exams/assam-police/general-english/grammar/voice-change/question-001.json'

V3 = {'write': 'written', 'read': 'read', 'finish': 'finished', 'sing': 'sung', 'complete': 'completed',
      'buy': 'bought', 'solve': 'solved', 'obey': 'obeyed', 'open': 'opened', 'touch': 'touched',
      'speak': 'spoken', 'steal': 'stolen', 'praise': 'praised', 'like': 'liked', 'make': 'made',
      'break': 'broken', 'build': 'built', 'sell': 'sold', 'know': 'known', 'help': 'helped',
      'invite': 'invited', 'respect': 'respected', 'do': 'done', 'repair': 'repaired', 'tell': 'told',
      'play': 'played', 'teach': 'taught', 'give': 'given', 'forget': 'forgotten', 'water': 'watered',
      'elect': 'elected', 'discuss': 'discussed', 'take': 'taken', 'cook': 'cooked', 'fly': 'flown',
      'catch': 'caught', 'close': 'closed', 'go': 'gone', 'love': 'loved', 'make': 'made'}
PAST = {'wrote': 'write', 'sang': 'sing', 'broke': 'break', 'stole': 'steal', 'made': 'make', 'bought': 'buy',
        'caught': 'catch', 'taught': 'teach', 'gave': 'give', 'took': 'take', 'flew': 'fly', 'did': 'do',
        'praised': 'praise', 'played': 'play', 'helped': 'help', 'finished': 'finish', 'completed': 'complete',
        'invited': 'invite', 'elected': 'elect', 'sold': 'sell', 'knew': 'know',
        'stolen': 'steal', 'written': 'write', 'broken': 'break', 'taken': 'take', 'done': 'do', 'sung': 'sing',
        'spoken': 'speak', 'forgotten': 'forget', 'flown': 'fly', 'known': 'know', 'given': 'give', 'seen': 'see'}
OBJ_TO_SUBJ = {'me': 'I', 'him': 'he', 'her': 'she', 'them': 'they', 'us': 'we', 'you': 'you', 'it': 'it'}
SUBJ_TO_AGENT = {'she': 'her', 'he': 'him', 'they': 'them', 'we': 'us', 'i': 'me', 'you': 'you'}
DROP_AGENT = {'people', 'somebody', 'someone', 'nobody'}
MODALS = {'can', 'could', 'may', 'might', 'must', 'should', 'would', 'will', 'shall'}
AUX = {'is', 'are', 'am', 'was', 'were', 'has', 'have', 'had', 'does', 'do', 'did'}
PLURAL_SUBJECTS = {'they', 'we', 'you', 'people', 'the students', 'the boys', 'the poor', 'our elders', 'kites',
                   'shoes', 'children', 'the plants', 'the answers', 'the rules', 'the wires', 'the clouds'}


def body(q):
    s = q['q']['en']
    return s.split(':', 1)[1].strip() if ':' in s else s


def base_of(word):
    w = word.lower()
    if w in PAST:
        return PAST[w]
    if w in V3:
        return w
    for suf in ('ing', 'es', 's', 'ed'):
        if w.endswith(suf) and len(w) > len(suf) + 1:
            stem = w[:-len(suf)]
            if suf == 'ing' and len(stem) > 2 and stem[-1] == stem[-2]:
                stem = stem[:-1]
            if stem in V3:
                return stem
            if stem + 'e' in V3:
                return stem + 'e'
    return w


def plural(phrase):
    p = phrase.lower().strip()
    if p in PLURAL_SUBJECTS:
        return True
    if p.startswith('the ') or p.startswith('her ') or p.startswith('his ') or p.startswith('my '):
        head = p.split()[-1]
        if head in ('children', 'men', 'women', 'people', 'feet', 'teeth', 'mice'):
            return True
        return head.endswith('s') and not head.endswith('ss')
    return p.endswith('s') and not p.endswith('ss')


def be_chain(aux, verb, obj):
    pl = plural(obj)
    a = [x.lower() for x in aux]
    vb = base_of(verb)
    ing = verb.lower().endswith('ing')
    past = verb.lower() in PAST or verb.lower().endswith('ed')
    if not a:
        return ('were' if pl else 'was') if past else ('are' if pl else 'is'), vb
    f = a[0]
    if f in ('is', 'are', 'am', 'was', 'were'):
        if ing:
            return ('were' if pl else 'was') + ' being' if f in ('was', 'were') else (
                'are' if pl else 'is') + ' being', vb
        return ('are' if pl else 'is'), vb
    if f in ('has', 'have'):
        return ('have been' if pl else 'has been'), vb
    if f == 'had':
        return 'had been', vb
    if f in ('will', 'shall'):
        if len(a) > 1 and a[1] == 'have':
            return 'will have been', vb
        return 'will be', vb
    if f in MODALS:
        if len(a) > 1 and a[1] == 'have':
            return f + ' have been', vb
        return f + ' be', vb
    if f in ('does', 'do', 'did'):
        if f == 'did':
            return ('were' if pl else 'was'), vb
        return ('are' if pl else 'is'), vb
    return '?', vb


def cap(text):
    return text[:1].upper() + text[1:] if text[:1].islower() else text


def rebuild(stem):
    s = stem.strip().rstrip('.?!').strip()
    low = s.lower()
    m = re.match(r"^(do not|don't)\s+(\w+)\s+(.+)$", s, re.I)
    if m:
        return 'Let %s not be %s.' % (m.group(3).strip(), V3[base_of(m.group(2))])
    m = re.match(r'^(open|close|shut|bring|take|give|tell|help)\s+(.+)$', s, re.I)
    if m:
        return 'Let %s be %s.' % (m.group(2).strip(), V3[base_of(m.group(1))])
    m = re.match(r'^who\s+(\w+)\s+(.+)$', s, re.I)
    if m:
        verb, rest = m.group(1), m.group(2).strip()
        base = base_of(verb)
        parts = rest.split()
        if len(parts) > 1 and parts[0].lower() in OBJ_TO_SUBJ:
            subj = OBJ_TO_SUBJ[parts[0].lower()]
            kept = ' '.join(parts[1:])
            chain = 'are' if subj in ('you', 'they', 'we') else 'is'
            if verb.lower() in PAST or verb.lower().endswith('ed'):
                chain = 'were' if subj in ('you', 'they', 'we') else 'was'
            return 'By whom %s %s %s %s?' % (chain, subj, V3[base], kept)
        chain = 'was' if (verb.lower() in PAST or verb.lower().endswith('ed')) else 'is'
        return 'By whom %s %s %s?' % (chain, rest, V3[base])
    m = re.match(r'^(did|does|do|has|have|had|is|are|was|were|will|can|may|must)\s+(\w+)\s+(.+)$', s, re.I)
    if m:
        aux, subj, rest = m.group(1).lower(), m.group(2), m.group(3)
        parts = rest.split()
        verb, obj = parts[0], ' '.join(parts[1:])
        base = base_of(verb)
        pl = plural(obj)
        if aux in ('did', 'does', 'do'):
            chain = ('were' if pl else 'was') if aux == 'did' else ('are' if pl else 'is')
        elif aux in ('has', 'have'):
            chain = 'have been' if pl else 'has been'
        elif aux == 'had':
            chain = 'had been'
        elif aux == 'will':
            chain = 'will be'
        else:
            chain = 'are' if pl else 'is'
        agent = SUBJ_TO_AGENT.get(subj.lower(), subj)
        head, rest = chain.split()[0], ' '.join(chain.split()[1:])
        if rest:
            return '%s %s %s %s by %s?' % (cap(head), obj, rest, V3[base], agent)
        return '%s %s %s by %s?' % (cap(head), obj, V3[base], agent)
    words = s.split()
    subject_words = []
    i = 0
    while i < len(words):
        t = words[i].lower()
        if t in MODALS or t in AUX or t in ('not', 'never'):
            break
        if base_of(t) in V3 and (t.endswith('s') or t.endswith('ed') or t.endswith('ing') or t in PAST
                                 or (i > 0 and t == base_of(t))):
            break
        subject_words.append(words[i])
        i += 1
    subject = ' '.join(subject_words)
    aux_words = []
    while i < len(words) and (words[i].lower() in MODALS or words[i].lower() in AUX
                              or words[i].lower() in ('not', 'never')):
        aux_words.append(words[i])
        i += 1
    verb = words[i]
    obj = ' '.join(words[i + 1:])
    tail = ''
    m_tail = re.search(r'\s+(daily|soon|all over the world|in this factory)$', obj)
    if m_tail:
        tail = ' ' + m_tail.group(1)
        obj = obj[:m_tail.start()]
    negative = any(w.lower() == 'not' for w in aux_words) or subject.lower() == 'nobody'
    if 'going to' in low:
        verb = words[words.index('going') + 2]
        obj = ' '.join(words[words.index('going') + 3:])
        chain, base = ('are' if plural(obj) else 'is') + ' going to be', base_of(verb)
    else:
        chain, base = be_chain([w for w in aux_words if w.lower() != 'not'], verb, obj)
    pl = plural(obj)
    if chain in ('is', 'are'):
        chain = 'are' if pl else 'is'
    if chain in ('was', 'were'):
        chain = 'were' if pl else 'was'
    parts = obj.split()
    kept = ''
    if len(parts) > 1 and parts[0].lower() in OBJ_TO_SUBJ and base in ('teach', 'give', 'elect'):
        passive_subject = OBJ_TO_SUBJ[parts[0].lower()]
        kept = ' ' + ' '.join(parts[1:])
    elif len(parts) == 1 and parts[0].lower() in OBJ_TO_SUBJ:
        passive_subject = OBJ_TO_SUBJ[parts[0].lower()]
    else:
        passive_subject = cap(obj)
    head, rest_chain = chain.split()[0], ' '.join(chain.split()[1:])
    if negative and head == 'can':
        head = 'cannot'
        neg = ''
    else:
        neg = 'not ' if negative else ''
    body_ = '%s %s %s%s%s%s' % (passive_subject, head, neg + rest_chain,
                                (' ' if rest_chain else '') + V3[base], kept, tail)
    body_ = re.sub(r'\s+', ' ', body_).strip()
    generic = subject.lower() in ('they', 'people') and not aux_words
    if subject.lower() in DROP_AGENT or base == 'elect' or generic:
        return body_ + '.'
    agent = SUBJ_TO_AGENT.get(subject.lower(), subject)
    if agent not in SUBJ_TO_AGENT.values() and agent[:1].isupper() and subject.lower().startswith('the '):
        agent = agent[:1].lower() + agent[1:]
    prep = 'to' if base == 'know' else 'by'
    return '%s %s %s%s.' % (body_[:body_.rfind(' ' + tail.strip())] if tail else body_, prep, agent, tail)


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = 0
    for i, q in enumerate(qs):
        stem = body(q)
        key = q['options'][q['correct']]['en']
        try:
            got = rebuild(stem)
        except Exception as exc:  # noqa: BLE001
            print('row %2d could not rebuild %r (%s)' % (i, stem, exc))
            bad += 1
            continue
        if got.lower().strip() != key.lower().strip():
            print('row %2d\n  stem %r\n  rule %r\n  key  %r' % (i, stem, got, key))
            bad += 1
    print('rows %d problems %d' % (len(qs), bad))
    return 0 if bad == 0 else 1


if __name__ == '__main__':
    sys.exit(main())
