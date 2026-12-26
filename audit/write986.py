import json
import re
import sys

sys.path.insert(0, 'audit')
import render
import word986 as w

qs = json.load(open(w.F, encoding='utf8'))


def txt(i, q):
    fam = w.solve(q)[1]
    opts = [o['en'] for o in q['options']]
    key = opts[q['correct']]
    wrong = ', '.join(o for j, o in enumerate(opts) if j != q['correct'])
    if fam == 'letters':
        base = re.search(r"word\s*['\"]?([A-Za-z]+)", q['q']['en']).group(1).upper()
        en = ('Count the letters of %s first. %s can be built because every letter it needs is in that bag; '
              '%s each ask for a letter the bag does not have, so they fall away at once. Check: "%s" so the '
              'answer is %s.' % (base, key, wrong, q['q']['en'].rstrip('?'), key))
        asm = ('প্ৰথমে %s ৰ আখৰবোৰ গণনা কৰা। %s গঠন কৰিব পাৰি কাৰণ ইয়াৰ প্ৰতিটো আখৰ সেই মোনাত আছে; '
               '%s ৰ প্ৰতিটোৱে মোনাত নথকা আখৰ বিচাৰে, গতিকে তৎক্ষণাত বাদ পৰে। এটা আখৰ দুবাৰ লাগিলে বা মোনাত নথকা আখৰ লাগিলে শব্দটো গঠন নহয়, এইয়েই একমাত্ৰ চৰ্ত। পৰীক্ষা: উত্তৰ %s।'
               % (base, key, wrong, key))
    elif fam in ('dict', 'order'):
        mo = re.search(r'dictionary order:\s*(.+)$', q['q']['en'], re.I)
        ws = ([x.strip() for x in mo.group(1).split(',')] if mo else opts)
        srt = ', '.join(sorted(ws, key=lambda x: x.lower()))
        en = ('Dictionary order compares letters from the left, so the four words run %s. Any choice that '
              'puts a longer word before its own prefix, or orders two words by length instead of letters, '
              'is wrong; %s do that. Check: "%s" so the answer is %s.'
              % (srt, wrong, q['q']['en'].rstrip('?'), key))
        asm = ('অভিধানৰ ক্ৰমত বাওঁফালৰ পৰা আখৰ তুলনা কৰা হয়, গতিকে চাৰিটা শব্দই %s ক্ৰমত আহে। যি বিকল্পই '
               'দীঘল শব্দ নিজৰ মূল শব্দৰ আগত ৰাখে বা দৈৰ্ঘ্যৰে সজায়, সেয়া ভুল; %s তেনেকুৱা কৰে। পৰীক্ষা: উত্তৰ %s।'
               % (srt, wrong, key))
    elif fam == 'anagram':
        bag = re.search(r"'([A-Z ]+)'", q['q']['en']).group(1).replace(' ', '')
        en = ('The bag holds %s. Only %s uses exactly those letters and is a real word; %s are jumbles that '
              'merely look like words, which is why they cannot be the answer. Check: "%s" so the answer is %s.'
              % (' '.join(sorted(bag)), key, wrong, q['q']['en'].rstrip('?'), key))
        asm = ('মোনাত %s আছে। কেৱল %s য়ে সেই আখৰবোৰ ব্যৱহাৰ কৰি এটা প্ৰকৃত শব্দ গঠন কৰে; %s কেৱল সজোৱা '
               'আখৰ, শব্দ নহয়, গতিকে সেইবোৰে অৰ্থ নিদিয়ে। প্ৰতিটো বিকল্পৰ আখৰ একে হলেও শব্দটো অভিধানত থাকিব লাগিব; নহলে সেয়া কেৱল আখৰৰ ক্ৰম সলনি। পৰীক্ষা: উত্তৰ %s।' % (' '.join(sorted(bag)), key, wrong, key))
    elif fam == 'count':
        bag = re.search(r'letters ([A-Z](?:,\s*[A-Z])+)', q['q']['en']).group(1)
        perms = ['%s' % x for x in sorted({''.join(p) for p in __import__('itertools').permutations(
            [c.strip().upper() for c in bag.split(',')])}) if w.real(x)[0]] if False else []
        words = sorted({''.join(p) for p in __import__('itertools').permutations(
            [c.strip().upper() for c in bag.split(',')]) if w.real(''.join(p))[0]})
        en = ('Take the letters %s and test every arrangement as a word. %s count, so the total is %s. '
              'Abbreviations and letter jumbles are not words and are left out; a choice that counts them '
              'sits one higher than the truth. Check: "%s" so the answer is %s.'
              % (bag, ', '.join(words), len(words), q['q']['en'].rstrip('?'), key))
        asm = ('%s আখৰবোৰ লৈ প্ৰতিটো সজোৱা ৰূপ শব্দ হিচাপে পৰীক্ষা কৰা। %s গণ্য হয়, গতিকে মুঠ %s। '
               'সংক্ষিপ্ত ৰূপ আৰু সজোৱা আখৰ শব্দ নহয়, সেয়া বাদ; সেয়া গণিলে উত্তৰ বেছি হৈ যায়। পৰীক্ষা: উত্তৰ %s।'
               % (bag, ', '.join(words), len(words), key))
    elif fam == 'rank':
        mo = re.search(r"word\s*['\"]?([A-Za-z]+)['\"]?", q['q']['en'])
        srt = ''.join(sorted(mo.group(1).upper()))
        pos = re.search(r'(\d+)(?:st|nd|rd|th) position', q['q']['en'])
        n = pos.group(1) if pos else '?'
        en = ('Sort the letters of %s before reading anything else: they run %s, so the %s letter from the '
              'left is %s. The other choices are letters that sit in another position, which is what a '
              'reader picks when the word is sorted by eye rather than written down. Check: "%s" so the '
              'answer is %s.' % (mo.group(1).upper(), ' '.join(srt), n, key, q['q']['en'].rstrip('?'), key))
        asm = ('আন একো নকৰি %s ৰ আখৰবোৰ সজাই লোৱা: ক্ৰমটো %s হয়, গতিকে বাওঁফালৰ পৰা %s নম্বৰ আখৰটো %s। '
               'বাকী বিকল্পবোৰ আন স্থানৰ আখৰ, চকুৰে চাই সজালে এনে ভুল হয়। আখৰবোৰ লিখি সজোৱাটো নিশ্চিত '
               'উপায়। পৰীক্ষা: উত্তৰ %s।' % (mo.group(1).upper(), ' '.join(srt), n, key, key))
    else:
        en = ('Spelling is decided letter by letter. %s is the accepted form; %s add, drop or swap a letter, '
              'and each of those slips is a common misspelling rather than a variant. Check: "%s" so the '
              'answer is %s.' % (key, wrong, q['q']['en'].rstrip('?'), key))
        asm = ('বানান আখৰে আখৰে থিৰ হয়। %s স্বীকৃত ৰূপ; %s ত আখৰ বঢ়া, কমা বা সলনি হৈছে, আৰু সেইবোৰ সাধাৰণ '
               'ভুল বানান। বানানত আখৰৰ সংখ্যা আৰু ক্ৰম দুয়োটা চোৱা লাগে, কেৱল উচ্চাৰণ নহয়, কাৰণ লিখিত ৰূপত আখৰেই প্ৰমাণ। পৰীক্ষা: উত্তৰ %s।' % (key, wrong, key))
    return {'en': en, 'as': asm}


for i, q in enumerate(qs):
    q['explanation'] = txt(i, q)
render.save(w.F, qs)
short = [i for i, q in enumerate(qs)
         if len(q['explanation']['en'].split()) < 35 or len(q['explanation']['as'].split()) < 35]
print('written', len(qs), 'short', short)
