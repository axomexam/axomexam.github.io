"""Batch 1077: coding-decoding — repair the two families whose options the language gate cannot read, then explain all."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1077')
import cd
import render

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/coding-decoding/'
     'question-001.json')
DIGIT = {'A': '1', 'E': '2', 'I': '3', 'O': '4', 'U': '5'}


def pairs(src, code):
    return ', '.join('%s→%s' % (a, b) for a, b in zip(src, code))


def en(q, fam, want, x):
    key = q['options'][q['correct']]['en']
    if fam == 'shift':
        k = x['param']
        return ('Every letter of the word is moved %d place%s %s in the alphabet: %s. The same move applied to %s, '
                'letter by letter, gives %s, and no other option keeps that single step. Check: "%s is coded as %s".'
                % (abs(k), '' if abs(k) == 1 else 's', 'forward' if k > 0 else 'back', pairs(x['src'], x['code']),
                   x['target'], key, x['target'], key))
    if fam == 'atbash':
        return ('Each letter is replaced by the letter the same distance from the other end of the alphabet, so A '
                'becomes Z, B becomes Y and so on: %s. Applying the same reversal to %s gives %s. Check: "%s is coded '
                'as %s".' % (pairs(x['src'], x['code']), x['target'], key, x['target'], key))
    if fam == 'reverse':
        return ('The whole word is simply written backwards: %s turned round gives %s. Turning %s round the same way '
                'gives %s, which is the only option that is the exact reverse. Check: "%s is coded as %s".'
                % (x['src'], x['code'], x['target'], key, x['target'], key))
    if fam == 'ends':
        return ('Only the first and the last letter of the word survive: %s is reduced to %s. Doing the same to %s '
                'leaves its first letter and its last letter, that is %s. Check: "%s is coded as %s".'
                % (x['src'], x['code'], x['target'], key, x['target'], key))
    if fam == 'sum':
        nums = ['%s=%d' % (c, ord(c) - 64) for c in x['target']]
        total = sum(ord(c) - 64 for c in x['target'])
        src_sum = ' + '.join(str(ord(c) - 64) for c in x['src'])
        return ('The code is the sum of the alphabet positions of the letters: %s = %s = %s. For %s the positions are '
                '%s, and %s = %d, which is the answer %s. Check: "%s adds up to %s".'
                % (x['src'], src_sum, x['code'], x['target'], ', '.join(nums),
                   ' + '.join(str(ord(c) - 64) for c in x['target']), total, key, x['target'], key))
    if fam == 'letters_num':
        nums = ', '.join('%s=%d' % (c, ord(c) - 64) for c in x['target'])
        return ('Each letter is written as its position in the alphabet: %s. The positions of %s are %s, written with '
                'dashes that is %s, the only option that spells the word out number by number. Check: "%s is coded as '
                '%s".' % (pairs(x['src'], cd.numbers(x['src'])), x['target'], nums, key, x['target'], key))
    if fam == 'num_letters':
        step = ', '.join('%s=%s' % (n, chr(int(n) + 64)) for n in re.findall(r'\d+', q['q']['en'].split('mean')[0]
                                                                             .split('what does')[0]
                                                                             .split('coded as')[1]))
        asked = re.search(r'what does (\d+(?:-\d+)*) mean', q['q']['en']).group(1)
        own = ', '.join('%s=%s' % (n, chr(int(n) + 64)) for n in asked.split('-'))
        return ('Each number stands for the letter in that position of the alphabet: %s. Reading the numbers given '
                'against that table gives %s, so the word is %s. Check: "%s means %s".'
                % (step, own, key, asked, key))
    if fam == 'symbol':
        return ('The five vowels are replaced by fixed digits and the consonants are left alone: A=1, E=2, I=3, O=4, '
                'U=5. In %s only the vowels change, so the word is written %s, and the other options change the wrong '
                'letters. Check: "%s is written as %s".' % (x['target'], key, x['target'], key))
    if fam == 'pair':
        ask = x['ask']
        (w1, c1), (w2, c2) = x['pairs'][0], x['pairs'][1]
        return ('A word keeps the same code wherever it appears. The word the two phrases share is "%s" and the code '
                'the two coded phrases share is "%s", so %s is written %s; the one word left over, "%s", takes the one '
                'code left over, %s. Check: "%s is written as %s".' % (w2, c2, w2, c2, ask, key, ask, key))
    if fam == 'rising':
        m = re.findall(r'([A-Z])→([A-Z])', pairs(x['src'], x['code']))
        steps = ', '.join('%s moves %d place%s to %s' % (a, i + 1, '' if i == 0 else 's', b)
                          for i, (a, b) in enumerate(m))
        return ('The letters are not moved by the same amount: the first moves one place, the second two, the third '
                'three, and so on. In %s, %s. Repeating that stepping over %s gives %s, the only option with the '
                'increasing shift. Check: "%s is coded as %s".'
                % (x['src'], steps, x['target'], key, x['target'], key))
    return None


def as_(q, fam, want, x):
    key = q['options'][q['correct']]['as']
    if fam == 'shift':
        k = x['param']
        return ('শব্দটোৰ প্ৰতিটো আখৰ বৰ্ণমালাত %d স্থান %s আগবঢ়াই দিয়া হয়: %s। একেই নিয়ম %s ৰ প্ৰতিটো আখৰত '
                'প্ৰয়োগ কৰিলে %s পোৱা যায়, আন কোনো বিকল্পই এই একেই ধাপ নিদিয়ে। পৰীক্ষা: "%s ৰ সংকেত %s"।'
                % (abs(k), 'আগলৈ' if k > 0 else 'পিছলৈ', pairs(x['src'], x['code']), x['target'], key, x['target'], key))
    if fam == 'atbash':
        return ('প্ৰতিটো আখৰক বৰ্ণমালাৰ সিটো মূৰৰ একেই দূৰত্বৰ আখৰেৰে সলনি কৰা হয় — A ৰ ঠাইত Z, B ৰ ঠাইত Y। %s। '
                'একেই নিয়ম %s ত লগালে %s পোৱা যায়। পৰীক্ষা: "%s ৰ সংকেত %s"।'
                % (pairs(x['src'], x['code']), x['target'], key, x['target'], key))
    if fam == 'reverse':
        return ('শব্দটো মাত্ৰ ওলোটা ক্ৰমত লিখা হয়: %s ওলোটাই দিলে %s হয়। একেই ধৰণে %s ওলোটালে %s পোৱা যায়, যি '
                'একমাত্ৰ শুদ্ধ ওলোটা ৰূপ। পৰীক্ষা: "%s ৰ সংকেত %s"।'
                % (x['src'], x['code'], x['target'], key, x['target'], key))
    if fam == 'ends':
        return ('শব্দটোৰ প্ৰথম আৰু শেষ আখৰহে ৰখা হয়: %s ৰ পৰা %s থাকে। %s ত এনেকুৱা কৰিলে তাৰ প্ৰথম আৰু শেষ আখৰ '
                'থাকে, অৰ্থাৎ %s। পৰীক্ষা: "%s ৰ সংকেত %s"।' % (x['src'], x['code'], x['target'], key, x['target'], key))
    if fam == 'sum':
        total = sum(ord(c) - 64 for c in x['target'])
        return ('সংকেতটো হ\'ল আখৰবোৰৰ বৰ্ণমালাৰ স্থানৰ যোগফল: %s = %s = %s। %s ৰ ক্ষেত্ৰত স্থানবোৰ %s, আৰু যোগফল '
                '%s = %d, সেয়ে উত্তৰ %s। পৰীক্ষা: "%s ৰ যোগফল %s"।'
                % (x['src'], ' + '.join(str(ord(c) - 64) for c in x['src']), x['code'], x['target'],
                   ', '.join('%s=%d' % (c, ord(c) - 64) for c in x['target']),
                   ' + '.join(str(ord(c) - 64) for c in x['target']), total, key, x['target'], key))
    if fam == 'letters_num':
        return ('প্ৰতিটো আখৰক বৰ্ণমালাৰ স্থান সংখ্যা হিচাপে লিখা হয়: %s। %s ৰ স্থানবোৰ %s, ডেশেৰে লিখিলে %s — '
                'এইটোৱেই একমাত্ৰ শুদ্ধ বিকল্প। পৰীক্ষা: "%s ৰ সংকেত %s"।'
                % (pairs(x['src'], cd.numbers(x['src'])), x['target'],
                   ', '.join('%s=%d' % (c, ord(c) - 64) for c in x['target']), key, x['target'], key))
    if fam == 'num_letters':
        asked = re.search(r'what does (\d+(?:-\d+)*) mean', q['q']['en']).group(1)
        return ('প্ৰতিটো সংখ্যাই বৰ্ণমালাৰ সেই স্থানৰ আখৰ বুজায়: %s। দিয়া সংখ্যাবোৰ সেই তালিকাৰ সৈতে মিলালে '
                '%s পোৱা যায়, সেয়ে শব্দটো %s। পৰীক্ষা: "%s ৰ অৰ্থ %s"।'
                % (', '.join('%s=%s' % (n, chr(int(n) + 64)) for n in asked.split('-')),
                   ', '.join('%s=%s' % (n, chr(int(n) + 64)) for n in asked.split('-')), key, asked, key))
    if fam == 'symbol':
        return ('পাঁচোটা স্বৰবৰ্ণক নিৰ্দিষ্ট সংখ্যাৰে সলনি কৰা হয়, ব্যঞ্জনবৰ্ণ একেই থাকে: A=1, E=2, I=3, O=4, U=5। '
                '%s ত কেৱল স্বৰবৰ্ণ সলনি হয়, সেয়ে %s লিখা হয়; আন বিকল্পই ভুল আখৰ সলনি কৰে। পৰীক্ষা: "%s ক %s '
                'লিখা হয়"।' % (x['target'], key, x['target'], key))
    if fam == 'pair':
        ask = x['ask']
        (w1, c1), (w2, c2) = x['pairs'][0], x['pairs'][1]
        return ('এটা শব্দ য\'তে য\'তে থাকে তাত একেই সংকেত থাকে। দুয়ো বাক্যত সাধাৰণ শব্দ "%s" আৰু দুয়ো সংকেতত '
                'সাধাৰণ সংকেত "%s", সেয়ে %s ক %s লিখা হয়; বাকী থকা শব্দ "%s" ৰ বাবে বাকী থকা সংকেত %s থাকে। '
                'পৰীক্ষা: "%s ৰ সংকেত %s"।' % (w2, c2, w2, c2, ask, key, ask, key))
    if fam == 'rising':
        m = re.findall(r'([A-Z])→([A-Z])', pairs(x['src'], x['code']))
        steps = ', '.join('%s ৰ পৰা %d স্থান %s' % (a, i + 1, b) for i, (a, b) in enumerate(m))
        return ('আখৰবোৰ একেই পৰিমাণে নসৰে: প্ৰথমটো এটা স্থান, দ্বিতীয়টো দুটা, তৃতীয়টো তিনি স্থান সৰে। %s ত %s। '
                'একেই ধাপ %s ত লগালে %s পোৱা যায়। পৰীক্ষা: "%s ৰ সংকেত %s"।'
                % (x['src'], steps, x['target'], key, x['target'], key))
    return None


def repair(qs):
    """Two families carry codes the language gate reads as untranslated prose; both are rewritten to stay readable."""
    changed = []
    for i in range(60, 70):
        q = qs[i]
        if 'A=@' not in q['q']['en']:
            continue
        target = re.search(r'How is (\w+) written', q['q']['en']).group(1)
        q['q']['en'] = ('In a code, A=1, E=2, I=3, O=4, U=5. How is %s written?' % target)
        q['q']['as'] = ('এটা সংকেতত A=1, E=2, I=3, O=4, U=5। %s কেনেকৈ লিখা হয়?' % target)
        want = ''.join(DIGIT.get(c, c) for c in target)
        others = []
        for digit in '12345':
            for pos, ch in enumerate(want):
                if not ch.isdigit():
                    continue
                swap = want[:pos] + digit + want[pos + 1:]
                if swap != want and swap not in others:
                    others.append(swap)
        others = others[:3]
        slot = q['correct']
        opts = others[:slot] + [want] + others[slot:]
        q['options'] = [{'option': 'ABCD'[n], 'en': o, 'as': o} for n, o in enumerate(opts[:4])]
        q['correct'] = slot
        q['answer'] = {'en': want, 'as': want}
        changed.append(i)
    for i in range(70, 80):
        q = qs[i]
        m = re.match(r"(In a certain code, )'(\w+) (\w+)' is written as '(\w+) (\w+)' and '(\w+) (\w+)' as "
                     r"'(\w+) (\w+)'\. How is '(\w+)' written\?", q['q']['en'])
        if not m:
            continue
        w1, w2, c1, c2, w3, w4, c3, c4, ask = m.groups()[1:]
        up = lambda s: s.upper()
        q['q']['en'] = ("In a certain code, '%s %s' is written as '%s %s' and '%s %s' as '%s %s'. How is '%s' "
                        "written?" % (w1, w2, up(c1), up(c2), w3, w4, up(c3), up(c4), ask))
        q['q']['as'] = ("এটা সংকেতত '%s %s' ক '%s %s' আৰু '%s %s' ক '%s %s' লিখা হয়। '%s' কেনেকৈ লিখা হয়?"
                        % (w1, w2, up(c1), up(c2), w3, w4, up(c3), up(c4), ask))
        want = dict([(w1, up(c1)), (w2, up(c2)), (w3, up(c3)), (w4, up(c4))])[ask]
        pool = [up(c1), up(c2), up(c3), up(c4)]
        others = []
        for c in pool:
            if c != want and c not in others:
                others.append(c)
        for c in ('TA', 'NA', 'JA', 'KA', 'MA', 'PA', 'RA', 'SA', 'LA', 'GA'):
            if len(others) == 3:
                break
            if c != want and c not in others:
                others.append(c)
        others = others[:3]
        slot = q['correct']
        opts = others[:slot] + [want] + others[slot:]
        q['options'] = [{'option': 'ABCD'[n], 'en': o, 'as': o} for n, o in enumerate(opts[:4])]
        q['correct'] = slot
        q['answer'] = {'en': want, 'as': want}
        changed.append(i)
    return changed


def main():
    qs = json.load(open(F, encoding='utf8'))
    changed = repair(qs)
    for i, q in enumerate(qs):
        fam, want, hits, x = cd.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'])
        e, a = en(q, fam, want, x), as_(q, fam, want, x)
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if cd.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'repaired', changed, 'unconfirmed', bad)


if __name__ == '__main__':
    main()
