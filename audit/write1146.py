"""Batch 1146: state the chain or the breaking case, in both languages."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import syllo1146 as S  # noqa: E402
import render  # noqa: E402

F = S.F
QUANT_AS = {'সকলো': 'all', 'কোনো': 'no', 'কিছু': 'some', 'কিছুমান': 'some'}


def art(word):
    return 'an' if word[:1] in 'aeiou' else 'a'


def plural(t):
    if t.endswith('y') and t[-2:-1] not in 'aeiou':
        return t[:-1] + 'ies'
    if t.endswith(('s', 'x', 'z', 'ch', 'sh')):
        return t + 'es'
    return t + 's'


def verb3(pred):
    w, _, rest = pred.partition(' ')
    if w == 'have':
        w = 'has'
    elif w.endswith('y') and w[-2:-1] not in 'aeiou':
        w = w[:-1] + 'ies'
    elif w.endswith(('s', 'x', 'z', 'ch', 'sh', 'o')):
        w = w + 'es'
    else:
        w = w + 's'
    return w + (' ' + rest if rest else '')


def is_verb(pred):
    w = pred.split()[0]
    return w in S.VERBS or (w.endswith('s') and w[:-1] in S.VERBS)


def raw_subject(raw):
    m = re.match(r'^(?:All|No|Some) (.+?) (?:are|is) ', raw)
    if m:
        return m.group(1)
    m = re.match(r'^(?:All|No|Some) (.+?) \w+ ', raw)
    return m.group(1) if m else None


def en_sentence(p, capital=False, raw=None):
    if raw and not raw.startswith(('All', 'No', 'Some')):
        s = raw.strip().rstrip('.')
        return (s[0].upper() + s[1:]) if capital else s
    kind, x, y = p
    verb = is_verb(y)
    if kind == 'all':
        s = ('every %s %s' % (x, verb3(y))) if verb else ('every %s is %s %s' % (x, art(y), y))
    elif kind == 'no':
        s = ('no %s %s' % (x, verb3(y))) if verb else ('no %s is %s %s' % (x, art(y), y))
    elif kind == 'some':
        subj = (raw_subject(raw) if raw else None) or plural(x)
        s = ('some %s %s' % (subj, y)) if verb else ('some %s are %s' % (subj, y))
    else:
        subj = (raw_subject(raw) if raw else None) or plural(x)
        s = 'some %s are not %s' % (subj, y)
    return (s[0].upper() + s[1:]) if capital else s


def as_sentence(kind, x, y, singular=False):
    if singular:
        return '%s %s' % (x, y)
    if kind == 'all':
        return 'প্ৰতিটো %s %s' % (x, y)
    if kind == 'no':
        return 'কোনো %s %s নহয়' % (x, y)
    if kind == 'some':
        return 'কিছু %s %s' % (x, y)
    return 'কিছু %s %s নহয়' % (x, y)


def parse_as(stem):
    m = re.match(r'^বিবৃতি:\s*(.+?)\.?\s*সিদ্ধান্ত:\s*(.+?)\.?\s*সিদ্ধান্তটো শুদ্ধ নেকি\?', stem)
    if not m:
        return None, None

    def one(part):
        words = part.replace('।', ' ').split()
        quant = words[0] if words and words[0] in QUANT_AS else None
        if quant:
            words = words[1:]
        if words and words[-1] == 'নহয়':
            words = words[:-1]
        words = [w for w in words if w != 'এটা']
        return quant, words

    st = [one(x.strip()) for x in re.split(r'।', m.group(1)) if x.strip()]
    return st, one(m.group(2).strip())


def main():
    qs = json.load(open('/tmp/b1146.json', encoding='utf8'))
    texts = []
    for i, q in enumerate(qs):
        key = q['correct'] if isinstance(q['correct'], int) else 'abcd'.index(q['correct'])
        got, kind, n = S.solve(i, q['q']['en'], q['options'], q['options'][key]['en'])
        k_en, k_as = q['options'][key]['en'], q['options'][key]['as']
        wrong = [o for j, o in enumerate(q['options']) if j != key]
        raw_st, raw_con = S.split_stem(q['q']['en'])
        as_st, as_con = parse_as(q['q']['as'])
        pre_en = '; '.join(en_sentence(p, raw=raw) for p, raw in zip(n['premises'], raw_st))
        # the Assamese side quotes the stem's own words, so no term cutting is needed
        pre_as = '; '.join(x.strip().rstrip('।') for x in re.split(r'।', q['q']['as'].split('সিদ্ধান্ত:')[0]
                                                                  .replace('বিবৃতি:', '').strip()) if x.strip())
        con = n['conclusion']
        con_en = en_sentence(con, raw=raw_con)
        con_as = q['q']['as'].split('সিদ্ধান্ত:')[1].split('সিদ্ধান্তটো')[0].strip().rstrip('।')
        if n['ok']:
            en_w = ('The statements say %s, and every way of drawing them forces that %s, so the conclusion holds in every case'
                    % (pre_en, con_en))
            as_w = ('বিবৃতিবোৰে কয় %s, আৰু যিকোনো ধৰণে অঁকিলেও %s হয়, সেয়ে সিদ্ধান্ত সকলো ক্ষেত্ৰতে সত্য'
                    % (pre_as, con_as))
        else:
            x, y = con[1], con[2]
            hit = None
            for r in n['witness']:
                if x in r and y not in r and con[0] in ('all', 'some', 'somenot'):
                    hit = r
                    break
                if x in r and y in r and con[0] == 'no':
                    hit = r
                    break
            hit = hit or next((r for r in n['witness'] if x in r), n['witness'][0])
            others = [t for t in sorted(hit) if t != x and not is_verb(t)]
            en_wit = 'a %s' % x + ('' if not others else ' that is also ' + ' and '.join(art(t) + ' ' + t for t in others))
            con_words = [w for w in as_con[1]]
            n_cut = max(1, len(con_words) - len(con[2].split()))
            as_wit = 'এটা %s' % ' '.join(con_words[:n_cut])
            en_w = ('The statements say only %s, and a case with %s still satisfies them while the conclusion that %s fails'
                    % (pre_en, en_wit, con_en))
            as_w = ('বিবৃতিবোৰে মাত্ৰ কয় %s, আৰু %s থকা এটা ক্ষেত্ৰই সেইবোৰ সত্য ৰাখে, কিন্তু তাত সিদ্ধান্ত %s মিছা হয়'
                    % (pre_as, as_wit, con_as))

        en_r, as_r = [], []
        for o in wrong:
            t, a = o['en'], o['as']
            if t.startswith('Cannot be determined'):
                en_r.append('%s is wrong because the statements settle the question either way' % t)
                as_r.append('%s ভুল, কাৰণ বিবৃতিয়ে প্ৰশ্নটো নিৰ্ণয় কৰিয়েই দিয়ে' % a)
            elif t.startswith('Only some'):
                en_r.append('%s is weaker than the statements, which speak of all' % t)
                as_r.append('%s বিবৃতিতকৈ দুৰ্বল, কাৰণ বিবৃতিয়ে সকলোৰ কথা কয়' % a)
            elif t.startswith(('Yes', 'No,')):
                en_r.append('%s is the opposite verdict, which the working above rules out' % t)
                as_r.append('%s বিপৰীত ৰায়, যি ওপৰৰ যুক্তিয়ে খণ্ডন কৰে' % a)
            else:
                en_r.append('%s is a different statement that the premises do not force' % t)
                as_r.append('%s আন এটা বিবৃতি, যি পূৰ্বৱৰ্তী বিবৃতিয়ে বাধ্য নকৰে' % a)
        q['explanation'] = {'en': '%s. So the answer is %s. The other options fail: %s.' % (en_w, k_en, '; '.join(en_r)),
                            'as': '%s। সেয়ে সঠিক বিকল্প %s। আন বিকল্পবোৰ নিমিলে: %s।' % (as_w, k_as, ', '.join(as_r))}
        texts.append(q['explanation']['en'])
    import collections
    dup = [x for x, c in collections.Counter(texts).items() if c > 1]
    if dup:
        idx = collections.defaultdict(list)
        for j, x in enumerate(texts):
            idx[x].append(j)
        print([idx[d] for d in dup])
        raise SystemExit('%d rows share a sentence' % len(dup))
    render.save(F, qs)
    print('rows', len(qs), 'distinct', len(set(texts)),
          'min en', min(len(t.split()) for t in texts),
          'min as', min(len(q['explanation']['as'].split()) for q in qs))


if __name__ == '__main__':
    main()
