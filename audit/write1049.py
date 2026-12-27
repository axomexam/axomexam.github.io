"""Batch 1049: Assamese options and explanations for the narration bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1049')
import render
from keys import KEYS

F = ('data/exams/assam-police-combo/general-english/grammar/direct-indirect-speech/'
     'question-001.json')
REP = {'said': 'কৈছিল', 'says': 'কয়', 'told': 'কৈছিল', 'asked': 'সুধিছিল',
       'ordered': 'আদেশ দিছিল', 'requested': 'অনুৰোধ কৰিছিল', 'advised': 'পৰামৰ্শ দিছিল',
       'exclaimed': 'আচৰিত হৈ কৈছিল', 'wished': 'ইচ্ছা কৰিছিল', 'prayed': 'প্ৰাৰ্থনা কৰিছিল',
       'suggested': 'প্ৰস্তাৱ দিছিল'}
AUX = {'is': 'আছে', 'are': 'আছে', 'am': 'আছে', 'was': 'আছিল', 'were': 'আছিল',
       'has': 'আছে', 'have': 'আছে', 'had': 'আছিল', 'will': "হ'ব", 'shall': "হ'ব",
       'would': "হ'ব", 'can': 'পাৰে', 'could': 'পাৰিছিল', 'may': 'পাৰে', 'might': 'পাৰে',
       'must': 'লাগে', 'should': 'উচিত', 'boils': 'উতলে'}
PRON = {'he': 'তেওঁ', 'she': 'তাই', 'I': 'মই', 'they': 'তেওঁলোক', 'we': 'আমি', 'it': 'ই',
        'him': 'তেওঁক', 'her': 'তাইক', 'me': 'মোক', 'us': 'আমাক', 'them': 'তেওঁলোকক',
        'my': 'মোৰ', 'his': 'তেওঁৰ', 'hers': 'তাইৰ', 'those': 'সেই', 'these': 'এই'}


def toks(s):
    return [t for t in re.findall(r"[A-Za-z']+", s)]


def as_option(key, key_as, opt):
    if opt == key:
        return key_as
    kt, ot = toks(key), toks(opt)
    as_ = key_as
    added = [w for w in ot if w not in kt]
    removed = [w for w in kt if w not in ot]
    unresolved = []
    for w in removed:
        if w in REP and w not in REP.get('_skip', ''):
            new = [x for x in added if x in REP]
            if new:
                as_ = as_.replace(REP[w], REP[new[0]], 1)
                added.remove(new[0])
                continue
        if w in AUX and w != 'should':
            new = [x for x in added if x in AUX]
            if new:
                as_ = as_.replace(AUX[w], AUX[new[0]], 1)
                added.remove(new[0])
                continue
        unresolved.append(w)
    if added or unresolved:
        flag = (added[0] if added else unknown(ot, kt))
        if flag:
            as_ = as_[:-1] + ' (%s)।' % flag
    return as_


def unknown(ot, kt):
    for w in ot:
        if w not in kt and w not in ('that', 'if', 'to', 'not'):
            return w
    return ''


def row_type(ds):
    if re.match(r'^May ', ds):
        return 'optative'
    if ds.endswith('!'):
        return 'excl'
    if ds.startswith('Do not '):
        return 'advise'
    if ds.startswith('Please '):
        return 'request'
    if re.match(r'^(Close|Open|Bring|Wait|Sit|Go)\b', ds):
        return 'order'
    if ds.startswith('Let us'):
        return 'suggest'
    if ds.endswith('?'):
        return 'wh' if re.match(r'^(Where|What|Why|When|Who|How)\b', ds) else 'yn'
    return 'stmt'


SHIFT = [('is ', 'was '), ('am ', 'was '), ('are ', 'were '), ('have ', 'had '),
         ('has ', 'had '), ('will ', 'would '), ('shall ', 'would '), ('can ', 'could '),
         ('may ', 'might '), ('must ', 'had to'), ('know ', 'knew '), ('knows ', 'knew '),
         ('want ', 'wanted '), ('wants ', 'wanted '), ('need ', 'needed '),
         ('needs ', 'needed '), ('met ', 'had met '), ('wrote ', 'had written '),
         ('ate ', 'had eaten '), ('went ', 'had gone '), ('bought ', 'had bought '),
         ('saw ', 'had seen '), ('said ', 'had said ')]
TIME = {'tomorrow': 'the next day', 'yesterday': 'the previous day', 'today': 'that day',
        'here': 'there', 'now': 'then', 'these': 'those', 'this': 'that'}
WORDS_EN = {'stmt': 'a statement', 'yn': 'a yes-no question', 'wh': 'a wh-question',
            'order': 'an order', 'request': 'a request', 'advise': 'advice',
            'excl': 'an exclamation', 'optative': 'a wish or prayer', 'suggest': 'a suggestion'}
WORDS_AS = {'stmt': 'বিবৃতি', 'yn': 'হয়-নাই প্ৰশ্ন', 'wh': 'wh-প্ৰশ্ন', 'order': 'আদেশ',
            'request': 'অনুৰোধ', 'advise': 'পৰামৰ্শ', 'excl': 'আৱেগ', 'optative': 'ইচ্ছা বা প্ৰাৰ্থনা',
            'suggest': 'প্ৰস্তাৱ'}
RULE_EN = {
 'stmt': 'a reported statement takes "that" and the tense of the direct verb moves one step back',
 'yn': 'a reported yes-no question takes "if" and the words go in statement order',
 'wh': 'a reported wh-question keeps the wh-word but drops the question order',
 'order': 'a reported order takes the verb "ordered" with "to + base"',
 'request': 'a reported request takes "requested" with "to + base"',
 'advise': 'reported advice takes "advised" with "not to + base"',
 'excl': 'a reported exclamation takes "exclaimed that" and "very" before the adjective',
 'optative': 'a reported wish takes "wished that" or "prayed that" with "might"',
 'suggest': '"Let us" becomes "suggested that … should + base"',
}
RULE_AS = {
 'stmt': 'reported statement ত "that" আৰু direct verb ৰ tense এখোজ পিছলৈ যায়',
 'yn': 'reported yes-no question ত "if" আৰু শব্দবোৰ statement ৰ ক্ৰমত হয়',
 'wh': 'reported wh-question ত wh-word থাকে, কিন্তু প্ৰশ্নৰ ক্ৰম নাথাকে',
 'order': 'reported order ত "ordered" আৰু "to + base" লাগে',
 'request': 'reported request ত "requested" আৰু "to + base" লাগে',
 'advise': 'reported advice ত "advised" আৰু "not to + base" লাগে',
 'excl': 'reported exclamation ত "exclaimed that" আৰু adjective ৰ আগত "very"',
 'optative': 'reported wish ত "wished that" বা "prayed that" ৰ লগত "might"',
 'suggest': '"Let us" ৰ পৰা "suggested that … should + base" হয়',
}


def trap(opt, key, kind, truth=False, present=False):
    o = opt
    if truth and re.search(r'\b(was|were|had)\b', o) and not re.search(r'\b(was|were|had)\b', key):
        return ('Option "%s" backshifts a general truth, which keeps its present tense.' % o,
                '"%s" ত চিৰন্তন সত্যৰ tense পিছলৈ নিয়া হৈছে, যি বৰ্তমানতে থাকে।' % o)
    if present and re.search(r'\b(was|were|had|would|could)\b', o) and \
            not re.search(r'\b(was|were|had|would|could)\b', key):
        return ('Option "%s" backshifts even though the reporting verb is in the present.' % o,
                '"%s" ত reporting verb বৰ্তমানত থকা স্বত্বেও tense পিছলৈ নিয়া হৈছে।' % o)
    if kind in ('stmt',) and re.match(r'^\w+ asked that', o):
        return ('Option "%s" uses "asked" for a statement, but "asked" belongs to questions.' % o,
                '"%s" ত statement ত "asked" আছে, কিন্তু "asked" প্ৰশ্নৰ বাবে।' % o)
    if kind in ('yn', 'wh') and re.match(r'^\w+ said', o):
        return ('Option "%s" keeps "said" for a question, where "asked" is required.' % o,
                '"%s" ত প্ৰশ্নত "said" আছে, "asked" লাগে।' % o)
    if kind == 'yn' and ' that ' in o:
        return ('Option "%s" uses "that" for a yes-no question, which needs "if".' % o,
                '"%s" ত yes-no question ত "that" আছে, "if" লাগে।' % o)
    if kind == 'yn' and re.search(r'\b(was|were|is|are|did|do|does|had|have|has) (I|he|she|they|we)\b', o):
        return ('Option "%s" keeps the question word order instead of statement order.' % o,
                '"%s" ত প্ৰশ্নৰ শব্দ-ক্ৰম ৰখা হৈছে, statement ৰ ক্ৰম লাগে।' % o)
    if kind == 'wh' and re.search(r'\b(was|were|is|are|did|do|does|would|will) (I|he|she|they|we)\b', o):
        return ('Option "%s" keeps the auxiliary before the subject, which a reported question never does.' % o,
                '"%s" ত auxiliary subject ৰ আগত আছে, যি reported question ত নহয়।' % o)
    if kind in ('order', 'request') and (' that ' in o or ' for ' in o):
        return ('Option "%s" uses "that" or "for" where the reported order needs "to + base".' % o,
                '"%s" ত "that"/"for" আছে, reported order ত "to + base" লাগে।' % o)
    if kind == 'advise' and ' not that ' in o:
        return ('Option "%s" puts "not that" instead of "not to".' % o,
                '"%s" ত "not that" আছে, "not to" লাগে।' % o)
    if re.search(r'\b(is|has|will|can|may|are|have|shall)\b', o) and not re.search(
            r'\b(is|has|will|can|may|are|have|shall)\b', key) and ' is ' not in key \
            and ' are ' not in key:
        return ('Option "%s" keeps the direct tense, so the backshift is lost.' % o,
                '"%s" ত direct ৰ tense ৰখা হৈছে, backshift হেৰাইছে।' % o)
    if re.search(r'\b(I|me|my)\b', o) and not re.search(r'\b(I|me|my)\b', key):
        return ('Option "%s" leaves the first-person pronoun of the direct speech unchanged.' % o,
                '"%s" ত direct speech ৰ first-person pronoun সলনি হোৱা নাই।' % o)
    return ('Option "%s" breaks the reporting pattern this sentence needs.' % o,
            '"%s" এই বাক্যৰ reporting pattern ভাঙিছে।' % o)


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        key_as = KEYS[key]
        ds = re.search(r'"(.+)"', q['q']['en']).group(1)
        kind = row_type(ds)
        for o in q['options']:
            o['as'] = as_option(key, key_as, o['en'])
        truth = bool(re.search(r'\b(sun|water|earth|plants|birds)\b', ds)) or 'boils' in ds
        present_rep = ' says, ' in q['q']['en']
        shift_txt = ''
        as_shift = ''
        if kind in ('stmt', 'yn', 'wh'):
            if truth:
                verb = next((w for w in toks(ds) if w in ('is', 'are', 'needs', 'need', 'fly',
                                                          'boils', 'was')), 'is')
                shift_txt = ('the sentence states a general truth, so its tense stands unchanged and "%s" '
                             'stays as it is' % verb)
                as_shift = 'বাক্যটো চিৰন্তন সত্য, সেয়ে tense সলনি নহয়'
            elif present_rep:
                shift_txt = ('the reporting verb stays in the present, so the reported verb keeps its own tense')
                as_shift = 'reporting verb বৰ্তমান কালত, সেয়ে reported verb ৰ tense সলনি নহয়'
            else:
                pair = next(((a, b) for a, b in SHIFT if re.search(r'\b' + a.strip() + r'\b', ds)), None)
                if pair:
                    shift_txt = 'the direct "%s" becomes "%s"' % (pair[0].strip(), pair[1].strip())
                    as_shift = '"%s" ৰ পৰা "%s" হয়' % (pair[0].strip(), pair[1].strip())
        time_txt = ''
        for w, v in TIME.items():
            if re.search(r'\b' + w + r'\b', ds) and v.split()[0] in key:
                time_txt = 'and the word "%s" comes out as "%s"' % (w, v)
                break
        wrong = [o['en'] for j, o in enumerate(q['options']) if j != q['correct']]
        tr = [trap(w, key, kind, truth, present_rep) for w in wrong[:2]]
        body_en = '; '.join(x for x in (shift_txt, time_txt) if x)
        q['explanation'] = {
            'en': ('The direct speech "%s" is %s, and %s. In this row %s. %s Check: "%s" is the indirect form '
                   'of "%s".' % (ds, WORDS_EN[kind], RULE_EN[kind],
                                 body_en or 'the pattern above applies without any further change',
                                 ' '.join(x[0] for x in tr), key, ds)),
            'as': ('Direct speech "%s" %s, আৰু %s. এই শাৰীত %s. %s পৰীক্ষা: "%s" হৈছে "%s" ৰ indirect ৰূপ।'
                   % (ds, WORDS_AS[kind], RULE_AS[kind],
                      '; '.join(x for x in (as_shift, 'সময় আৰু স্থানৰ শব্দ সলনি হয়' if time_txt else '')
                               if x) or 'ওপৰৰ নিয়ম কোনো সলনি নোহোৱাকৈ প্ৰয়োগ হয়',
                      ' '.join(x[1] for x in tr), key_as, ds)),
            'as': ('Direct speech "%s" %s, আৰু %s. এই শাৰীত %s. %s পৰীক্ষা: "%s" হৈছে "%s" ৰ indirect ৰূপ।'
                   % (ds, WORDS_AS[kind], RULE_AS[kind],
                      '; '.join(x for x in (as_shift, 'সময় আৰু স্থানৰ শব্দ সলনি হয়' if time_txt else '')
                               if x) or RULE_AS[kind],
                      ' '.join(x[1] for x in tr), key_as, ds)),
        }
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()
