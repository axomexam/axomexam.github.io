"""Write the average explanations from each row's own numbers, naming every wrong option."""
import json
import re
import sys

P = 'data/exams/dhs-dme-technical/numerical-aptitude/arithmetic/average/question-001.json'
LETTER = 'ABCD'
WORDS = {'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10}


def fmt(x):
    if abs(x - round(x)) < 1e-9:
        return str(int(round(x)))
    return ('%.2f' % x).rstrip('0').rstrip('.')


def parse(q):
    s = q['q']['en']
    d = {'stem': s}
    m = re.search(r'average of (\d+) numbers is (\d+)\. If the average of the first (\w+) is (\d+) and of the last (\w+) is (\d+)', s)
    if m:
        n, a = int(m.group(1)), int(m.group(2))
        p = WORDS.get(m.group(3)) or int(m.group(3))
        ap = int(m.group(4))
        qn = WORDS.get(m.group(5)) or int(m.group(5))
        aq = int(m.group(6))
        d.update(fam='overlap', n=n, a=a, p=p, ap=ap, q=qn, aq=aq, ans=p * ap + qn * aq - n * a)
        d['wrong'] = {fmt(n * a): 'the total of all eleven', fmt(p * ap + qn * aq): 'the two group totals added',
                      fmt(a): 'the overall average'}
        return d
    m = re.search(r'class of (\d+) students is (\d+) years\. When the teacher joins, the average becomes (\d+)', s)
    if m:
        n, a, b = [int(g) for g in m.groups()]
        d.update(fam='teacher', n=n, a=a, b=b, ans=(n + 1) * b - n * a)
        d['wrong'] = {fmt(n * a): 'the class total', fmt((n + 1) * b): 'the new total', fmt(b): 'the new average'}
        return d
    m = re.search(r'Find the average of the squares of the first (\d+) natural numbers', s)
    if m:
        n = int(m.group(1))
        d.update(fam='squares', n=n, ans=(n + 1) * (2 * n + 1) / 6)
        d['wrong'] = {fmt((n + 1) / 2): 'the average of the numbers themselves',
                      fmt(n * (n + 1) * (2 * n + 1) / 6): 'the sum of the squares, not divided by n'}
        return d
    m = re.search(r'Find the average of the first (\d+) natural numbers', s)
    if m:
        n = int(m.group(1))
        d.update(fam='naturals', n=n, ans=(n + 1) / 2)
        d['wrong'] = {fmt(n): 'the last number', fmt(n / 2): 'half of the last number'}
        return d
    m = re.search(r'Find the average of all integers from (\d+) to (\d+) inclusive', s)
    if m:
        a, b = [int(g) for g in m.groups()]
        d.update(fam='range', a=a, b=b, ans=(a + b) / 2)
        d['wrong'] = {fmt(b - a): 'the width of the range', fmt(a): 'the first number', fmt(b): 'the last number'}
        return d
    m = re.search(r'Find the average of ([0-9, ]+)\.', s)
    if m:
        xs = [int(v) for v in re.findall(r'\d+', m.group(1))]
        d.update(fam='list', xs=xs, ans=sum(xs) / len(xs))
        d['wrong'] = {fmt(sum(xs)): 'the total, not divided by the count',
                      fmt((xs[0] + xs[-1]) / 2) if (xs[0] + xs[-1]) % 2 else fmt(xs[-1]): 'the last number',
                      fmt(xs[0]): 'the first number'}
        return d
    m = re.search(r'average of (\d+) numbers is (\d+)\. When a new number (\d+) is included, the new average is', s)
    if m:
        n, a, x = [int(g) for g in m.groups()]
        d.update(fam='include', n=n, a=a, x=x, ans=(n * a + x) / (n + 1))
        d['wrong'] = {fmt(n * a + x): 'the new total', fmt((a + x) / 2): 'the two averages averaged'}
        return d
    m = re.search(r'average of (\d+) numbers is (\d+)\. If one number (\d+) is removed, the new average is', s)
    if m:
        n, a, x = [int(g) for g in m.groups()]
        d.update(fam='remove', n=n, a=a, x=x, ans=(n * a - x) / (n - 1))
        d['wrong'] = {fmt(n * a - x): 'the new total', fmt(n * a): 'the old total'}
        return d
    m = re.search(r'(\d+) students is (\d+) years\. If a student aged (\d+) is replaced by one aged (\d+), the new average', s)
    if m:
        n, a, old, new = [int(g) for g in m.groups()]
        d.update(fam='replace', n=n, a=a, old=old, new=new, ans=a + (new - old) / n)
        d['wrong'] = {fmt(a + (new - old)): 'the rise added once, not spread over the class',
                      fmt(new): 'the new age', fmt(a): 'the old average'}
        return d
    m = re.search(r'at (\d+) km/h and returns at (\d+) km/h', s)
    if m:
        a, b = [int(g) for g in m.groups()]
        d.update(fam='speed', a=a, b=b, ans=2 * a * b / (a + b))
        d['wrong'] = {fmt((a + b) / 2): 'the two speeds simply averaged',
                      fmt(a + b): 'the speeds added', fmt(b): 'the faster speed'}
        return d
    m = re.search(r'(\d+) students have an average of (\d+) marks and (\d+) students have an average of (\d+) marks', s)
    if m:
        n1, a1, n2, a2 = [int(g) for g in m.groups()]
        d.update(fam='weighted', n1=n1, a1=a1, n2=n2, a2=a2, ans=(n1 * a1 + n2 * a2) / (n1 + n2))
        d['wrong'] = {fmt((a1 + a2) / 2): 'the two averages averaged without the counts',
                      fmt(n1 * a1 + n2 * a2): 'the marks total'}
        return d
    m = re.search(r'average of (\d+) runs in (\d+) innings\. How many runs must he score in the next innings to raise his average to (\d+)', s)
    if m:
        a, n, t = [int(g) for g in m.groups()]
        d.update(fam='batsman', a=a, n=n, t=t, ans=t * (n + 1) - a * n)
        d['wrong'] = {fmt(t - a): 'the gap between the two averages', fmt(t * (n + 1)): 'the new total',
                      fmt(a * n): 'the runs already made'}
        return d
    m = re.search(r'average age of (\d+) children is (\d+) years\. What will be their average age after (\d+) years', s)
    if m:
        n, a, k = [int(g) for g in m.groups()]
        d.update(fam='age', n=n, a=a, k=k, ans=a + k)
        d['wrong'] = {fmt(a): 'the present average', fmt(a + k * n): 'the rise multiplied by the number of children'}
        return d
    m = re.search(r'average of (\d+) numbers is (\d+)\. If (\d+) of them are ([0-9, ]+), find the missing number', s)
    if m:
        n, a = int(m.group(1)), int(m.group(2))
        xs = [int(v) for v in re.findall(r'\d+', m.group(4))]
        d.update(fam='missing', n=n, a=a, xs=xs, ans=n * a - sum(xs))
        d['wrong'] = {fmt(n * a): 'the total of all the numbers', fmt(sum(xs)): 'the sum of the given numbers',
                      fmt(a): 'the average'}
        return d
    m = re.search(r'total marks obtained by a student in (\d+) subjects is (\d+)', s)
    if m:
        n, t = [int(g) for g in m.groups()]
        d.update(fam='total', n=n, t=t, ans=t / n)
        d['wrong'] = {fmt(t): 'the total marks', fmt(n): 'the number of subjects'}
        return d
    return d


AS_WHY = {
 'the total of all eleven': 'এঘাৰোটাৰ মুঠ', 'the two group totals added': 'দুই দলৰ মুঠ যোগ কৰা',
 'the overall average': 'গোটেই গড়টোৱেই', 'the class total': 'শ্ৰেণীৰ মুঠ', 'the new total': 'নতুন মুঠ',
 'the new average': 'নতুন গড়', 'the average of the numbers themselves': 'সংখ্যাবোৰৰ নিজৰ গড়',
 'the sum of the squares, not divided by n': 'বৰ্গৰ যোগফল, n ৰে হৰণ নকৰা', 'the last number': 'শেষৰ সংখ্যা',
 'half of the last number': 'শেষৰ সংখ্যাৰ আধা', 'the width of the range': 'পৰিসৰৰ প্ৰস্থ',
 'the first number': 'প্ৰথম সংখ্যা', 'the total, not divided by the count': 'মুঠ, সংখ্যাৰে হৰণ নকৰা',
 'the two averages averaged': 'দুই গড়ৰ সৰল গড়', 'the old total': 'পুৰণি মুঠ',
 'the rise added once, not spread over the class': 'বৃদ্ধি এবাৰেই যোগ, শ্ৰেণীত ভগা নাই',
 'the new age': 'নতুন বয়স', 'the old average': 'পুৰণি গড়',
 'the two speeds simply averaged': 'দুই গতিৰ সৰল গড়', 'the speeds added': 'গতি দুটা যোগ কৰা',
 'the faster speed': 'বেগী গতি', 'the two averages averaged without the counts': 'সংখ্যা নলৈ দুই গড়ৰ সৰল গড়',
 'the marks total': 'মাৰ্কৰ মুঠ', 'the gap between the two averages': 'দুই গড়ৰ ব্যৱধান',
 'the runs already made': 'ইতিমধ্যে কৰা ৰান', 'the present average': 'বৰ্তমান গড়',
 'the rise multiplied by the number of children': 'বৃদ্ধি শিশুৰ সংখ্যাৰে পূৰণ কৰা',
 'the sum of the given numbers': 'দিয়া সংখ্যাবোৰৰ যোগফল', 'the average': 'গড়টোৱেই',
 'the total marks': 'মুঠ নম্বৰ', 'the number of subjects': 'বিষয়ৰ সংখ্যা',
}


def name(d, opt):
    for val, why in d.get('wrong', {}).items():
        if val and str(val).replace(' ', '') == str(opt).replace(' ', ''):
            return why
        try:
            if val and abs(float(val) - float(str(opt).split()[0])) < 0.02:
                return why
        except (TypeError, ValueError):
            pass
    return 'a figure from this row that is not the answer'


def lead(d, K):
    f = d['fam']
    if f == 'overlap':
        return ('The first %d numbers total %d and the last %d total %d, and together they count the middle number twice, '
                'so that number is %d + %d − %d = %s, option %s.'
                % (d['p'], d['p'] * d['ap'], d['q'], d['q'] * d['aq'], d['p'] * d['ap'], d['q'] * d['aq'],
                   d['n'] * d['a'], fmt(d['ans']), K),
                'প্ৰথম %d টাৰ মুঠ %d আৰু শেষ %d টাৰ মুঠ %d, আৰু একেলগে সিহঁতে মাজৰ সংখ্যাটো দুবাৰ গণে, গতিকে সংখ্যাটো '
                '%d + %d − %d = %s, বিকল্প %s।'
                % (d['p'], d['p'] * d['ap'], d['q'], d['q'] * d['aq'], d['p'] * d['ap'], d['q'] * d['aq'],
                   d['n'] * d['a'], fmt(d['ans']), K))
    if f == 'teacher':
        return ('The class total is %d × %d = %d, and with the teacher the %d people must total %d × %d = %d, so the '
                'teacher is %d − %d = %s years, option %s.'
                % (d['n'], d['a'], d['n'] * d['a'], d['n'] + 1, d['n'] + 1, d['b'], (d['n'] + 1) * d['b'],
                   (d['n'] + 1) * d['b'], d['n'] * d['a'], fmt(d['ans']), K),
                'শ্ৰেণীৰ মুঠ %d × %d = %d, আৰু শিক্ষকসহ %d জনৰ মুঠ %d × %d = %d হ\'ব লাগে, গতিকে শিক্ষকৰ বয়স '
                '%d − %d = %s বছৰ, বিকল্প %s।'
                % (d['n'], d['a'], d['n'] * d['a'], d['n'] + 1, d['n'] + 1, d['b'], (d['n'] + 1) * d['b'],
                   (d['n'] + 1) * d['b'], d['n'] * d['a'], fmt(d['ans']), K))
    if f == 'squares':
        return ('The squares of the first %d numbers add to %d × %d × %d ÷ 6 = %s, and the average is that sum over %d '
                'terms, which is %s, option %s.'
                % (d['n'], d['n'], d['n'] + 1, 2 * d['n'] + 1,
                   fmt(d['n'] * (d['n'] + 1) * (2 * d['n'] + 1) / 6), d['n'], fmt(d['ans']), K),
                'প্ৰথম %d সংখ্যাৰ বৰ্গৰ যোগফল %d × %d × %d ÷ 6 = %s, আৰু গড় হ\'ল সেই যোগফল %d পদত ভগোৱা, অৰ্থাৎ %s, '
                'বিকল্প %s।'
                % (d['n'], d['n'], d['n'] + 1, 2 * d['n'] + 1,
                   fmt(d['n'] * (d['n'] + 1) * (2 * d['n'] + 1) / 6), d['n'], fmt(d['ans']), K))
    if f == 'naturals':
        return ('The numbers 1 to %d pair up to the same total at both ends, so the average is (%d + 1) ÷ 2 = %s, option %s.'
                % (d['n'], d['n'], fmt(d['ans']), K),
                '1 ৰ পৰা %d লৈকে সংখ্যাবোৰ দুই মূৰৰ পৰা একে যোগফল দিয়ে, গতিকে গড় (%d + 1) ÷ 2 = %s, বিকল্প %s.'
                % (d['n'], d['n'], fmt(d['ans']), K))
    if f == 'range':
        return ('The integers run from %d to %d, and each pair one step in from the ends adds to %d + %d, so the average '
                'is the midpoint (%d + %d) ÷ 2 = %s, option %s.'
                % (d['a'], d['b'], d['a'], d['b'], d['a'], d['b'], fmt(d['ans']), K),
                'পূৰ্ণ সংখ্যাবোৰ %d ৰ পৰা %d লৈকে, আৰু দুই মূৰৰ পৰা এখোজ সোমোৱা যোৰে %d + %d দিয়ে, গতিকে গড় মধ্যমান '
                '(%d + %d) ÷ 2 = %s, বিকল্প %s।'
                % (d['a'], d['b'], d['a'], d['b'], d['a'], d['b'], fmt(d['ans']), K))
    if f == 'list':
        return ('The numbers add to %d and there are %d of them, so the average is %d ÷ %d = %s, option %s.'
                % (sum(d['xs']), len(d['xs']), sum(d['xs']), len(d['xs']), fmt(d['ans']), K),
                'সংখ্যাবোৰৰ যোগফল %d আৰু সিহঁত %d টা, গতিকে গড় %d ÷ %d = %s, বিকল্প %s।'
                % (sum(d['xs']), len(d['xs']), sum(d['xs']), len(d['xs']), fmt(d['ans']), K))
    if f == 'include':
        return ('The %d numbers total %d × %d = %d, and with %d added the total is %d over %d numbers, so the new average '
                'is %d ÷ %d = %s, option %s.'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], d['x'], d['n'] * d['a'] + d['x'], d['n'] + 1,
                   d['n'] * d['a'] + d['x'], d['n'] + 1, fmt(d['ans']), K),
                '%d টা সংখ্যাৰ মুঠ %d × %d = %d, আৰু %d যোগ দিলে মুঠ %d, যি %d টা সংখ্যাৰ ওপৰত, গতিকে নতুন গড় '
                '%d ÷ %d = %s, বিকল্প %s।'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], d['x'], d['n'] * d['a'] + d['x'], d['n'] + 1,
                   d['n'] * d['a'] + d['x'], d['n'] + 1, fmt(d['ans']), K))
    if f == 'remove':
        return ('The %d numbers total %d × %d = %d, and taking %d away leaves %d over %d numbers, so the new average is '
                '%d ÷ %d = %s, option %s.'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], d['x'], d['n'] * d['a'] - d['x'], d['n'] - 1,
                   d['n'] * d['a'] - d['x'], d['n'] - 1, fmt(d['ans']), K),
                '%d টা সংখ্যাৰ মুঠ %d × %d = %d, আৰু %d বাদ দিলে %d ৰাশি %d টাৰ ওপৰত থাকে, গতিকে নতুন গড় '
                '%d ÷ %d = %s, বিকল্প %s।'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], d['x'], d['n'] * d['a'] - d['x'], d['n'] - 1,
                   d['n'] * d['a'] - d['x'], d['n'] - 1, fmt(d['ans']), K))
    if f == 'replace':
        return ('The total rises by %d − %d = %d and that rise is shared over %d students, so the average moves up by '
                '%d ÷ %d and becomes %d + %s = %s, option %s.'
                % (d['new'], d['old'], d['new'] - d['old'], d['n'], d['new'] - d['old'], d['n'], d['a'],
                   fmt((d['new'] - d['old']) / d['n']), fmt(d['ans']), K),
                'মুঠ %d − %d = %d ৰে বাঢ়ে আৰু সেই বৃদ্ধি %d জনৰ ওপৰত ভগা যায়, গতিকে গড় %d ÷ %d ৰে বাঢ়ি '
                '%d + %s = %s হয়, বিকল্প %s।'
                % (d['new'], d['old'], d['new'] - d['old'], d['n'], d['new'] - d['old'], d['n'], d['a'],
                   fmt((d['new'] - d['old']) / d['n']), fmt(d['ans']), K))
    if f == 'speed':
        return ('The two journeys cover the same distance, so the average speed is the harmonic mean 2 × %d × %d ÷ '
                '(%d + %d) = %s km/h, option %s.'
                % (d['a'], d['b'], d['a'], d['b'], fmt(d['ans']), K),
                'দুই যাত্ৰাই একে দূৰত্ব যায়, গতিকে গড় দ্ৰুতি হাৰমনিক গড় 2 × %d × %d ÷ (%d + %d) = %s কিমি/ঘণ্টা, '
                'বিকল্প %s।' % (d['a'], d['b'], d['a'], d['b'], fmt(d['ans']), K))
    if f == 'weighted':
        return ('The marks total %d × %d + %d × %d = %d over %d students, so the average is %d ÷ %d = %s, option %s.'
                % (d['n1'], d['a1'], d['n2'], d['a2'], d['n1'] * d['a1'] + d['n2'] * d['a2'], d['n1'] + d['n2'],
                   d['n1'] * d['a1'] + d['n2'] * d['a2'], d['n1'] + d['n2'], fmt(d['ans']), K),
                'মুঠ নম্বৰ %d × %d + %d × %d = %d, যি %d শিক্ষাৰ্থীৰ ওপৰত, গতিকে গড় %d ÷ %d = %s, বিকল্প %s।'
                % (d['n1'], d['a1'], d['n2'], d['a2'], d['n1'] * d['a1'] + d['n2'] * d['a2'], d['n1'] + d['n2'],
                   d['n1'] * d['a1'] + d['n2'] * d['a2'], d['n1'] + d['n2'], fmt(d['ans']), K))
    if f == 'batsman':
        return ('The %d innings hold %d × %d = %d runs, and after the next innings %d innings must average %d, so the '
                'total must be %d × %d = %d and the next innings has to bring %d − %d = %s, option %s.'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], d['n'] + 1, d['t'], d['n'] + 1, d['t'],
                   d['t'] * (d['n'] + 1), d['t'] * (d['n'] + 1), d['n'] * d['a'], fmt(d['ans']), K),
                '%d ইনিংছত %d × %d = %d ৰান আছে, আৰু পৰৱৰ্তী ইনিংছৰ পিছত %d ইনিংছৰ গড় %d হ\'ব লাগে, গতিকে মুঠ '
                '%d × %d = %d হ\'ব আৰু পৰৱৰ্তী ইনিংছত %d − %d = %s ৰান লাগে, বিকল্প %s।'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], d['n'] + 1, d['t'], d['n'] + 1, d['t'],
                   d['t'] * (d['n'] + 1), d['t'] * (d['n'] + 1), d['n'] * d['a'], fmt(d['ans']), K))
    if f == 'age':
        return ('All %d children grow older by the same %d years, so the average also rises by %d and becomes %d + %d = %s, '
                'option %s.' % (d['n'], d['k'], d['k'], d['a'], d['k'], fmt(d['ans']), K),
                'সকলো %d শিশু একে %d বছৰে ডাঙৰ হয়, গতিকে গড়ও %d ৰে বাঢ়ি %d + %d = %s হয়, বিকল্প %s.'
                % (d['n'], d['k'], d['k'], d['a'], d['k'], fmt(d['ans']), K))
    if f == 'missing':
        return ('The %d numbers must total %d × %d = %d, and the numbers given add to %d, so the missing one is '
                '%d − %d = %s, option %s.'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], sum(d['xs']), d['n'] * d['a'], sum(d['xs']),
                   fmt(d['ans']), K),
                '%d টা সংখ্যাৰ মুঠ %d × %d = %d হ\'ব লাগে, আৰু দিয়া সংখ্যাবোৰৰ যোগফল %d, গতিকে নথকা সংখ্যাটো '
                '%d − %d = %s, বিকল্প %s.'
                % (d['n'], d['n'], d['a'], d['n'] * d['a'], sum(d['xs']), d['n'] * d['a'], sum(d['xs']),
                   fmt(d['ans']), K))
    if f == 'total':
        return ('The average is the total over the count: %d ÷ %d = %s marks, option %s.'
                % (d['t'], d['n'], fmt(d['ans']), K),
                'গড় হ\'ল মুঠ ভাগ সংখ্যা: %d ÷ %d = %s নম্বৰ, বিকল্প %s.' % (d['t'], d['n'], fmt(d['ans']), K))
    return ('The answer is %s, option %s.' % (d.get('ans'), K), 'উত্তৰ %s, বিকল্প %s।' % (d.get('ans'), K))


def main(write=False):
    qs = json.load(open(P, encoding='utf8'))
    qs = qs['questions'] if isinstance(qs, dict) else qs
    for i, q in enumerate(qs):
        d = parse(q)
        K = LETTER[q['correct']]
        en, as_ = lead(d, K)
        pe, pa = [], []
        for j, o in enumerate(q['options']):
            if j == q['correct']:
                continue
            why = name(d, o['en'])
            pe.append('option %s gives %s, which is %s' % (LETTER[j], o['en'], why))
            pa.append('বিকল্প %s ত %s, যি %s' % (LETTER[j], o['en'], AS_WHY.get(why, 'এই শাৰীৰ বাহিৰৰ ৰাশি')))
        q['explanation'] = {'en': en + ' The other options are other quantities of this row: ' + ', '.join(pe) + '.',
                            'as': as_ + ' আন বিকল্পবোৰ এই শাৰীৰ আন ৰাশি: ' + ', '.join(pa) + '।'}
    if write:
        import render
        render.save(P, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main('--write' in sys.argv)
