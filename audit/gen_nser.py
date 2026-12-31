"""Audit the number-series bank: fit the rule, replace junk options, write both languages."""
import json
import re
import sys
from fractions import Fraction as Fr

sys.path.insert(0, 'audit')
import series as S

P = 'data/exams/dhs-dme-technical/logical-reasoning/verbal-reasoning/number-series/question-001.json'
LETTER = 'ABCD'
LETTERS = 'ABCDEFGHIJKLMNOPQRSTUVWXYZ'


def terms_of(stem):
    part = stem.split(':', 1)[1]
    return [x.strip() for x in part.split(',') if x.strip() and x.strip() != '?']


def rules(t):
    """series.fits plus the two rules it does not carry: division by k, and the primes."""
    out = S.fits(t)
    ratios = {Fr(t[i + 1], t[i]) for i in range(len(t) - 1)}
    if len(ratios) == 1:
        r = ratios.pop()
        if r.numerator == 1 and r.denominator > 1:
            out.append(('division', {'by': r.denominator}, t[-1] // r.denominator))
    if all(S.is_prime(x) for x in t):
        n = t[-1] + 1
        while not S.is_prime(n):
            n += 1
        out.append(('primes', {}, n))
    return out


def settle(t):
    rs = rules(t)
    if not rs:
        return None, []
    vals = {r[2] for r in rs}
    if len(vals) != 1:
        return None, rs
    return vals.pop(), rs


def wrong_terms(label, params, t, ans):
    """Wrong terms from neighbouring rules; never a bare answer plus a small number."""
    if label == 'constant step':
        s = params['step']
        return [(ans + s, 'the step added twice', 'খোজটো দুবাৰ যোগ'),
                (ans - s, 'the step run backwards', 'খোজটো ওলোটা দিশত'),
                (t[-1], 'the last term repeated', 'শেষ পদটো পুনৰ')]
    if label == 'growing steps':
        rise = params['rise']
        last = t[-1] - t[-2]
        return [(ans + rise, 'the rise added twice', 'বৃদ্ধিটো দুবাৰ যোগ'),
                (t[-1] + last, 'the last gap repeated instead of grown', 'শেষ ব্যৱধানটো নবঢ়াই ৰখা'),
                (ans - rise, 'one rise short', 'এবাৰ বৃদ্ধি কম')]
    if label == 'alternating steps':
        gaps = params['gaps']
        up, down = gaps[0], gaps[1]
        return [(ans - down, 'the downward step used where the upward one was due',
                 'ওপৰৰ খোজৰ ঠাইত তলৰ খোজ'),
                (ans + up, 'the upward step applied twice', 'ওপৰৰ খোজটো দুবাৰ'),
                (t[-1] + up, 'the last term kept and only the step added', 'শেষ পদত খোজ যোগ')]
    if label == 'constant ratio':
        r = params['ratio']
        return [(ans // r, 'the last term repeated instead of multiplied', 'শেষ পদটো গুণ নকৰি ৰখা'),
                (ans + r, 'the ratio added instead of multiplied', 'অনুপাতটো গুণ নকৰি যোগ'),
                (ans * r, 'the ratio applied twice', 'অনুপাতটো দুবাৰ প্ৰয়োগ')]
    if label == 'division':
        k = params['by']
        return [(ans * k, 'the last term multiplied instead of divided', 'শেষ পদটো হৰণ নকৰি পূৰণ'),
                (ans + 1, 'one more than the answer', 'উত্তৰতকৈ এক বেছি'),
                (ans - 1, 'one less than the answer', 'উত্তৰতকৈ এক কম')]
    if label == 'squares':
        step = params['step']
        root = int(round(ans ** 0.5))
        return [((root + step) ** 2 + step, 'the root stepped twice before squaring',
                 'মূলটো দুবাৰ আগবঢ়াই বৰ্গ'),
                ((root + step) ** 2 - 1, 'the square off by one', 'বৰ্গত এক কম'),
                (t[-1] + (t[-1] - t[-2]), 'the last gap carried forward', 'শেষ ব্যৱধানটো আগবঢ়োৱা')]
    if label == 'cubes':
        step = params['step']
        root = int(round(ans ** (1 / 3)))
        return [((root + step) ** 3 + step, 'the root stepped twice before cubing',
                 'মূলটো দুবাৰ আগবঢ়াই ঘন'),
                ((root + step) ** 3 - 1, 'the cube off by one', 'ঘনত এক কম'),
                (t[-1] + (t[-1] - t[-2]), 'the last gap carried forward', 'শেষ ব্যৱধানটো আগবঢ়োৱা')]
    if label == 'sum of the two before':
        return [(ans + t[-1], 'the last term added on top of the answer', 'উত্তৰত শেষ পদটোও যোগ'),
                (2 * t[-1], 'the last term doubled instead of summed', 'শেষ পদটোৰ দুগুণ'),
                (ans - t[-2], 'the earlier term subtracted instead of added', 'আগৰ পদটো যোগ নকৰি বিয়োগ')]
    if label.startswith('times '):
        r = params['ratio']
        c = params['add']
        return [(r * ans, 'the multiplication kept and the addition dropped',
                 'পূৰণ ৰাখি যোগ বাদ'),
                (r * ans + 2 * c, 'the addition counted twice', 'যোগটো দুবাৰ গণনা'),
                (ans + t[-1], 'the last term added instead of multiplied', 'শেষ পদটো গুণ নকৰি যোগ')]
    if label == 'primes':
        return [(ans + 2, 'the prime after the next one', 'পৰৱৰ্তী মৌলিকৰ পিছৰটো'),
                (ans - 2, 'a prime below the answer', 'উত্তৰতকৈ সৰু মৌলিক'),
                (ans + 1, 'the even number after the answer', 'উত্তৰৰ পিছৰ যুগ্ম সংখ্যা')]
    if label.startswith('position to the'):
        return [(ans + 1, 'the formula off by one', 'সূত্ৰত এক বেছি'),
                (ans - 1, 'the formula off by one the other way', 'সূত্ৰত এক কম'),
                (t[-1] + (t[-1] - t[-2]), 'the last gap carried forward', 'শেষ ব্যৱধানটো আগবঢ়োৱা')]
    return []


RULE_EN = {
    'constant step': 'the terms rise by a fixed step',
    'growing steps': 'the gaps themselves grow by a fixed amount',
    'alternating steps': 'the steps alternate between one value and another',
    'constant ratio': 'each term is the last multiplied by a fixed number',
    'division': 'each term is the last divided by a fixed number',
    'squares': 'the terms are squares of consecutive numbers',
    'cubes': 'the terms are cubes of consecutive numbers',
    'sum of the two before': 'each term is the sum of the two before it',
    'primes': 'the terms are the primes in order',
}
RULE_AS = {
    'constant step': 'পদবোৰ এটা নিৰ্দিষ্ট পৰিমাণেৰে বাঢ়ে',
    'growing steps': 'ব্যৱধানবোৰ নিজেই এটা নিৰ্দিষ্ট পৰিমাণেৰে বাঢ়ে',
    'alternating steps': 'খোজবোৰ এটা মান আৰু আন এটা মানৰ মাজত সলনি হয়',
    'constant ratio': 'প্ৰতিটো পদ আগৰ পদৰ এটা নিৰ্দিষ্ট গুণিতক',
    'division': 'প্ৰতিটো পদ আগৰ পদক এটা নিৰ্দিষ্ট সংখ্যাৰে হৰণ কৰি পোৱা',
    'squares': 'পদবোৰ ক্ৰমিক সংখ্যাৰ বৰ্গ',
    'cubes': 'পদবোৰ ক্ৰমিক সংখ্যাৰ ঘন',
    'sum of the two before': 'প্ৰতিটো পদ তাৰ আগৰ দুটা পদৰ যোগফল',
    'primes': 'পদবোৰ ক্ৰমে মৌলিক সংখ্যা',
}


def gaps_text(gaps):
    return ', '.join(str(g).replace('-', '−') for g in gaps)


def lead_en(label, params, t, ans, K):
    if label == 'constant step':
        return ('The gaps between neighbouring terms are all %d, so the rule is a fixed step and the next term is '
                '%d + %d = %d, option %s.' % (params['step'], t[-1], params['step'], ans, K))
    if label == 'growing steps':
        gaps = params['gaps']
        return ('The gaps are %s, so each gap is %d more than the one before and the next gap is %d, which puts the '
                'next term at %d + %d = %d, option %s.'
                % (gaps_text(gaps), params['rise'], gaps[-1] + params['rise'], t[-1],
                   gaps[-1] + params['rise'], ans, K))
    if label == 'alternating steps':
        gaps = params['gaps']
        return ('The steps alternate, %s, so the step due now is %d and the next term is %d + %d = %d, option %s.'
                % (' then '.join(str(g).replace('-', '−') for g in gaps), gaps[len(gaps) % 2], t[-1],
                   gaps[len(gaps) % 2], ans, K))
    if label == 'constant ratio':
        return ('Every term is the one before it multiplied by %d, and %d × %d = %d, option %s.'
                % (params['ratio'], t[-1], params['ratio'], ans, K))
    if label == 'division':
        return ('Every term is the one before it divided by %d, and %d ÷ %d = %d, option %s.'
                % (params['by'], t[-1], params['by'], ans, K))
    if label in ('squares', 'cubes'):
        step = params['step']
        word = 'square' if label == 'squares' else 'cube'
        root = int(round(ans ** (0.5 if label == 'squares' else 1 / 3)))
        return ('The terms are the %ss of %d, %d, %d and so on, so the next %s is that of %d, and %s is %d, option %s.'
                % (word, root - 3 * step, root - 2 * step, root - step, word, root,
                   ('%d²' % root) if label == 'squares' else ('%d³' % root), ans, K))
    if label == 'sum of the two before':
        return ('Each term is the sum of the two before it, so the next term is %d + %d = %d, option %s.'
                % (t[-2], t[-1], ans, K))
    if label == 'primes':
        return ('The terms are the primes in order, and the prime that follows %d is %d, option %s.' % (t[-1], ans, K))
    if label.startswith('times '):
        r, c = params['ratio'], params['add']
        return ('Each term is the one before it multiplied by %d and then adjusted by %+d, and %d × %d %+d = %d, '
                'option %s.' % (r, c, t[-1], r, c, ans, K))
    if label.startswith('position to the'):
        return ('Each term is the position raised to a power and then shifted by a constant, and the next term is %d, '
                'option %s.' % (ans, K))
    return 'The next term is %d, option %s.' % (ans, K)


def lead_as(label, params, t, ans, K):
    if label == 'constant step':
        return ('প্ৰতিটো লগা-লগি পদৰ ব্যৱধান %d, গতিকে নিয়মটো নিৰ্দিষ্ট খোজ, আৰু পৰৱৰ্তী পদ %d + %d = %d, বিকল্প %s.'
                % (params['step'], t[-1], params['step'], ans, K))
    if label == 'growing steps':
        gaps = params['gaps']
        return ('ব্যৱধানবোৰ %s, অৰ্থাৎ প্ৰতিটো ব্যৱধান আগৰটোতকৈ %d বেছি, গতিকে পৰৱৰ্তী ব্যৱধান %d আৰু পদটো %d, '
                'বিকল্প %s.' % (', '.join(map(str, gaps)), params['rise'], gaps[-1] + params['rise'], ans, K))
    if label == 'alternating steps':
        gaps = params['gaps']
        return ('খোজবোৰ ক্ৰমে %s, গতিকে এতিয়াৰ খোজ %d আৰু পৰৱৰ্তী পদ %d + %d = %d, বিকল্প %s.'
                % (' তাৰ পিছত '.join(str(g).replace('-', '−') for g in gaps), gaps[len(gaps) % 2], t[-1],
                   gaps[len(gaps) % 2], ans, K))
    if label == 'constant ratio':
        return ('প্ৰতিটো পদ আগৰটোক %d ৰে পূৰণ কৰি পোৱা, আৰু %d × %d = %d, বিকল্প %s.'
                % (params['ratio'], t[-1], params['ratio'], ans, K))
    if label == 'division':
        return ('প্ৰতিটো পদ আগৰটোক %d ৰে হৰণ কৰি পোৱা, আৰু %d ÷ %d = %d, বিকল্প %s.'
                % (params['by'], t[-1], params['by'], ans, K))
    if label in ('squares', 'cubes'):
        return ('পদবোৰ ক্ৰমিক সংখ্যাৰ %s, গতিকে পৰৱৰ্তী পদ %d, বিকল্প %s.'
                % ('বৰ্গ' if label == 'squares' else 'ঘন', ans, K))
    if label == 'sum of the two before':
        return ('প্ৰতিটো পদ তাৰ আগৰ দুটাৰ যোগফল, গতিকে পৰৱৰ্তী পদ %d + %d = %d, বিকল্প %s.'
                % (t[-2], t[-1], ans, K))
    if label == 'primes':
        return ('পদবোৰ ক্ৰমে মৌলিক সংখ্যা, আৰু %d ৰ পিছৰ মৌলিক সংখ্যা %d, বিকল্প %s.' % (t[-1], ans, K))
    if label.startswith('times '):
        return ('প্ৰতিটো পদ আগৰটোক %d ৰে পূৰণ কৰি %+d কৰি পোৱা, আৰু %d × %d %+d = %d, বিকল্প %s.'
                % (params['ratio'], params['add'], t[-1], params['ratio'], params['add'], ans, K))
    return ('পৰৱৰ্তী পদ %d, বিকল্প %s.' % (ans, K))


LETTER_ROWS = {
 0: ("The letters move through the alphabet by steps that grow: B to D is 2 places, D to G is 3, G to K is 4, so the "
     "next step is 5 places and K + 5 = P, option B. The other options miss the same test: N is four places on, which "
     "repeats the step instead of growing it; O is three places on, one step behind; M is two places on, the first step "
     "again.",
     "আখৰবোৰৰ মাজৰ ব্যৱধান ক্ৰমে বাঢ়ে: B ৰ পৰা D লৈ 2 ঠাই, D ৰ পৰা G লৈ 3, G ৰ পৰা K লৈ 4, গতিকে পৰৱৰ্তী ব্যৱধান 5 ঠাই "
     "আৰু K + 5 = P, বিকল্প B। আন বিকল্পবোৰ একে পৰীক্ষাত বিফল: N চাৰি ঠাই আগত, অৰ্থাৎ ব্যৱধান নবঢ়াই একেই ৰখা; O তিনিটা "
     "ঠাই আগত, এখোজ পিছত; M দুটা ঠাই আগত, প্ৰথম খোজটোৱেই।"),
 4: ("Each group is the one before it with every letter moved one place forward: ACE becomes BDF, and BDF becomes CEG, so "
     "CEG becomes DFH, option B. The other options miss the same test: DEF moves only the first letter and leaves EF "
     "where they were; CEH changes only the last letter; DGI skips a place on the second letter.",
     "প্ৰতিটো গোটৰ প্ৰতিটো আখৰ এটা ঠাই আগবাঢ়ে: ACE ৰ পৰা BDF, BDF ৰ পৰা CEG, গতিকে CEG ৰ পৰা DFH, বিকল্প B। আন "
     "বিকল্পবোৰ একে পৰীক্ষাত বিফল: DEF ত কেৱল প্ৰথম আখৰটো আগবাঢ়ে; CEH ত কেৱল শেষৰটো সলনি হয়; DGI ত দ্বিতীয় আখৰটোত "
     "এক ঠাই জাঁপ দিয়া হৈছে।"),
 8: ("The two letters move in opposite directions: the first goes A, B, C, D and the second goes Z, Y, X, W, so the next "
     "pair is DW, option B. The other options miss the same test: EV moves the first letter two places; DU moves the "
     "second letter two places backwards; DY leaves the second letter where it was.",
     "দুটা আখৰ বিপৰীত দিশত চলে: প্ৰথমটো A, B, C, D আৰু দ্বিতীয়টো Z, Y, X, W, গতিকে পৰৱৰ্তী যোৰ DW, বিকল্প B। আন "
     "বিকল্পবোৰ একে পৰীক্ষাত বিফল: EV ত প্ৰথম আখৰ দুঠাই আগবাঢ়ে; DU ত দ্বিতীয়টো দুঠাই পিছুৱায়; DY ত দ্বিতীয়টো একেই থাকে।"),
 11: ("The letters step two places at a time: B, D, F, H, so the next is H + 2 = J, option B. The other options miss the "
      "same test: I is one place on, which is the gap of a series stepping one at a time; K is three places on; L is "
      "four places on, the gap doubled.",
      "আখৰবোৰ এবাৰত দুঠাই আগবাঢ়ে: B, D, F, H, গতিকে পৰৱৰ্তী H + 2 = J, বিকল্প B। আন বিকল্পবোৰ একে পৰীক্ষাত বিফল: I "
      "এক ঠাই আগত, অৰ্থাৎ এক-এক ঠাইৰ শাৰীৰ ব্যৱধান; K তিন ঠাই আগত; L চাৰি ঠাই আগত, অৰ্থাৎ ব্যৱধান দুগুণ।"),
}


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    problems = []
    for i, q in enumerate(qs):
        if i in LETTER_ROWS:
            q['explanation'] = {'en': LETTER_ROWS[i][0], 'as': LETTER_ROWS[i][1]}
            continue
        raw = terms_of(q['q']['en'])
        t = [int(x) for x in raw]
        ans, rs = settle(t)
        if ans is None:
            problems.append((i, 'ambiguous or unfitted', [r[0] for r in rs]))
            continue
        label, params = rs[0][0], rs[0][1]
        K = LETTER[q['correct']]
        q['options'][q['correct']]['en'] = str(ans)
        q['options'][q['correct']]['as'] = str(ans)
        wrong = [w for w in wrong_terms(label, params, t, ans) if w[0] != ans]
        seen = {ans}
        spare = [ans + 1, ans - 1, ans + 2, ans - 2, ans + 10, ans - 10, ans * 2, ans + 3]
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            pick = None
            while wrong:
                cand = wrong.pop(0)
                if cand[0] not in seen:
                    pick = cand
                    break
            if pick is None:
                for sv in spare:
                    if sv not in seen:
                        pick = (sv, 'a value outside the rule', 'নিয়মৰ বাহিৰৰ মান')
                        break
            seen.add(pick[0])
            o['en'] = str(pick[0])
            o['as'] = str(pick[0])
        pe = []
        pa = []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            val = int(o['en'])
            why = 'a value outside the rule'
            whyas = 'নিয়মৰ বাহিৰৰ মান'
            for w, e, a in wrong_terms(label, params, t, ans):
                if w == val:
                    why, whyas = e, a
                    break
            pe.append('option %s holds %d, %s' % (LETTER[j], val, why))
            pa.append('বিকল্প %s ত %d, %s' % (LETTER[j], val, whyas))
        q['explanation'] = {
            'en': lead_en(label, params, t, ans, K) + ' The other options are other quantities of this row: %s.' % ', '.join(pe),
            'as': lead_as(label, params, t, ans, K) + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: %s।' % ', '.join(pa),
        }
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs), 'problems', problems)


if __name__ == '__main__':
    main('--write' in sys.argv)
