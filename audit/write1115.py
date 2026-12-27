"""Batch 1115: write the 65 voice explanations and the Assamese sentence for every option.

Each option is parsed into passive subject + be-chain + participle + agent, so the Assamese cell can carry the sentence
itself and, for a wrong option, the class of error it shows.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1115  # noqa: E402

F = verify1115.F

CHAINS = ['must have been', 'may have been', 'might have been', 'can have been', 'could have been',
          'should have been', 'would have been', 'shall have been', 'will have been', 'is going to be', 'has been', 'have been', 'had been', 'is being', 'are being',
          'was being', 'were being', 'cannot be', 'can be', 'could be', 'may be', 'might be', 'must be',
          'should be', 'would be', 'will be', 'shall be', 'is', 'are', 'was', 'were']
TENSE_EN = {'is': 'present simple', 'are': 'present simple', 'was': 'simple past', 'were': 'simple past',
            'has been': 'present perfect', 'have been': 'present perfect', 'had been': 'past perfect',
            'will be': 'future', 'will have been': 'future perfect', 'is being': 'present continuous',
            'are being': 'present continuous', 'was being': 'past continuous', 'were being': 'past continuous',
            'can be': 'can', 'could be': 'could', 'may be': 'may', 'might be': 'might', 'must be': 'must',
            'should be': 'should', 'would be': 'would', 'is going to be': 'going to', 'cannot be': 'cannot',
            'must have been': 'must have', 'may have been': 'may have', 'might have been': 'might have',
            'could have been': 'could have', 'should have been': 'should have'}
TENSE_AS = {'is': 'সাধাৰণ বৰ্তমান', 'are': 'সাধাৰণ বৰ্তমান', 'was': 'সাধাৰণ অতীত', 'were': 'সাধাৰণ অতীত',
            'has been': 'পূৰ্ণ বৰ্তমান', 'have been': 'পূৰ্ণ বৰ্তমান', 'had been': 'পূৰ্ণ অতীত',
            'will be': 'সাধাৰণ ভৱিষ্যৎ', 'will have been': 'পূৰ্ণ ভৱিষ্যৎ', 'is being': 'ঘটনমান বৰ্তমান',
            'are being': 'ঘটনমান বৰ্তমান', 'was being': 'ঘটনমান অতীত', 'were being': 'ঘটনমান অতীত',
            'can be': 'can ৰ নিষ্ক্ৰিয়', 'could be': 'could ৰ নিষ্ক্ৰিয়', 'may be': 'may ৰ নিষ্ক্ৰিয়',
            'might be': 'might ৰ নিষ্ক্ৰিয়', 'must be': 'must ৰ নিষ্ক্ৰিয়', 'should be': 'should ৰ নিষ্ক্ৰিয়',
            'would be': 'would ৰ নিষ্ক্ৰিয়', 'is going to be': 'ভৱিষ্যৎৰ পৰিকল্পনা', 'cannot be': 'অস্বীকাৰমূলক নিষ্ক্ৰিয়',
            'must have been': 'must + পূৰ্ণ নিষ্ক্ৰিয়', 'may have been': 'may + পূৰ্ণ নিষ্ক্ৰিয়',
            'might have been': 'might + পূৰ্ণ নিষ্ক্ৰিয়', 'could have been': 'could + পূৰ্ণ নিষ্ক্ৰিয়',
            'should have been': 'should + পূৰ্ণ নিষ্ক্ৰিয়', 'will have been': 'পূৰ্ণ ভৱিষ্যৎ'}
ENDING = {'is': 'হয়', 'are': 'হয়', 'was': 'হৈছিল', 'were': 'হৈছিল', 'has been': 'হৈছে', 'have been': 'হৈছে',
          'had been': 'হৈছিল', 'will be': 'হ’ব', 'will have been': 'হৈ থাকিব', 'can be': 'হ’ব পাৰে',
          'could be': 'হ’ব পাৰিলেহেঁতেন', 'may be': 'হ’ব পাৰে', 'might be': 'হ’ব পাৰে', 'must be': 'হ’ব লাগে',
          'should be': 'হোৱা উচিত', 'would be': 'হ’লহেঁতেন', 'is being': 'হৈ আছে', 'are being': 'হৈ আছে',
          'was being': 'হৈ আছিল', 'were being': 'হৈ আছিল', 'is going to be': 'হ’ব', 'cannot be': 'হ’ব নোৱাৰি',
          'must have been': 'হৈ থাকিব লাগে', 'may have been': 'হৈ থাকিব পাৰে', 'might have been': 'হৈ থাকিব পাৰে',
          'could have been': 'হৈ থাকিব পাৰিলেহেঁতেন', 'should have been': 'হৈ থকা উচিত আছিল',
          'will have been': 'হৈ থাকিব'}
SUBJ_AS = {'a book': 'এখন কিতাপ', 'a bridge': 'এখন দলং', 'a cake': 'এটা কেক', 'a car': 'এখন গাড়ী',
           'a letter': 'এখন চিঠি', 'a lie': 'এটা মিছা', 'a new pen': 'এখন নতুন কলম', 'a novel': 'এখন উপন্যাস',
           'a poem': 'এটা কবিতা', 'a song': 'এটা গান', 'english': 'ইংৰাজী', 'food': 'খাদ্য', 'football': 'ফুটবল',
           'he': 'তেওঁ', 'her children': 'তাইৰ ল’ৰা-ছোৱালী', 'his house': 'তেওঁৰ ঘৰ', 'i': 'মই', 'it': 'সেয়া',
           'kites': 'চিলাবোৰ', 'my bike': 'মোৰ বাইচিকেল', 'my duty': 'মোৰ কৰ্তব্য', 'my pen': 'মোৰ কলম',
           'my umbrella': 'মোৰ ছাতি', 'our elders': 'আমাৰ জ্যেষ্ঠসকল', 'she': 'তাই', 'shoes': 'জোতা', 'tea': 'চাহ',
           'the answers': 'উত্তৰবোৰ', 'the cup': 'কাপটো', 'the door': 'দুৱাৰখন', 'the house': 'ঘৰটো',
           'the letter': 'চিঠিখন', 'the match': 'মেচখন', 'the matter': 'বিষয়টো', 'the plants': 'গছবোৰ',
           'the poor': 'দুখীয়াসকল', 'the problem': 'সমস্যাটো', 'the project': 'প্ৰকল্পটো', 'the road': 'পথটো',
           'the rules': 'নিয়মবোৰ', 'the task': 'কামটো', 'the thief': 'চোৰটো', 'the window': 'খিৰিকীখন',
           'the work': 'কামটো', 'this problem': 'এই সমস্যাটো', 'this letter': 'এই চিঠিখন', 'the glass': 'গিলাচটো',
           'wires': 'তাৰবোৰ', 'you': 'তুমি', 'the window ': 'খিৰিকীখন'}
AGENT_AS = {'her': 'তাই', 'him': 'তেওঁ', 'me': 'মই', 'mother': 'মা', 'the boy': 'ল’ৰাটো', 'the boys': 'ল’ৰাবোৰ',
            'the gardener': 'মালী', 'the police': 'পুলিচ', 'the students': 'ছাত্ৰসকল', 'the teacher': 'শিক্ষক',
            'them': 'তেওঁলোক', 'us': 'আমি', 'you': 'তুমি'}
VERB_AS = {'wrote': 'লিখা', 'open': 'খোলা', 'watering': 'পানী দিয়া', 'solving': 'সমাধান কৰা', 'writing': 'লিখা',
           'reading': 'পঢ়া', 'doing': 'কৰা', 'making': 'বনোৱা', 'building': 'নিৰ্মাণ কৰা', 'repairing': 'মেৰামতি কৰা',
           'playing': 'খেলা', 'praising': 'প্ৰশংসা কৰা', 'speaking': 'কোৱা', 'electing': 'নিৰ্বাচিত কৰা',
           'written': 'লিখা', 'read': 'পঢ়া', 'finished': 'শেষ কৰা', 'sung': 'গোৱা', 'completed': 'সম্পূৰ্ণ কৰা',
           'bought': 'কিনা', 'solved': 'সমাধান কৰা', 'obeyed': 'মানি চলা', 'opened': 'খোলা', 'touched': 'চুই চোৱা',
           'spoken': 'কোৱা', 'stolen': 'চুৰি কৰা', 'praised': 'প্ৰশংসা কৰা', 'liked': 'পছন্দ কৰা', 'made': 'বনোৱা',
           'broken': 'ভঙা', 'built': 'নিৰ্মাণ কৰা', 'sold': 'বিক্ৰী কৰা', 'known': 'জনা', 'helped': 'সহায় কৰা',
           'invited': 'নিমন্ত্ৰণ কৰা', 'respected': 'সন্মান কৰা', 'done': 'কৰা', 'repaired': 'মেৰামতি কৰা',
           'told': 'কোৱা', 'played': 'খেলা', 'taught': 'শিকোৱা', 'given': 'দিয়া', 'forgotten': 'পাহৰা',
           'watered': 'পানী দিয়া', 'elected': 'নিৰ্বাচিত কৰা', 'discussed': 'আলোচনা কৰা', 'taken': 'লোৱা',
           'cooked': 'ৰন্ধা', 'flown': 'উৰুওৱা', 'caught': 'ধৰা', 'loved': 'ভাল পোৱা', 'closed': 'বন্ধ কৰা'}
ERR_AS = {'chain': 'সহায়ক ক্ৰিয়াৰ শৃংখল ভুল', 'participle': 'past participle ৰ ৰূপ ভুল',
          'agent': 'কৰ্তা (agent) ভুল', 'subject': 'নিষ্ক্ৰিয় কৰ্তা ভুল', 'be': 'be ক্ৰিয়া নাই'}


def parse(opt):
    is_q = opt.strip().endswith('?')
    t = opt.strip().rstrip('.?!').strip()
    low = t.lower()
    tail = ''
    m_tail = re.search(r'\s+(daily|soon|all over the world|in this factory)$', low)
    if m_tail:
        tail = m_tail.group(1)
        low = low[:m_tail.start()]
    if low.startswith('let '):
        m = re.match(r'let (.+?) (not )?be (\w+)$', low)
        if m:
            return {'kind': 'let', 'subject': m.group(1), 'neg': bool(m.group(2)), 'v3': m.group(3),
                    'chain': '', 'agent': '', 'tail': tail, 'kept': ''}
        m = re.match(r'let (.+?) (\w+)$', low)
        if m:
            return {'kind': 'let', 'subject': m.group(1), 'neg': False, 'v3': m.group(2), 'chain': '',
                    'agent': '', 'tail': tail, 'kept': ''}
    if low.startswith('by whom'):
        rest = low[len('by whom'):].strip()
        for ch in sorted(CHAINS, key=len, reverse=True):
            if rest.startswith(ch + ' '):
                words = rest[len(ch) + 1:].split()
                if words and words[0] in verify1115.OBJ_TO_SUBJ and len(words) >= 3:
                    return {'kind': 'wh', 'chain': ch, 'subject': words[0], 'v3': words[1],
                            'kept': ' '.join(words[2:]), 'agent': '', 'neg': False, 'tail': tail}
                return {'kind': 'wh', 'chain': ch, 'v3': words[-1], 'subject': ' '.join(words[:-1]),
                        'kept': '', 'agent': '', 'neg': False, 'tail': tail}
        return {'kind': 'wh', 'chain': '', 'v3': '', 'subject': '', 'agent': '', 'neg': False, 'tail': tail,
                'kept': ''}
    agent = ''
    m = re.search(r'\s(by|to)\s+([a-z ]+)$', low)
    if m:
        agent = m.group(2).strip()
        low = low[:m.start()].strip()
    if is_q and not low.startswith('by whom'):
        mq = re.match(r'^(is|are|was|were|has|have|had|will|can|may|must|should|could|would|might)\s+(.+?)\s+(been\s+)?(\w+)$', low)
        if mq:
            chain = mq.group(1) + (' been' if mq.group(3) else '')
            return {'kind': 'plain', 'subject': mq.group(2).strip().lower(), 'chain': chain,
                    'v3': mq.group(4).lower(), 'agent': agent, 'neg': False, 'tail': tail, 'kept': '',
                    'inverted': True}
    neg = ' not ' in low or 'cannot' in low or 'can not' in low
    low = re.sub(r'\bwill not be\b', 'will be', low)
    low = re.sub(r'\bshall not be\b', 'shall be', low)
    low = re.sub(r'\bis not\b', 'is', low)
    low = re.sub(r'\bare not\b', 'are', low)
    low = re.sub(r'\bwas not\b', 'was', low)
    low = re.sub(r'\bwere not\b', 'were', low)
    low = re.sub(r'\bhas not been\b', 'has been', low)
    low = re.sub(r'\bhave not been\b', 'have been', low)
    low = re.sub(r'\bhad not been\b', 'had been', low)
    low = re.sub(r'\b(?:can ?not|cannot) be\b', 'can be', low)
    low = re.sub(r'\bmust not be\b', 'must be', low)
    low = re.sub(r'\bshould not be\b', 'should be', low)
    low = re.sub(r'\bmay not be\b', 'may be', low)
    for ch in sorted(CHAINS, key=len, reverse=True):
        mm = re.match(r'^(.*?)\s+' + re.escape(ch) + r'\s+(\w+)(?:\s+(.*))?$', low)
        if mm:
            return {'kind': 'plain', 'subject': mm.group(1).lower(), 'chain': ch, 'v3': mm.group(2).lower(),
                    'agent': agent, 'neg': neg, 'tail': tail, 'kept': (mm.group(3) or '').strip()}
    return {'kind': 'bad', 'subject': low, 'chain': '', 'v3': '', 'agent': agent, 'neg': neg, 'tail': tail,
            'kept': ''}


def meaning(p):
    if p['kind'] == 'let':
        return '%s %s হওক' % (SUBJ_AS.get(p['subject'], p['subject']), VERB_AS.get(p['v3'], p['v3']))
    subj = SUBJ_AS.get(p['subject'])
    if subj is None:
        subj = p['subject']
        for key in sorted(SUBJ_AS, key=len, reverse=True):
            if p['subject'].startswith(key + ' '):
                rest = p['subject'][len(key) + 1:]
                subj = SUBJ_AS[key]
                if not p['v3']:
                    p = dict(p, v3=rest.split()[-1] if rest.split() else '')
                break
    verb = VERB_AS.get(p['v3'], p['v3'])
    end = ENDING.get(p['chain'], '')
    agent = AGENT_AS.get(p['agent'], p['agent'])
    if p['kind'] == 'wh':
        if not p['chain']:
            return 'কাৰ দ্বাৰা …? (গঠন ভুল)'
        return 'কাৰ দ্বাৰা %s %s %s?' % (subj, verb, end)
    if not p['chain']:
        return '%s %s (অসম্পূৰ্ণ নিষ্ক্ৰিয় গঠন)' % (subj, verb)
    if agent:
        return '%sৰ দ্বাৰা %s %s %s' % (agent, subj, verb, end)
    return '%s %s %s' % (subj, verb, end)


def errors(p, want):
    out = []
    if p['kind'] != want['kind']:
        out.append('be' if ' be ' not in (' ' + p['subject'] + ' ') else 'subject')
        return out
    if p['chain'] != want['chain']:
        out.append('chain')
    if p['v3'] != want['v3']:
        out.append('participle')
    if p['agent'] != want['agent']:
        out.append('agent')
    if p['neg'] != want['neg']:
        out.append('chain')
    return out


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        stem = verify1115.body(q)
        key = q['options'][q['correct']]['en']
        rebuilt = verify1115.rebuild(stem)
        assert rebuilt.lower() == key.lower(), (i, rebuilt, key)
        want = parse(key)
        assert want['kind'] in ('plain', 'let', 'wh'), (i, key, want)
        wrong = next(o['en'] for j, o in enumerate(q['options']) if j != q['correct'])
        wp = parse(wrong)
        errs = errors(wp, want)
        err_as = ', '.join(ERR_AS[e] for e in errs) or 'অৰ্থই নিমিলে'
        tense = TENSE_AS.get(want['chain'], 'নিষ্ক্ৰিয় ৰূপ')
        tense_en = TENSE_EN.get(want['chain'], 'passive')
        en = ('The passive of %r is built from the %s chain %r with the participle %r%s. Choosing %r would give %r, '
              'which breaks that build (%s). Check: %r.'
              % (stem, tense_en, want['chain'] or 'Let', want['v3'],
                 (' and the agent %r' % want['agent']) if want['agent'] else ' and no agent',
                 wrong, wrong, ', '.join(errs) or 'it is not this passive', key))
        as_ = ('%r ৰ নিষ্ক্ৰিয় ৰূপ %s শৃংখলা %r আৰু %r participle ৰে গঠন হয়%s। %r ল’লে %r হয়, য’ত %s। পৰীক্ষা: %r।'
               % (stem, tense, want['chain'] or 'Let', want['v3'],
                  (' আৰু agent %r' % want['agent']) if want['agent'] else ' আৰু agent নাই',
                  wrong, wrong, err_as, key))
        q['explanation'] = {'en': en, 'as': as_}
        for o in q['options']:
            p = parse(o['en'])
            errs_o = errors(p, want)
            note = 'শুদ্ধ' if not errs_o else ', '.join(ERR_AS[e] for e in errs_o)
            o['as'] = meaning(p) + ' — ' + note
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
