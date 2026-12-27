"""Batch 1074: repair the rows whose answer is printed in the stem or whose grammar leaves it open, then explain all."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1074')
import br
import render

F = ('data/exams/assam-police-combo/logical-reasoning/verbal-reasoning/blood-relations/'
     'question-001.json')
AS_REL = {'father': 'দেউতা', 'mother': 'মা', 'brother': 'ভাই', 'sister': 'ভনী', 'son': 'পুত্ৰ',
          'daughter': 'জীয়ৰী', 'grandfather': 'ককা', 'grandmother': 'আইতা', 'uncle': 'খুৰা',
          'aunt': 'পেহী', 'nephew': 'ভতিজা', 'niece': 'ভতিজী', 'grandson': 'নাতি',
          'granddaughter': 'নাতিনী', 'cousin': 'কাজিন', 'son-in-law': 'জোঁৱাই',
          'daughter-in-law': 'বোৱাৰী', 'father-in-law': 'শহুৰ', 'mother-in-law': 'শাহু'}


def statements(q):
    return br.STMT.findall(q['q']['en'])


def repair_stem_rows(qs):
    """Rows 0-9 print the answer word in the stem; rows 84-87 never fix the gender of the person asked about."""
    fixed = []
    for i in range(10):
        q = qs[i]
        letters = br.ASK.search(q['q']['en']).groups()
        a = re.search(r', (\w+) is the', q['q']['en']).group(1)
        mid = letters[1]
        child = [s[2] for s in statements(q) if s[1] in ('father', 'mother')][0]
        sex1, sex2 = ('father', 'mother') if i % 2 == 0 else ('mother', 'father')
        q['q']['en'] = ('In a family, %s is the %s of %s. %s is the %s of %s. How is %s related to %s?'
                        % (a, sex1, mid, mid, sex2, child, a, child))
        ans = 'grandfather' if sex1 == 'father' else 'grandmother'
        rest = ['grandfather', 'grandmother', 'uncle', 'brother']
        while ans in rest:
            rest.remove(ans)
        rest = rest[:3]
        slot = i % 4
        opts = rest[:]
        opts.insert(slot, ans)
        q['options'] = [{'option': 'ABCD'[n], 'en': o, 'as': AS_REL[o]} for n, o in enumerate(opts)]
        q['correct'] = slot
        fixed.append(i)
    for i in range(84, 88):
        q = qs[i]
        names, _ = br.solve(q)
        key = q['options'][q['correct']]['en']
        want = 'father' if key == 'grandfather' else 'mother'
        f = br.ASK.search(q['q']['en'])
        target, other = f.groups()
        st = statements(q)
        for who, rel, of in st:
            if of == target and rel in ('son', 'daughter'):
                q['q']['en'] = q['q']['en'].replace('%s is the %s of %s' % (who, rel, of),
                                                    '%s is the %s of %s' % (of, want, who))
                break
        fixed.append(i)
    return fixed


def explain_en(q, names):
    st = statements(q)
    target, other = br.ASK.search(q['q']['en']).groups()
    key = q['options'][q['correct']]['en']
    chain = '; '.join('%s is the %s of %s' % s for s in st)
    rest = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
    return ("The %d statements have to be read together as one family tree: %s. Following the links from %s onwards, "
            "the chain ends at %s, so %s is %s's %s. The other three names — %s — each need a link the statements "
            "never give. Check: \"%s is %s's %s\"."
            % (len(st), chain, other, target, target, other, key, ', '.join(rest), target, other, key))


def explain_as(q, names):
    st = statements(q)
    target, other = br.ASK.search(q['q']['en']).groups()
    key = q['options'][q['correct']]['en']
    chain = '; '.join('%s %s ৰ %s' % (s[0], s[2], AS_REL.get(s[1], s[1])) for s in st)
    rest = [o['as'] for j, o in enumerate(q['options']) if j != q['correct']]
    return ("এই %d টা বিবৃতি একেলগে এখন বংশলতিকা হিচাপে পঢ়িব লাগে: %s। %s ৰ পৰা সংযোগবোৰ অনুসৰণ কৰিলে %s পোৱা যায়, "
            "সেয়ে %s হ'ল %s ৰ %s। বাকী তিনিটা নাম — %s — ৰ বাবে বিবৃতিত নথকা সংযোগ লাগিব। পৰীক্ষা: "
            "\"%s %s ৰ %s\"।"
            % (len(st), chain, other, target, target, other, AS_REL.get(key, key), ', '.join(rest), target, other,
               AS_REL.get(key, key)))


def main():
    qs = json.load(open(F, encoding='utf8'))
    fixed = repair_stem_rows(qs)
    for i, q in enumerate(qs):
        names, hits = br.solve(q)
        assert names and hits == [q['correct']], (i, names, hits, q['correct'])
        q['explanation'] = {'en': explain_en(q, names), 'as': explain_as(q, names)}
    render.save(F, qs)
    amb = [i for i, q in enumerate(qs) if len(br.solve(q)[0]) > 1]
    print('rows', len(qs), 'stems repaired', fixed, 'still ambiguous', amb)


if __name__ == '__main__':
    main()
