"""Batch 1047: Assamese options and explanations for the voice bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1047')
import render
from data import AGENT, OBJ, VERB
from manual import MAN, rail_of

F = ('data/exams/assam-police-combo/general-english/grammar/active-passive-voice/'
     'question-001.json')
PP = {v[0]: k for k, v in VERB.items()}
BASES = set(VERB)
SUF = {'present': 'হয়', 'past': 'হৈছিল', 'prescont': 'হৈ আছে', 'pastcont': 'হৈ আছিল',
       'perf': 'হৈছে', 'pastperf': 'হৈছিল', 'future': "হ'ব", 'cond': "হ'লহেঁতেন",
       'can': "হ'ব পাৰে", 'could': "হ'ব পাৰিলেহেঁতেন", 'must': "হ'ব লাগে", 'might': "হ'ব পাৰে"}
TENSE_EN = {'present': 'simple present', 'past': 'simple past', 'prescont': 'present continuous',
            'pastcont': 'past continuous', 'perf': 'present perfect', 'pastperf': 'past perfect',
            'future': 'simple future', 'cond': 'conditional', 'can': 'can + base',
            'could': 'could + base', 'must': 'must + base', 'might': 'might + base'}
TENSE_AS = {'present': 'সাধাৰণ বৰ্তমান', 'past': 'সাধাৰণ অতীত', 'prescont': 'ঘটমান বৰ্তমান',
            'pastcont': 'ঘটমান অতীত', 'perf': 'পূৰ্ণ বৰ্তমান', 'pastperf': 'পূৰ্ণ অতীত',
            'future': 'সাধাৰণ ভৱিষ্যত', 'cond': 'শৰ্তসাপেক্ষ', 'can': 'can ৰ ৰূপ',
            'could': 'could ৰ ৰূপ', 'must': 'must ৰ ৰূপ', 'might': 'might ৰ ৰূপ'}
AUX_EN = {'present': 'is/are', 'past': 'was/were', 'prescont': 'is/are being',
          'pastcont': 'was/were being', 'perf': 'has/have been', 'pastperf': 'had been',
          'future': 'will be', 'cond': 'would be', 'can': 'can be', 'could': 'could be',
          'must': 'must be', 'might': 'might be'}
AUX_AS = {'present': 'is/are (হয়)', 'past': 'was/were (হৈছিল)', 'prescont': 'is/are being (হৈ আছে)',
          'pastcont': 'was/were being (হৈ আছিল)', 'perf': 'has/have been (হৈছে)',
          'pastperf': 'had been (হৈছিল)', 'future': "will be (হ'ব)", 'cond': "would be (হ'লহেঁতেন)",
          'can': "can be (হ'ব পাৰে)", 'could': "could be (হ'ব পাৰিলেহেঁতেন)",
          'must': "must be (হ'ব লাগে)", 'might': "might be (হ'ব পাৰে)"}
TENSE_WORD = set('is are was were has have had will would can could must might shall should may'.split())
DOUBLE = {78: 'মোক', 79: 'তাইক', 80: 'তেওঁক', 81: 'আমাক', 82: 'তেওঁলোকক', 83: 'মোক'}


def aux_info(opt):
    o = re.sub(r'^(By whom|What|Where|When|Why|How) ', '', opt, flags=re.I)
    if re.search(r'\b(to have being|has being|have being|had being)\b', o, re.I):
        return 'present', 'being'
    if re.search(r'\b(will|must|can|should|shall|may|would|could)\s+been\b', o, re.I):
        return 'present', 'been'
    if re.search(r'\b(is|are|was|were)\s+been\b', o, re.I):
        return 'present', 'been'
    lead = (r'^(?:has|have)\b.*?\bbeing\b', r'^(?:has|have)\b.*?\bbeen\b',
            r'^had\b.*?\bbeen\b', r'^will\b.*?\bbe\b', r'^would\b.*?\bbe\b',
            r'^can\b.*?\bbeing\b', r'^can\b.*?\bbeen\b', r'^can\b.*?\bbe\b',
            r'^could\b.*?\bbe\b', r'^must\b.*?\bbe\b', r'^might\b.*?\bbe\b',
            r'^(?:is|are)\b.*?\bbeing\b', r'^(?:was|were)\b.*?\bbeing\b')
    lead_keys = ['present', 'perf', 'pastperf', 'future', 'cond', 'present', 'present', 'can',
                 'could', 'must', 'might', 'prescont', 'pastcont']
    for pat, k in zip(lead, lead_keys):
        if re.match(pat, o, re.I):
            mk = ''
            if 'being' in pat and k == 'present':
                mk = 'being'
            if 'been' in pat and k == 'present':
                mk = 'been'
            return k, mk
    if re.match(r'^(?:is|are)\b', o, re.I):
        return 'present', ''
    if re.match(r'^(?:was|were)\b', o, re.I):
        return 'past', ''
    for pat, k in ((r'\bhas been\b|\bhave been\b', 'perf'), (r'\bhad been\b', 'pastperf'),
                   (r'\b(is|are) being\b', 'prescont'), (r'\b(was|were) being\b', 'pastcont'),
                   (r'\bwill be\b', 'future'), (r'\bwould be\b', 'cond'),
                   (r'\bcan be\b', 'can'), (r'\bcould be\b', 'could'),
                   (r'\bmust be\b', 'must'), (r'\bmight be\b', 'might'),
                   (r'\b(is|are)\b', 'present'), (r'\b(was|were)\b', 'past')):
        if re.search(pat, o, re.I):
            return k, ''
    return 'present', ''


def toks(s):
    return [t.lower() for t in re.findall(r"[A-Za-z']+", s)]


def bad_base(opt):
    for tok in re.findall(r'[A-Za-z]+', opt):
        t = tok.lower()
        if t in BASES:
            return t
    return ''


def marker_for(en, key):
    if en == key:
        return ''
    if re.search(r'\bwith\b', en) and ' by ' in key:
        return 'with'
    mk = bad_base(en)
    if mk and mk not in toks(key):
        return mk
    wh = {'who', 'whom', 'what', 'where', 'when', 'why', 'how'}
    extra = [t for t in toks(en) if t not in toks(key) and t not in TENSE_WORD and t not in wh]
    if 'been' in extra and 'been' not in toks(key):
        return 'been'
    if 'being' in extra and 'being' not in toks(key):
        return 'being'
    if 'not' in extra and 'not' not in toks(key):
        return 'not'
    if extra:
        return extra[0]
    missing = [t for t in toks(key) if t not in toks(en) and t not in TENSE_WORD and t not in wh]
    if missing:
        return missing[0]
    return ''


def act_tense(act):
    a = act.lower()
    if re.match(r'^(does|do)\b', a):
        return 'present'
    if re.match(r'^did\b', a):
        return 'past'
    if re.match(r'^(has|have)\b', a):
        return 'perf'
    if re.match(r'^will\b', a):
        return 'future'
    if re.match(r'^can\b', a):
        return 'can'
    if re.match(r'^must\b', a):
        return 'must'
    if re.search(r'\b(is|are) \w+ing\b', a):
        return 'prescont'
    if re.search(r'\b(was|were) \w+ing\b', a):
        return 'pastcont'
    if re.search(r'\bhad \w+(ed|en|ne|lt|ld|nt|de)\b', a):
        return 'pastperf'
    if re.search(r'\b(has|have) \w+(ed|en|ne|lt|ld|nt|de)\b', a):
        return 'perf'
    if re.search(r'\b(wrote|broke|built|ate|gave|sent|told|showed|stole|took|paid|called|'
                 r'turned|put|cleaned|praised|played|cooked|repaired|completed|solved|asked|'
                 r'advised|helped|ignored|served|won|followed|posted|opened|closed)\b', a):
        return 'past'
    return 'present'


def build_as(rail, obj_as, ag_phrase, pp_as, tail, suf, marker):
    ag = ag_phrase or ''
    sep = tail if tail else ' '
    if rail == 'stmt':
        s = '%s %s%s %s%s।' % (obj_as, ag, pp_as, sep, suf)
    elif rail == 'ynq':
        s = '%s%s %s %s%sনে?' % (ag, obj_as, pp_as, tail, suf)
    elif rail == 'wh_by':
        s = 'কাৰ দ্বাৰা %s %s %s%s?' % (obj_as, pp_as, tail, suf)
    elif rail == 'wh_what':
        s = '%sকি %s %s%s?' % (ag, pp_as, tail, suf)
    elif rail == 'wh_where':
        s = "%s%s ক'ত %s %s?" % (ag, obj_as, pp_as, suf)
    elif rail == 'wh_when':
        s = '%s%s কেতিয়া %s %s?' % (ag, obj_as, pp_as, suf)
    elif rail == 'wh_why':
        s = '%s%s কিয় %s %s?' % (ag, obj_as, pp_as, suf)
    elif rail == 'wh_how':
        s = '%s%s কেনেকৈ %s %s?' % (ag, obj_as, pp_as, suf)
    elif rail == 'imp_pos':
        s = '%s %s হওক।' % (obj_as, pp_as)
    else:
        s = '%s %s নহওক।' % (obj_as, pp_as)
    s = re.sub(r'\s+', ' ', s)
    if marker:
        s = s[:-1] + ' (%s)।' % marker
    return s




RAIL_EN = {
 'stmt': 'the passive of {tense} is {aux} plus the participle "{pp}", and the doer stays after "by" as "{agent}"',
 'ynq': 'a question keeps the same auxiliary, only placed in front: {aux} plus "{pp}", with the doer after "by"',
 'wh_by': 'a question on the doer opens with the by-phrase ("by whom") and then follows the passive of {tense}',
 'wh_what': 'the wh-word stays in front and the passive of {tense} follows it: {aux} plus "{pp}"',
 'wh_where': 'the wh-word stays in front and the passive of {tense} follows it: {aux} plus "{pp}"',
 'wh_when': 'the wh-word stays in front and the passive of {tense} follows it: {aux} plus "{pp}"',
 'wh_why': 'the wh-word stays in front and the passive of {tense} follows it: {aux} plus "{pp}"',
 'wh_how': 'the wh-word stays in front and the passive of {tense} follows it: {aux} plus "{pp}"',
 'imp_pos': 'a positive imperative turns into "Let + object + be + participle", and the doer is dropped',
 'imp_neg': 'a negative imperative turns into "Let + object + not + be + participle"',
 'gerund': 'after verbs such as like, avoid, enjoy, hate or remember the passive takes "being + participle"',
 'inf': 'with expect, ask, tell and advise the passive keeps the infinitive after the participle',
 'report': 'the passive of "people say that …" is "X is said to + infinitive", and an earlier event takes "to have been + participle"',
 'active': 'the by-phrase becomes the subject, the participle returns to the finite active verb, and the object follows it',
 'fixed': 'the passive keeps the tense of the active and the participle in place',
 'fixed_s': 'the reporting passive puts the reporting verb in the passive and keeps the earlier event in the infinitive',
}
RAIL_AS = {
 'stmt': 'এই tense ৰ passive হৈছে {aux} আৰু participle "{pp}", কৰ্তা "by {agent}" হিচাপে থাকে',
 'ynq': 'প্ৰশ্নত একেই auxiliary আগত যায়: {aux} আৰু "{pp}", কৰ্তা "by" ৰ সৈতে',
 'wh_by': 'কৰ্তাৰ প্ৰশ্ন "by whom" ৰে আৰম্ভ হয়, তাৰ পিছত {tense} ৰ passive আহে',
 'wh_what': 'wh-word আগত থাকে, তাৰ পিছত {tense} ৰ passive আহে: {aux} আৰু "{pp}"',
 'wh_where': 'wh-word আগত থাকে, তাৰ পিছত {tense} ৰ passive আহে: {aux} আৰু "{pp}"',
 'wh_when': 'wh-word আগত থাকে, তাৰ পিছত {tense} ৰ passive আহে: {aux} আৰু "{pp}"',
 'wh_why': 'wh-word আগত থাকে, তাৰ পিছত {tense} ৰ passive আহে: {aux} আৰু "{pp}"',
 'wh_how': 'wh-word আগত থাকে, তাৰ পিছত {tense} ৰ passive আহে: {aux} আৰু "{pp}"',
 'imp_pos': 'আদেশৰ passive "Let + object + be + participle" হয়, কৰ্তা বাদ পৰে',
 'imp_neg': 'নিষেধৰ passive "Let + object + not + be + participle" হয়',
 'gerund': 'like, avoid, enjoy, hate, remember ৰ পিছত passive ত "being + participle" লাগে',
 'inf': 'expect, ask, tell, advise ৰ লগত passive ত participle ৰ পিছত infinitive থাকে',
 'report': '"people say that …" ৰ passive "X is said to + infinitive"; আগৰ ঘটনা হ’লে "to have been + participle"',
 'active': 'by-phrase ৰ কৰ্তাই subject হয়, participle ৰ পৰা finite verb হয়, object পিছত আহে',
 'fixed': 'passive ত active ৰ tense আৰু participle অটুট থাকে',
 'fixed_s': 'reporting verb passive হয়, আগৰ ঘটনা infinitive ত থাকে',
}


def trap(w, key, pp):
    mk = marker_for(w, key)
    if not mk:
        if any(t in TENSE_WORD for t in toks(w)):
            return ('Option "%s" moves the sentence into another tense than the active.' % w,
                    '"%s" বিকল্পই tense সলনি কৰিছে, যি active বাক্যত নাই।' % w)
        return ('Option "%s" changes the auxiliary chain without a rule behind it.' % w,
                '"%s" বিকল্পই auxiliary ৰ ক্ৰম ভাঙিছে।' % w)
    if mk == 'with':
        return ('Option "%s" puts "with" for the doer, but the passive agent takes "by".' % w,
                '"%s" ত কৰ্তাৰ আগত "with" আছে, passive ত "by" লাগে।' % w)
    if mk in ('been', 'being'):
        return ('Option "%s" places "%s" in the wrong slot of the auxiliary chain.' % (w, mk),
                '"%s" ত "%s" ভুল ঠাইত আছে।' % (w, mk))
    if mk == 'not':
        return ('Option "%s" adds or shifts a negation the active does not carry.' % w,
                '"%s" ত অতিৰিক্ত নঞৰ্থ যোগ হৈছে বা ঠাই সলনি হৈছে।' % w)
    if mk in BASES:
        return ('Option "%s" keeps the base verb "%s" where the participle "%s" is required.' % (w, mk, pp),
                '"%s" ত "%s" participle লাগে, কিন্তু base verb "%s" আছে।' % (w, pp, mk))
    return ('Option "%s" puts "%s" where the passive cannot take it.' % (w, mk),
            '"%s" ত "%s" passive ত নহয়।' % (w, mk))


def explain(i, q, rail, act, key, pp_en, pp_as, ag_en, ag_as, key_as):
    t = act_tense(act)
    if rail == 'active':
        t = 'past' if re.search(r'\b(was|were|has been|have been|had been)\b', act) else \
            'future' if 'will be' in act else 'can' if 'can be' in act else 'present'
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        tr = []
        for w in wrong[:2]:
            mk = marker_for(w, key)
            if re.search(r'\b(her|him|them|me|us)\b', w, re.I) and \
                    not re.search(r'\b(her|him|them|me|us)\b', key, re.I):
                tr.append(('Option "%s" uses the object form "%s" as the subject, but a subject takes the '
                           'nominative.' % (w, mk), '"%s" ত object ৰূপ "%s" subject হিচাপে আছে, subject ৰ '
                           'nominative ৰূপ লাগে।' % (w, mk)))
            elif ' was ' in w or ' were ' in w or ' has been ' in w:
                tr.append(('Option "%s" leaves a passive verb in the active sentence.' % w,
                           '"%s" ত active বাক্যত passive verb ৰখা হৈছে।' % w))
            else:
                tr.append(('Option "%s" swaps the doer and the object.' % w,
                           '"%s" ত কৰ্তা আৰু object ৰ ঠাই সলনি হৈছে।' % w))
        q['explanation'] = {
            'en': ('The passive "%s" keeps the doer in the by-phrase, so the active puts that doer first as the '
                   'subject, returns the participle to the finite %s verb and drops "by". %s Check: "%s" is the '
                   'active of "%s".' % (act, TENSE_EN[t], ' '.join(x[0] for x in tr), key, act)),
            'as': ('Passive "%s" ত কৰ্তা by-phrase ত থাকে; active ত সেই কৰ্তাই subject হয়, participle ৰ পৰা finite '
                   '%s verb হয় আৰু "by" বাদ পৰে। %s পৰীক্ষা: "%s" হৈছে "%s" ৰ active।'
                   % (act, TENSE_AS[t], ' '.join(x[1] for x in tr), key, act))}
        return
    if rail in ('imp_pos', 'imp_neg'):
        t_en, t_as = 'imperative', 'আদেশ'
    elif rail == 'gerund':
        t_en, t_as = 'simple present', 'সাধাৰণ বৰ্তমান'
    else:
        t_en, t_as = TENSE_EN[t], TENSE_AS[t]
    wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    tr = [trap(w, key, pp_en) for w in wrong[:2]]
    en = ('The active "%s" is in the %s, so %s. %s Check: "%s" is the passive of "%s".'
          % (act, t_en, RAIL_EN[rail].format(tense=t_en, aux=AUX_EN[t], pp=pp_en,
                                             agent=ag_en or 'the doer'),
             ' '.join(x[0] for x in tr), key, act))
    a_s = ('"%s" বাক্যটো %s, সেয়ে %s. %s পৰীক্ষা: "%s" হৈছে "%s" ৰ passive।'
           % (act, t_as, RAIL_AS[rail].format(tense=t_as, aux=AUX_AS[t], pp=pp_as,
                                              agent=ag_as or 'কৰ্তা'),
              ' '.join(x[1] for x in tr), key_as, act))
    q['explanation'] = {'en': en, 'as': a_s}


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        stem = q['q']['en']
        act = re.search(r'"(.+)"', stem).group(1)
        key = q['options'][q['correct']]['en']
        r0 = rail_of(stem, key)
        man = MAN.get(i)
        rail = 'active' if r0 == 'active' else (man[0] if man else r0)
        obj_as = ag_as = pp_as = ''
        if man and man[0] in ('stmt', 'wh_what'):
            obj_as, ag_as, pp_as = man[1], man[2], man[3]
        elif not man:
            if i in DOUBLE:
                obj_as = DOUBLE[i]
            else:
                for o in sorted(OBJ, key=len, reverse=True):
                    if re.search(r'(?<![a-z])' + re.escape(o) + r'(?![a-z])', key, re.I):
                        obj_as = OBJ[o]
                        break
            for a in sorted(AGENT, key=len, reverse=True):
                if re.search(r' by ' + re.escape(a) + r'\b', key):
                    ag_as = AGENT[a]
                    break
            for p, b in sorted(PP.items(), key=lambda x: -len(x[0])):
                if re.search(r'\b' + re.escape(p) + r'\b', key):
                    pp_as = VERB[b][1]
                    break
        tail = ''
        m = re.search(r' by [a-z ]+?( (?:here|in \w+))', key)
        if m:
            tail = {'here': 'ইয়াত ', 'in Assam': 'অসমত ', 'in 1900': '1900 চনত '}.get(m.group(1).strip(), '')
        for o in q['options']:
            en = o['en']
            if man and man[0] == 'fixed':
                mk = marker_for(en, key)
                base = man[1]
                if mk:
                    base = base[:-1] + ' (%s)।' % mk
                o['as'] = base
                continue
            if man and man[0] == 'fixed_s':
                mk = marker_for(en, key)
                if re.search(r'\b(has been|have been)\b', en) and not re.search(r'\b(was|were)\b', en):
                    tense = 'perf'
                elif re.search(r'\b(was|were)\s+(said|believed|reported|thought|known)\b', en):
                    tense = 'past'
                else:
                    tense = 'perf'
                s = '%s %s।' % (man[1], SUF.get(tense, 'হয়'))
                if mk:
                    s = s[:-1] + ' (%s)।' % mk
                o['as'] = s
                continue
            if rail == 'imp_pos' and en.startswith('Let not'):
                o['as'] = build_as(rail, obj_as, '', pp_as, '', SUF['present'], 'not')
                continue
            if rail == 'imp_neg' and ' be not ' in en:
                o['as'] = build_as(rail, obj_as, '', pp_as, '', SUF['present'], 'not')
                continue
            tense, mk = aux_info(en)
            if not mk:
                mk = marker_for(en, key)
            ag_use = (ag_as + ' দ্বাৰা ') if ag_as else ''
            if mk == 'with':
                ag_use = (ag_as + ' সৈতে ') if ag_as else ''
            o['as'] = build_as(rail, obj_as, ag_use, pp_as, tail, SUF.get(tense, 'হয়'), mk)
        ag_en = ''
        m2 = re.search(r' by ([a-z ]+?)(?:\.|\?| here| in )', key)
        if m2:
            ag_en = m2.group(1).strip()
        pp_en = ''
        for p, b in sorted(PP.items(), key=lambda x: -len(x[0])):
            if re.search(r'\b' + re.escape(p) + r'\b', key):
                pp_en = p
                break
        explain(i, q, rail, act, key, pp_en, pp_as, ag_en, ag_as,
                q['options'][q['correct']]['as'])
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()
