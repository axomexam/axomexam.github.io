"""Batch 1080: number and alphabet series — the rule is named, the working is shown, in both languages."""
import json
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1080')
import render
import sr

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/number-alphabet-series/'
     'question-001.json')


def diff_text(d):
    return ', '.join(str(x) for x in d)


def model_en(name, det, seq, last, key):
    if name == 'constant_difference':
        return ('The gap between neighbouring terms never changes: %s each time. So the next term is the last one plus '
                'that gap, %d + %d = %s. Check: "the series steps by %d".'
                % (diff_text(det['diffs']), last, det['d'], key, det['d']))
    if name == 'constant_ratio':
        return ('Each term is the one before multiplied by the same number, %d. So the next term is %d x %d = %s. '
                'Check: "the series multiplies by %d".' % (det['r'], last, det['r'], key, det['r']))
    if name == 'second_difference':
        return ('The gaps between the terms are %s, and those gaps themselves grow by %d each step. The next gap is '
                'therefore %d + %d = %d, and the next term is %d + %d = %s. Check: "the gaps grow by %d".'
                % (diff_text(det['diffs']), det['dd'], det['diffs'][-1], det['dd'], det['diffs'][-1] + det['dd'],
                   last, det['diffs'][-1] + det['dd'], key, det['dd']))
    if name == 'third_difference':
        return ('The first gaps are %s, the second gaps %s, and the third gaps stay at %d. Carrying that back: the next '
                'second gap is %d, the next first gap is %d, and the next term is %d + %d = %s. Check: "the third gaps '
                'are flat at %d".'
                % (diff_text(det['diffs']), diff_text(det['dd']), det['ddd'][0], det['dd'][-1] + det['ddd'][0],
                   det['diffs'][-1] + det['dd'][-1] + det['ddd'][0], last,
                   det['diffs'][-1] + det['dd'][-1] + det['ddd'][0], key, det['ddd'][0]))
    if name == 'interleaved':
        which = 'odd-placed' if len(seq) % 2 == 0 else 'even-placed'
        return ('The series is really two series woven together. The odd-placed terms are %s, moving by %d, and the '
                'even-placed terms are %s, moving by %d. The missing term sits in the %s series, so it is %d + %d = %s. '
                'Reading the series as one single step is what makes it look irregular. Check: "the %s terms step by %d".'
                % (', '.join(map(str, det['odd'])), det['d1'], ', '.join(map(str, det['even'])), det['d2'], which,
                   det['odd'][-1] if which == 'odd-placed' else det['even'][-1],
                   det['d1'] if which == 'odd-placed' else det['d2'], key, which,
                   det['d1'] if which == 'odd-placed' else det['d2']))
    if name == 'affine':
        k, c = det['k'], det['c']
        sign = 'plus' if c >= 0 else 'minus'
        return ('Each term is built from the one before by multiplying by %d and then %s %d: %d x %d %s %d = %s. Check: '
                '"each term is %d times the one before %s %d".'
                % (k, sign, abs(c), last, k, '+' if c >= 0 else '-', abs(c), key, k, sign, abs(c)))
    if name == 'primes':
        return ('Every term is a prime number and they are consecutive, with no prime left out between them. The prime '
                'after %d is %s, so that is the next term. Check: "%s is the next prime after %d".' % (last, key, key, last))
    return None


def model_as(name, det, seq, last, key):
    if name == 'constant_difference':
        return ('দুয়োটা ওচৰা-ওচৰি পদৰ মাজৰ পাৰ্থক্য প্ৰতিবাৰ একেই: %s। অৰ্থাৎ শ্ৰেণীটো এটা সমান্তৰ শ্ৰেণী, প্ৰতিটো পদ '
                'আগৰটোৰ পৰা সদৃশ পৰিমাণে আগবাঢ়ে। সেয়ে পৰৱৰ্তী পদ %d + %d = %s। পৰীক্ষা: "শ্ৰেণীটো %d ৰে আগবাঢ়ে"।'
                % (diff_text(det['diffs']), last, det['d'], key, det['d']))
    if name == 'constant_ratio':
        return ('প্ৰতিটো পদ আগৰটোৰ পৰা %d ৰে পূৰণ কৰি পোৱা হৈছে, অৰ্থাৎ শ্ৰেণীটো এটা গুণোত্তৰ শ্ৰেণী আৰু অনুপাত '
                'সদায় একেই থাকে। সেয়ে পৰৱৰ্তী পদ %d x %d = %s। পৰীক্ষা: "শ্ৰেণীটো %d ৰে পূৰণ হয়"।'
                % (det['r'], last, det['r'], key, det['r']))
    if name == 'second_difference':
        return ('পদবোৰৰ মাজৰ পাৰ্থক্য %s, আৰু সেই পাৰ্থক্যবোৰ নিজেই প্ৰতিবাৰ %d ৰে বাঢ়ে। সেয়ে পৰৱৰ্তী পাৰ্থক্য %d + %d '
                '= %d, আৰু পৰৱৰ্তী পদ %d + %d = %s। পৰীক্ষা: "পাৰ্থক্য %d ৰে বাঢ়ে"।'
                % (diff_text(det['diffs']), det['dd'], det['diffs'][-1], det['dd'], det['diffs'][-1] + det['dd'], last,
                   det['diffs'][-1] + det['dd'], key, det['dd']))
    if name == 'third_difference':
        return ('প্ৰথম পাৰ্থক্য %s, দ্বিতীয় পাৰ্থক্য %s, আৰু তৃতীয় পাৰ্থক্য সদায় %d। ঘূৰাই হিচাপ কৰিলে পৰৱৰ্তী দ্বিতীয় '
                'পাৰ্থক্য %d, পৰৱৰ্তী প্ৰথম পাৰ্থক্য %d, আৰু পৰৱৰ্তী পদ %d + %d = %s। পৰীক্ষা: "তৃতীয় পাৰ্থক্য %d"।'
                % (diff_text(det['diffs']), diff_text(det['dd']), det['ddd'][0], det['dd'][-1] + det['ddd'][0],
                   det['diffs'][-1] + det['dd'][-1] + det['ddd'][0], last,
                   det['diffs'][-1] + det['dd'][-1] + det['ddd'][0], key, det['ddd'][0]))
    if name == 'interleaved':
        which = 'অযুগ্ম স্থানৰ' if len(seq) % 2 == 0 else 'যুগ্ম স্থানৰ'
        return ('শ্ৰেণীটো আচলতে দুটা শ্ৰেণী সলনি সলনি কৰি লিখা হৈছে। অযুগ্ম স্থানৰ পদ %s, %d ৰে আগবাঢ়ে; যুগ্ম স্থানৰ পদ '
                '%s, %d ৰে আগবাঢ়ে। হেৰোৱা পদটো %s শ্ৰেণীত পৰে, সেয়ে %d + %d = %s। পৰীক্ষা: "%s পদ %d ৰে আগবাঢ়ে"।'
                % (', '.join(map(str, det['odd'])), det['d1'], ', '.join(map(str, det['even'])), det['d2'], which,
                   det['odd'][-1] if which == 'অযুগ্ম স্থানৰ' else det['even'][-1],
                   det['d1'] if which == 'অযুগ্ম স্থানৰ' else det['d2'], key, which,
                   det['d1'] if which == 'অযুগ্ম স্থানৰ' else det['d2']))
    if name == 'affine':
        k, c = det['k'], det['c']
        return ('প্ৰতিটো পদ আগৰটোক %d ৰে পূৰণ কৰি %d %s পোৱা যায়: %d x %d %s %d = %s। পৰীক্ষা: "প্ৰতিটো পদ আগৰটোৰ %d '
                'গুণ %s %d"।' % (k, abs(c), 'যোগ' if c >= 0 else 'বিয়োগ', last, k, '+' if c >= 0 else '-', abs(c), key,
                                 k, 'যোগ' if c >= 0 else 'বিয়োগ', abs(c)))
    if name == 'primes':
        return ('প্ৰতিটো পদ মৌলিক সংখ্যা আৰু সিহঁত ক্ৰমিক — মাজত কোনো মৌলিক সংখ্যা এৰা নাই। %d ৰ পিছৰ মৌলিক সংখ্যা %s, '
                'সেয়ােই পৰৱৰ্তী পদ। পৰীক্ষা: "%d ৰ পিছত %s মৌলিক"।' % (last, key, last, key))
    return None


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        fam, want, hits, x = sr.solve(q)
        assert hits == [q['correct']], (i, fam, want, hits, q['correct'])
        key = q['options'][q['correct']]['en']
        if fam == 'number':
            e = model_en(x['name'], x['det'], x['seq'], x['seq'][-1], key)
            a = model_as(x['name'], x['det'], x['seq'], x['seq'][-1], key)
        elif fam == 'letter':
            nums = x['nums']
            e = ('Read the letters as numbers, A = 1 up to Z = 26: %s. %s'
                 % (', '.join('%s = %d' % (c, n) for c, n in zip(x['letters'], nums)),
                    model_en(x['name'], x['det'], nums, nums[-1], ord(key) - 64)))
            a = ('আখৰবোৰক সংখ্যা হিচাপে পঢ়ক, A = 1 ৰ পৰা Z = 26 লৈ: %s। %s'
                 % (', '.join('%s = %d' % (c, n) for c, n in zip(x['letters'], nums)),
                    model_as(x['name'], x['det'], nums, nums[-1], ord(key) - 64)))
        else:
            e = ('Two chains run side by side here, one of letters and one of numbers: %s. The letters move %+d place(s) '
                 'each time and the numbers %+d, so the next item is %s%d, the answer %s. Check: "the letter steps %+d and '
                 'the number steps %+d".'
                 % (', '.join('%s%d' % (c, n) for c, n in zip(x['letters'], x['nums'])), x['ld'], x['nd'],
                    chr(ord(x['letters'][-1]) + x['ld']), x['nums'][-1] + x['nd'], key, x['ld'], x['nd']))
            a = ('ইয়াত দুটা শৃংখলা একেলগে চলিছে — এটা আখৰৰ, এটা সংখ্যাৰ: %s। আখৰবোৰে প্ৰতিবাৰ %+d স্থান আৰু সংখ্যাবোৰে '
                 '%+d সৰে, সেয়ে পৰৱৰ্তী পদ %s%d, অৰ্থাৎ %s। পৰীক্ষা: "আখৰে %+d আৰু সংখ্যাই %+d সৰে"।'
                 % (', '.join('%s%d' % (c, n) for c, n in zip(x['letters'], x['nums'])), x['ld'], x['nd'],
                    chr(ord(x['letters'][-1]) + x['ld']), x['nums'][-1] + x['nd'], key, x['ld'], x['nd']))
        assert e and a, (i, fam)
        q['explanation'] = {'en': e, 'as': a}
    render.save(F, qs)
    bad = [i for i, q in enumerate(qs) if sr.solve(q)[2] != [q['correct']]]
    print('rows', len(qs), 'unconfirmed', bad)


if __name__ == '__main__':
    main()
