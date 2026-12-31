"""Rebuild the probability explanations from each row's own sample space.

    python3 audit/gen_pr.py <file.json> [--write]
"""
import json
import math
import re
import sys
from fractions import Fraction as Fr


def f(fr):
    fr = Fr(fr)
    return str(fr.numerator) if fr.denominator == 1 else '%d/%d' % (fr.numerator, fr.denominator)


def pv(txt):
    m = re.match(r'^(\d+)/(\d+)$', txt.strip())
    if m:
        return Fr(int(m.group(1)), int(m.group(2)))
    m = re.match(r'^(\d+)$', txt.strip())
    return Fr(int(txt)) if m else None


def solve(s):
    t = s.lower()
    n = [int(x) for x in re.findall(r'\d+', s)]
    if 'complement' in t:
        return 'comp', (pv(re.search(r'is ([\d/]+),', s).group(1)),)
    if 'at least once' in t:
        p = pv(re.search(r'one trial is ([\d/]+)', s).group(1))
        return 'once', (p, Fr(n[-1]))
    if 'neither occurs' in t:
        a, b = re.findall(r'are ([\d/]+) and ([\d/]+)', s)[0]
        return 'neither', (pv(a), pv(b))
    if 'independent events' in t:
        a, b = re.findall(r'are ([\d/]+) and ([\d/]+)', s)[0]
        return 'and', (pv(a), pv(b))
    if 'mutually exclusive' in t:
        a, b = re.findall(r'are ([\d/]+) and ([\d/]+)', s)[0]
        return 'or', (pv(a), pv(b))
    if 'bag contains' in t:
        col = 'red' if 'it is red' in t else 'blue'
        return 'bag', (Fr(n[0]), Fr(n[1]), col)
    if 'coin' in t:
        k = n[0]
        for w in ('at least two heads', 'at least one head', 'exactly two heads', 'exactly one head',
                  'both tails', 'all heads', 'three heads', 'two heads'):
            if w in t:
                return 'coins', (k, w)
    if 'card' in t:
        for w in ('red king', 'black ace', 'king', 'ace', 'queen', 'jack', 'spade', 'heart',
                  'diamond', 'red card', 'black card', 'face card'):
            if 'it is ' + w in t or 'it is a ' + w in t or 'it is an ' + w in t:
                return 'card', (w,)
    if 'dice' in t or 'die' in t:
        if 'sum of' in t:
            return 'dsum', (Fr(n[-1]),)
        if 'both dice show the same' in t:
            return 'dsame', ()
        if 'at least one six' in t:
            return 'dsix', ()
        if 'multiple of 3' in t:
            return 'dmult3', ()
        if 'even number' in t:
            return 'die', ('even',)
        if 'odd prime' in t:
            return 'die', ('odd prime',)
        if 'prime' in t:
            return 'die', ('prime',)
        if 'greater than' in t:
            return 'die', ('greater than %d' % n[0],)
        if 'less than' in t:
            return 'die', ('less than %d' % n[0],)
        if 'multiple of' in t:
            return 'die', ('multiple of %d' % n[0],)
        return 'die', ('%d' % n[0],)
    return '?', (s,)


CARD = {'king': 4, 'ace': 4, 'queen': 4, 'jack': 4, 'spade': 13, 'heart': 13, 'diamond': 13,
        'red card': 26, 'black card': 26, 'face card': 12, 'red king': 2, 'black ace': 2}


def faces(cond):
    if cond == 'even':
        return [2, 4, 6]
    if cond == 'prime':
        return [2, 3, 5]
    if cond == 'odd prime':
        return [3, 5]
    if cond.startswith('greater than'):
        k = int(cond.split()[-1])
        return [x for x in range(1, 7) if x > k]
    if cond.startswith('less than'):
        k = int(cond.split()[-1])
        return [x for x in range(1, 7) if x < k]
    if cond.startswith('multiple of'):
        k = int(cond.split()[-1])
        return [x for x in range(1, 7) if x % k == 0]
    return [int(cond)]


def ratio(c, S, ans):
    raw = Fr(c, S)
    return '%s = %s' % (f(raw), f(ans)) if raw != Fr(ans) else f(raw)


def facts(kind, a):
    """sample space size and the favourable count, or None for the algebra kinds."""
    if kind == 'die':
        return 6, len(faces(a[0])), ', '.join(str(x) for x in faces(a[0]))
    if kind == 'dsum':
        s = int(a[0])
        pairs = [(i, j) for i in range(1, 7) for j in range(1, 7) if i + j == s]
        return 36, len(pairs), ', '.join('(%d,%d)' % p for p in pairs)
    if kind == 'dsame':
        return 36, 6, '(1,1), (2,2), (3,3), (4,4), (5,5), (6,6)'
    if kind == 'dsix':
        return 36, 11, 'the eleven ordered pairs that hold at least one six'
    if kind == 'dmult3':
        pairs = [(i, j) for i in range(1, 7) for j in range(1, 7) if (i + j) % 3 == 0]
        return 36, len(pairs), 'the twelve pairs whose sum is 3, 6, 9 or 12'
    if kind == 'card':
        return 52, CARD[a[0]], a[0]
    if kind == 'coins':
        n, w = int(a[0]), a[1]
        tot = 2 ** n
        if w == 'all heads':
            c = 1
        elif w == 'both tails':
            c = 1
        elif w == 'three heads':
            c = math.comb(n, 3)
        elif w == 'two heads':
            c = math.comb(n, 2)
        elif w == 'exactly two heads':
            c = math.comb(n, 2)
        elif w == 'exactly one head':
            c = math.comb(n, 1)
        elif w == 'at least one head':
            c = tot - 1
        else:
            c = tot - 1 - math.comb(n, 1)
        return tot, c, w
    if kind == 'bag':
        r, b, col = a
        return int(r + b), int(r if col == 'red' else b), '%s balls' % col
    return None


def answer(kind, a):
    if kind == 'comp':
        return 1 - a[0]
    if kind == 'once':
        return 1 - (1 - a[0]) ** int(a[1])
    if kind == 'neither':
        return (1 - a[0]) * (1 - a[1])
    if kind == 'and':
        return a[0] * a[1]
    if kind == 'or':
        return a[0] + a[1]
    S, c, _ = facts(kind, a)
    return Fr(c, S)


CARD_PHRASE = {
    'king': 'the four kings, one in each suit', 'ace': 'the four aces, one in each suit',
    'queen': 'the four queens, one in each suit', 'jack': 'the four jacks, one in each suit',
    'spade': 'the thirteen spades', 'heart': 'the thirteen hearts', 'diamond': 'the thirteen diamonds',
    'red card': 'the twenty-six red cards, the hearts and the diamonds',
    'black card': 'the twenty-six black cards, the spades and the clubs',
    'face card': 'the twelve face cards, four each of jack, queen and king',
    'red king': 'the two red kings, the king of hearts and the king of diamonds',
    'black ace': 'the two black aces, the ace of spades and the ace of clubs'}
CARD_PHRASE_AS = {
    'king': 'চাৰিখন ৰজা, প্ৰতিটো চুটত এখন', 'ace': 'চাৰিখন টেক্কা, প্ৰতিটো চুটত এখন',
    'queen': 'চাৰিখন ৰাণী, প্ৰতিটো চুটত এখন', 'jack': 'চাৰিখন গোলাম, প্ৰতিটো চুটত এখন',
    'spade': 'তেৰখন ইস্কাপন', 'heart': 'তেৰখন হৰতন', 'diamond': 'তেৰখন চিঁড়ি',
    'red card': 'ঢেৰছখন ৰঙা পত, হৰতন আৰু চিঁড়ি',
    'black card': "ঢেৰছখন ক'লা পত, ইস্কাপন আৰু ক্লাব",
    'face card': 'বাৰখন মুখৰ পত, গোলাম, ৰাণী আৰু ৰজা চাৰিকৈ',
    'red king': 'দুখন ৰঙা ৰজা, হৰতনৰ ৰজা আৰু চিঁড়িৰ ৰজা',
    'black ace': "দুখন ক'লা টেক্কা, ইস্কাপনৰ টেক্কা আৰু ক্লাবৰ টেক্কা"}
COIN_PHRASE = {'all heads': 'that show all heads', 'both tails': 'that show both tails',
               'three heads': 'that show three heads', 'two heads': 'that show two heads',
               'exactly two heads': 'with exactly two heads', 'exactly one head': 'with exactly one head',
               'at least one head': 'with at least one head', 'at least two heads': 'with at least two heads'}
COIN_PHRASE_AS = {'all heads': 'সকলো মূৰ থকা', 'both tails': 'দুয়োটা নেজ থকা',
                  'three heads': 'তিনিটা মূৰ থকা', 'two heads': 'দুটা মূৰ থকা',
                  'exactly two heads': 'ঠিক দুটা মূৰ থকা', 'exactly one head': 'ঠিক এটা মূৰ থকা',
                  'at least one head': 'অন্তত এটা মূৰ থকা', 'at least two heads': 'অন্তত দুটা মূৰ থকা'}

AS_NOUN = {'die': 'ফল', 'dsum': 'ক্ৰমিক যোৰ', 'dsame': 'ক্ৰমিক যোৰ', 'dsix': 'ক্ৰমিক যোৰ',
           'dmult3': 'ক্ৰমিক যোৰ', 'card': 'পত', 'coins': 'সম্ভাব্য ফলাফল', 'bag': 'বল'}


def wrongs(kind, a, opts, key, ans):
    S, c, _ = facts(kind, a) if kind not in ('comp', 'and', 'or', 'once', 'neither') else (None, None, None)
    bits, bits_as = [], []
    p, q = (a[0], a[1]) if len(a) >= 2 else (a[0] if a else None, None)
    for idx, o in enumerate(opts):
        if idx == key:
            continue
        v = o['_val']
        named = None
        if kind in ('comp',):
            if v == p:
                named = ('the event itself', 'ঘটনাটোৱেই')
            elif v == 1 / p:
                named = ('the probability turned upside down', 'সম্ভাৱিতাটো ওলোটা কৰি')
        elif kind == 'and':
            if v == p + q:
                named = ('the two probabilities added', 'দুটা সম্ভাৱিতা যোগ কৰি')
            elif v in (p, q):
                named = ('one of the two events alone', 'এটা ঘটনাৰ সম্ভাৱিতাহে')
        elif kind == 'or':
            if v == p * q:
                named = ('the two probabilities multiplied', 'দুটা সম্ভাৱিতা পূৰণ কৰি')
            elif v == p + q:
                named = ('the two added twice over', 'দুটা দুবাৰ যোগ কৰি')
        elif kind == 'once':
            if v == (1 - p) ** int(a[1]):
                named = ('the chance of it never happening', 'কেতিয়াও নঘটাৰ সম্ভাৱিতা')
            elif v == p ** int(a[1]):
                named = ('the chance of it happening every time', 'প্ৰতিবাৰেই ঘটাৰ সম্ভাৱিতা')
        elif kind == 'neither':
            if v == p * q:
                named = ('the chance that both happen', 'দুয়ো ঘটাৰ সম্ভাৱিতা')
            elif v == 1 - p * q:
                named = ('the chance that at least one happens', 'অন্তত এটা ঘটাৰ সম্ভাৱিতা')
        if not named and kind in ('comp', 'and', 'or', 'once', 'neither') and v is not None:
            if kind == 'once' and v == p:
                named = ('the chance in a single trial', 'এটা প্ৰচেষ্টাৰ সম্ভাৱিতা')
            elif kind == 'neither' and q is not None and v in (1 - p, 1 - q):
                named = ('the chance that one of the two fails', 'এটা ঘটনা বিফল হোৱাৰ সম্ভাৱিতা')
            elif kind == 'or' and v == 1 - p - q:
                named = ('one minus the sum, which is the chance of neither', 'একৰ পৰা যোগফল বাদ দি, অৰ্থাৎ দুয়ো নঘটাৰ সম্ভাৱিতা')
            elif v > 1:
                named = ('above one, so it cannot be a probability', 'একতকৈ বেছি, গতিকে সম্ভাৱিতা হ\'ব নোৱাৰে')
            elif v == 1:
                named = ('certainty, which no single outcome of this row is', 'নিশ্চয়তা, যি এই শাৰীৰ কোনো এটা ফল নহয়')
        if named:
            bits.append('%s is %s' % (o['en'], named[0]))
            bits_as.append('%s হৈছে %s' % (o['as'], named[1]))
            continue
        if S is not None and v is not None:
            cnt = v * S
            if cnt.denominator == 1 and 0 <= cnt <= S:
                cnt = int(cnt)
                if cnt == S:
                    bits.append('%s would make the event certain, but it is not' % o['en'])
                    bits_as.append("%s হ'লে ঘটনাটো নিশ্চিত হ'লহেঁতেন, কিন্তু নহয়" % o['as'])
                elif cnt == S - c:
                    bits.append('%s is the complement, the chance the event does not happen' % o['en'])
                    bits_as.append('%s হৈছে পৰিপূৰক, অৰ্থাৎ ঘটনাটো নঘটাৰ সম্ভাৱিতা' % o['as'])
                else:
                    bits.append('%s would need %d of the %d %s, and only %d fit'
                                % (o['en'], cnt, S, AS_NOUN.get(kind, 'outcomes') if False else 'outcomes', c))
                    bits_as.append('%s ৰ বাবে %d খন %d ৰ ভিতৰত লাগিলহেঁতেন, কিন্তু মিলে মাত্ৰ %d খন'
                                   % (o['as'], cnt, S, c))
            else:
                bits.append('%s is not a count out of %d at all' % (o['en'], S))
                bits_as.append('%s %d ৰ ভিতৰত কোনো গণনাই নহয়' % (o['as'], S))
        else:
            bits.append('%s is a value these probabilities never give' % o['en'])
            bits_as.append('%s এই সম্ভাৱিতাৰ পৰা কেতিয়াও নোলায়' % o['as'])
    return '; '.join(bits), '; '.join(bits_as)


def explain(kind, a, ans, opts, key):
    if kind in ('die', 'dsum', 'dsame', 'dsix', 'dmult3', 'card', 'coins', 'bag'):
        S, c, detail = facts(kind, a)
        if kind == 'die':
            en = ("A die has six equally likely faces, so the sample space has 6 outcomes. The faces that satisfy "
                  "this row are %s, which is %d of the 6, so the probability is %s. The favourable outcomes are "
                  "counted one by one rather than estimated, because each face carries the same weight. ") % (
                detail, c, ratio(c, 6, ans))
            as_ = ("এটা লাটিত ছটা সমান সম্ভাব্য ফল, গতিকে নমুনা ক্ষেত্ৰত 6 টা ফল। এই শাৰীৰ চৰ্ত পূৰণ কৰা ফল %s, "
                   "অৰ্থাৎ 6 টাৰ ভিতৰত %d টা, গতিকে সম্ভাৱিতা %s। প্ৰতিটো ফলৰ ওজন সমান, সেয়ে অনুমান নকৰি এটা এটাকৈ "
                   "গণা হৈছে। ") % (detail, c, ratio(c, 6, ans))
        elif kind == 'dsum':
            en = ("Two dice give 6 x 6 = 36 ordered pairs, all equally likely. A sum of %s comes from %s, which is %d "
                  "pairs, so the probability is %s. The pairs are counted as ordered pairs, because (3,6) and "
                  "(6,3) are two different throws of the two dice. ") % (a[0], detail, c, ratio(c, 36, ans))
            as_ = ("দুটা লাটিয়ে 6 x 6 = 36 টা ক্ৰমিক যোৰ দিয়ে, সকলো সমান সম্ভাব্য। যোগফল %s পোৱা যায় %s ৰ পৰা, "
                   "অৰ্থাৎ %d টা যোৰ, গতিকে সম্ভাৱিতা %s। যোৰবোৰ ক্ৰমিক যোৰ হিচাপে গণা হৈছে, কাৰণ (3,6) আৰু "
                   "(6,3) দুটা বেলেগ পতন। ") % (a[0], detail, c, ratio(c, 36, ans))
        elif kind == 'dsame':
            en = ("Two dice give 36 ordered pairs and a double is any of %s, which is 6 pairs, so the probability is "
                  "6/36 = %s. Six doubles out of thirty-six is the same as one face out of six, which is the short "
                  "check on the answer. ") % (detail, f(ans))
            as_ = ("দুটা লাটিয়ে 36 টা ক্ৰমিক যোৰ দিয়ে, যোৰ সংখ্যা হৈছে %s, অৰ্থাৎ 6 টা যোৰ, গতিকে সম্ভাৱিতা 6/36 = "
                   "%s। ছত্রিশৰ ভিতৰত ছটা যোৰ, অৰ্থাৎ ছয়ৰ ভিতৰত এটা, এইয়া উত্তৰৰ চুটি পৰীক্ষা। ") % (detail, f(ans))
        elif kind == 'dsix':
            en = ("Two dice give 36 ordered pairs. The throws with no six at all are 5 x 5 = 25, so the rest, 36 - 25 = "
                  "11, hold at least one six and the probability is 11/36 = %s. Counting the complement first is the "
                  "safe route here, because the direct count of 11 pairs is easy to get wrong. ") % f(ans)
            as_ = ("দুটা লাটিয়ে 36 টা ক্ৰমিক যোৰ দিয়ে। এটাও ছক্কা নথকা পতন 5 x 5 = 25, গতিকে বাকী 36 - 25 = 11 টাত "
                   "অন্তত এটা ছক্কা থাকে, সম্ভাৱিতা 11/36 = %s। ইয়াত প্ৰথমে পৰিপূৰক গণাটোৱেই নিৰাপদ, কাৰণ 11 টা যোৰ "
                   "পোনপটীয়াকৈ গণিলে ভুল হোৱা সহজ। ") % f(ans)
        elif kind == 'dmult3':
            en = ("Two dice give 36 ordered pairs and the sums that are multiples of three are %s, which is 12 pairs, "
                  "so the probability is 12/36 = %s. The multiples in range are 3, 6, 9 and 12, and every third sum "
                  "belongs to that set, which is why exactly one third of the pairs qualify. ") % (detail, f(ans))
            as_ = ("দুটা লাটিয়ে 36 টা ক্ৰমিক যোৰ দিয়ে, তিনিৰ গুণিতক যোগফল দিয়া যোৰ %s, অৰ্থাৎ 12 টা, গতিকে সম্ভাৱিতা "
                   "12/36 = %s। পৰিসৰৰ ভিতৰত গুণিতক 3, 6, 9 আৰু 12, আৰু প্ৰতি তৃতীয়টো যোগফল সেই তালিকাত পৰে, সেয়ে "
                   "ঠিক এক তৃতীয়াংশ যোৰে চৰ্ত পূৰায়। ") % (detail, f(ans))
        elif kind == 'card':
            en = ("A pack has 52 cards and every card is equally likely, so the sample space is 52. The cards that "
                  "answer this row are %s, which is %d of the 52, so the probability is %s. The count is taken from "
                  "a full pack, not from the number of suits alone. ") % (CARD_PHRASE[a[0]], c, ratio(c, 52, ans))
            as_ = ("পতৰ তাচত 52 খন পত আছে আৰু প্ৰতিখনেই সমান সম্ভাব্য, গতিকে নমুনা ক্ষেত্ৰ 52। এই শাৰীৰ চৰ্ত পূৰণ কৰা "
                   "পতবোৰ %s, অৰ্থাৎ 52 ৰ ভিতৰত %d খন, গতিকে সম্ভাৱিতা %s। গণনাটো সম্পূৰ্ণ তাচৰ পৰা লোৱা হৈছে, "
                   "কেৱল চুটৰ সংখ্যাৰ পৰা নহয়। ") % (CARD_PHRASE_AS[a[0]], c, ratio(c, 52, ans))
        elif kind == 'coins':
            n, w = int(a[0]), a[1]
            en = ("%d coins give 2^%d = %d equally likely outcomes. The outcomes %s are %d in number, so the "
                  "probability is %s. The outcomes are counted as sequences of heads and tails, so HHT and "
                  "HTH are two different outcomes even though both hold two heads. ") % (
                n, n, S, COIN_PHRASE[w], c, ratio(c, S, ans))
            as_ = ("%d টা মুদ্ৰাই 2^%d = %d টা সমান সম্ভাব্য ফলাফল দিয়ে। %s ফলাফল %d টা, গতিকে সম্ভাৱিতা %s। "
                   "ফলাফলবোৰ মূৰ-নেজৰ ক্ৰম হিচাপে গণা হৈছে, সেয়ে HHT আৰু HTH বেলেগ যদিও দুয়োটাতে দুটা মূৰ। ") % (
                n, n, S, COIN_PHRASE_AS[w], c, ratio(c, S, ans))
        else:
            r, b, col = a
            en = ("The bag holds %s red and %s blue balls, %d in all, and every ball is equally likely to be drawn. "
                  "The balls that answer this row are the %d %s balls, so the probability is %s. The other "
                  "colour is the complement, and the two probabilities must add to one. ") % (
                f(r), f(b), int(r + b), c, col, ratio(c, int(r + b), ans))
            as_ = ("মোনাত %s টা ৰঙা আৰু %s টা নীলা বল, মুঠ %d টা, আৰু প্ৰতিটো বল সমান সম্ভাব্য। এই শাৰীৰ চৰ্ত পূৰণ কৰা "
                   "%d টা %s বল, গতিকে সম্ভাৱিতা %s। আনটো ৰং হৈছে পৰিপূৰক, আৰু দুয়োৰে যোগফল এক হ'ব লাগে। ") % (
                f(r), f(b), int(r + b), c, col, ratio(c, int(r + b), ans))
    elif kind == 'comp':
        en = ("An event and its complement cover the whole sample space between them and cannot both happen, so "
              "their probabilities add to one. With P(A) = %s the complement is 1 - %s = %s. Anything above one, or "
              "the event's own probability repeated, cannot be a complement. ") % (f(a[0]), f(a[0]), f(ans))
        as_ = ("এটা ঘটনা আৰু তাৰ পৰিপূৰকে মিলি গোটেই নমুনা ক্ষেত্ৰ সামৰে আৰু দুয়ো একেলগে ঘটা নোৱাৰে, সেয়ে দুয়োৰে "
               "সম্ভাৱিতাৰ যোগফল এক। P(A) = %s হ'লে পৰিপূৰক 1 - %s = %s। একতকৈ বেছি যিকোনো মান, বা ঘটনাটোৰ নিজৰ "
               "সম্ভাৱিতা, পৰিপূৰক হ'ব নোৱাৰে। ") % (f(a[0]), f(a[0]), f(ans))
    elif kind == 'and':
        en = ("For independent events the chance that both happen is the product of the two probabilities, because "
              "each event happens regardless of the other. Here %s x %s = %s. Adding them instead would describe a "
              "single combined event, and the sum can pass one, which a probability cannot. ") % (
            f(a[0]), f(a[1]), f(ans))
        as_ = ("স্বতন্ত্ৰ ঘটনাৰ ক্ষেত্ৰত দুয়ো ঘটাৰ সম্ভাৱিতা দুয়োৰে সম্ভাৱিতাৰ পূৰণফল, কাৰণ এটা ঘটনা আনটোৰ ওপৰত "
               "নিৰ্ভৰ নকৰে। ইয়াত %s x %s = %s। যোগ কৰিলে এটা মিলিত ঘটনাৰ কথা হ'লহেঁতেন, আৰু যোগফলে এক পাৰ হ'ব "
               "পাৰে, যি সম্ভাৱিতা হ'ব নোৱাৰে। ") % (f(a[0]), f(a[1]), f(ans))
    elif kind == 'or':
        en = ("Mutually exclusive events cannot happen together, so the chance of one or the other is the sum of the "
              "two probabilities: %s + %s = %s. No overlap is subtracted because there is none to subtract. "
              "Multiplying the two instead would answer a different question, the chance of both. ") % (
            f(a[0]), f(a[1]), f(ans))
        as_ = ("পাৰস্পৰিকভাৱে বাদশূন্য ঘটনা একেলগে ঘটা নোৱাৰে, গতিকে এটা বা আনটো ঘটাৰ সম্ভাৱিতা দুয়োৰে যোগফল: "
               "%s + %s = %s। ওপৰত লেখা নাই কাৰণ বিয়োগ কৰিবলৈ একো নাই। পূৰণ কৰিলে আন এটা প্ৰশ্নৰ উত্তৰ হ'লহেঁতেন, "
               "দুয়ো ঘটাৰ সম্ভাৱিতা। ") % (f(a[0]), f(a[1]), f(ans))
    elif kind == 'once':
        n = int(a[1])
        en = ("It is shorter to count the opposite: the event fails in every one of the %d trials, and that has "
              "probability (%s)^%d = %s. At least one success is the complement of that, so 1 - %s = %s. Raising the "
              "success probability to the %d instead would answer the chance of %d successes in a row. ") % (
            n, f(1 - a[0]), n, f((1 - a[0]) ** n), f((1 - a[0]) ** n), f(ans), n, n)
        as_ = ("বিপৰীতটো গণাটো চুটি: %d টা প্ৰচেষ্টাৰ প্ৰতিটোতে ঘটনাটো নঘটে, যাৰ সম্ভাৱিতা (%s)^%d = %s। অন্তত এটা "
               "সফলতা তাৰ পৰিপূৰক, গতিকে 1 - %s = %s। সফলতাৰ সম্ভাৱিতাক %d ৰ ঘাত কৰিলে %d বাৰ ক্ৰমিকভাৱে ঘটাৰ "
               "সম্ভাৱিতা হ'লহেঁতেন। ") % (n, f(1 - a[0]), n, f((1 - a[0]) ** n), f((1 - a[0]) ** n), f(ans), n, n)
    else:
        en = ("Neither event happening means both fail, and for independent events the chance of that is the product "
              "of the two failure probabilities: (1 - %s)(1 - %s) = %s x %s = %s. The product of the two successes "
              "answers the opposite question, the chance that both happen. ") % (
            f(a[0]), f(a[1]), f(1 - a[0]), f(1 - a[1]), f(ans))
        as_ = ("দুয়োটা নঘটা মানে দুয়ো বিফল, আৰু স্বতন্ত্ৰ ঘটনাৰ ক্ষেত্ৰত তাৰ সম্ভাৱিতা দুয়োৰে বিফলতাৰ সম্ভাৱিতাৰ "
               "পূৰণফল: (1 - %s)(1 - %s) = %s x %s = %s। দুয়ো সফলতাৰ পূৰণফলে ওলোটা প্ৰশ্নৰ উত্তৰ দিয়ে, দুয়ো ঘটাৰ "
               "সম্ভাৱিতা। ") % (f(a[0]), f(a[1]), f(1 - a[0]), f(1 - a[1]), f(ans))

    w_en, w_as = wrongs(kind, a, opts, key, ans)
    if kind in ('comp', 'and', 'or', 'once', 'neither'):
        check_en = 'Check: the answer and its opposite must add to one, and %s does that with %s.' % (
            f(ans), f(1 - ans))
        check_as = 'পৰীক্ষা: উত্তৰ আৰু তাৰ বিপৰীতৰ যোগফল এক হ\'ব লাগে, আৰু %s ৰ লগত %s ৰ যোগফল এক।' % (
            f(ans), f(1 - ans))
    else:
        S, c, _ = facts(kind, a)
        check_en = 'Check: %d favourable out of %d equally likely outcomes is %s, and the other options count a set ' \
                   'that does not fit this row.' % (c, S, f(ans))
        check_as = 'পৰীক্ষা: %d টা অনুকূল ফল %d টা সমান সম্ভাব্য ফলৰ ভিতৰত, অৰ্থাৎ %s, আৰু বাকী বিকল্পবোৰে এই ' \
                   'শাৰীত নমনা গণনা কৰে।' % (c, S, f(ans))
    en = en + 'The other options fail the same test: ' + w_en + '. ' + check_en
    as_ = as_ + 'বাকী বিকল্পবোৰো একে পৰীক্ষাত বিফল: ' + w_as + '। ' + check_as
    return {'en': en, 'as': as_}


def main(path, write=False):
    qs = json.load(open(path, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        kind, a = solve(q['q']['en'])
        if kind == '?':
            bad.append((i, 'unparsed', q['q']['en']))
            continue
        ans = answer(kind, a)
        for o in q['options']:
            o['_val'] = pv(o['en'].split()[0])
        vals = [o['_val'] for o in q['options']]
        if Fr(ans) not in [v for v in vals if v is not None]:
            bad.append((i, kind, str(ans), [o['en'] for o in q['options']]))
            continue
        key = vals.index(Fr(ans))
        if key != q['correct']:
            bad.append((i, 'key', str(ans), q['options'][q['correct']]['en']))
            continue
        q['explanation'] = explain(kind, a, ans, q['options'], key)
        for o in q['options']:
            o.pop('_val', None)
    if write:
        open(path, 'w', encoding='utf8').write(json.dumps(qs, ensure_ascii=False, indent=2) + '\n')
    print('solved', len(qs) - len(bad), 'unresolved', len(bad))
    for b in bad:
        print(' ', b)


if __name__ == '__main__':
    main(sys.argv[1], '--write' in sys.argv)
