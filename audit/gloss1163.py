"""Batch 1163: Assamese of every option in the general grammar bank.

Most options are forms of one word, so the gloss is generated from a table of pronouns, verbs, degrees and
question tags; the rest is written by hand in MANUAL.
"""
import json
import re
import sys

sys.path.insert(0, 'audit')
import adj1162 as D  # noqa: E402
import opt1160 as A  # noqa: E402
import opt1161 as B  # noqa: E402

PRON = {
 'I': ('মই', 'কৰ্তা'), 'me': ('মোক', 'কৰ্ম'), 'my': ('মোৰ', 'অধিকাৰসূচক'), 'mine': ('মোৰটো', 'স্বত্বসূচক'),
 'we': ('আমি', 'কৰ্তা'), 'us': ('আমাক', 'কৰ্ম'), 'our': ('আমাৰ', 'অধিকাৰসূচক'), 'ours': ('আমাৰটো', 'স্বত্বসূচক'),
 'you': ('তুমি/আপুনি', 'কৰ্তা'), 'your': ('তোমাৰ', 'অধিকাৰসূচক'), 'yours': ('তোমাৰটো', 'স্বত্বসূচক'),
 'he': ('তেওঁ', 'কৰ্তা'), 'him': ('তেওঁক', 'কৰ্ম'), 'his': ('তেওঁৰ', 'অধিকাৰসূচক'),
 'she': ('তাই', 'কৰ্তা'), 'her': ('তাইক/তাইৰ', 'কৰ্ম বা অধিকাৰসূচক'), 'hers': ('তাইৰটো', 'স্বত্বসূচক'),
 'it': ('ই/সেয়া', 'কৰ্তা বা কৰ্ম'), 'its': ('ইয়াৰ', 'অধিকাৰসূচক'),
 'they': ('তেওঁলোক', 'কৰ্তা'), 'them': ('তেওঁলোকক', 'কৰ্ম'), 'their': ('তেওঁলোকৰ', 'অধিকাৰসূচক'),
 'theirs': ('তেওঁলোকৰটো', 'স্বত্বসূচক'),
 'myself': ('মই নিজে', 'আত্মবাচক'), 'yourself': ('তুমি নিজে', 'আত্মবাচক'),
 'himself': ('তেওঁ নিজে', 'আত্মবাচক'), 'herself': ('তাই নিজে', 'আত্মবাচক'),
 'itself': ('ই নিজে', 'আত্মবাচক'), 'ourselves': ('আমি নিজে', 'আত্মবাচক'),
 'yourselves': ('তোমালোকে নিজে', 'আত্মবাচক'), 'themselves': ('তেওঁলোকে নিজে', 'আত্মবাচক'),
 'Him': ('তেওঁক', 'কৰ্ম'), 'He': ('তেওঁ', 'কৰ্তা'), 'His': ('তেওঁৰ', 'অধিকাৰসূচক'),
 'Herself': ('তাই নিজে', 'আত্মবাচক'), 'Himself': ('তেওঁ নিজে', 'আত্মবাচক'),
 'Them': ('তেওঁলোকক', 'কৰ্ম'), 'They': ('তেওঁলোক', 'কৰ্তা'), 'It': ('ই/সেয়া', 'কৰ্তা বা কৰ্ম'),
 'I': ('মই', 'কৰ্তা'), 'She': ('তাই', 'কৰ্তা'), 'Her': ('তাইক/তাইৰ', 'কৰ্ম বা অধিকাৰসূচক'),
 'Us': ('আমাক', 'কৰ্ম'), 'We': ('আমি', 'কৰ্তা'), 'You': ('তুমি/আপুনি', 'কৰ্তা'),
 'each other': ('পৰস্পৰে (দুজনৰ বাবে)', 'পাৰস্পৰিক সৰ্বনাম'),
 'one another': ('পৰস্পৰে (দুজনাৰ অধিকৰ বাবে)', 'পাৰস্পৰিক সৰ্বনাম'),
 'each another': ('ভুল গাঁথনি', 'ভুল সৰ্বনাম'),
 'ourself': ('ভুল ৰূপ (বহুবচনত ourselves)', 'ভুল সৰ্বনাম'),
}

AUX = {
 'am': ('হও', 'কেৱল I ৰ সৈতে'),
 'is': ('হয়', 'একবচন বৰ্তমান'), 'are': ('হয়', 'বহুবচন বৰ্তমান'),
 'was': ('আছিল', 'একবচন অতীত'), 'were': ('আছিল', 'বহুবচন অতীত'),
 'has': ('আছে', 'একবচন পূৰ্ণ বৰ্তমান'), 'have': ('আছে', 'বহুবচন পূৰ্ণ বৰ্তমান'),
 'had': ('আছিল', 'পূৰ্ণ অতীত'), 'do': ('কৰা', 'বৰ্তমান'), 'does': ('কৰা', 'একবচন বৰ্তমান'),
 'did': ('কৰা', 'অতীত'), 'will': ('হব', 'ভৱিষ্যৎ'), 'would': ('হলহেঁতেন', 'অতীতৰ ভৱিষ্যৎ'),
 'can': ('পাৰা', 'সামৰ্থ্য'), 'could': ('পাৰা', 'অতীতৰ সামৰ্থ্য'),
 'may': ('পাৰো (অনুজ্ঞা)', 'অনুজ্ঞা বা সম্ভাৱনা'), 'might': ('হব পাৰে', 'ক্ষীণ সম্ভাৱনা'),
 'must': ('নিশ্চয়/অবশ্যই', 'বাধ্যবাধকতা বা নিশ্চিত অনুমান'),
 'should': ('উচিত', 'কৰ্তব্য'), 'shall': ('হব', 'ভৱিষ্যৎ বা প্ৰস্তাৱ'),
 'ought to': ('উচিত', 'নৈতিক কৰ্তব্য'), 'need': ('প্ৰয়োজন', 'প্ৰয়োজনীয়তা'), 'dare': ('সাহ কৰা', 'সাহস'),
}

VERB = {
 'go': ('যোৱা', 'goes', 'went', 'gone', 'going'),
 'do': ('কৰা', 'does', 'did', 'done', 'doing'),
 'have': ('থকা', 'has', 'had', 'had', 'having'),
 'play': ('খেলা', 'plays', 'played', 'played', 'playing'),
 'read': ('পঢ়া', 'reads', 'read', 'read', 'reading'),
 'sleep': ('শোৱা', 'sleeps', 'slept', 'slept', 'sleeping'),
 'wait': ('অপেক্ষা কৰা', 'waits', 'waited', 'waited', 'waiting'),
 'arrive': ('আহি পোৱা', 'arrives', 'arrived', 'arrived', 'arriving'),
 'live': ('বাস কৰা', 'lives', 'lived', 'lived', 'living'),
 'finish': ('শেষ কৰা', 'finishes', 'finished', 'finished', 'finishing'),
 'leave': ('গুচি যোৱা', 'leaves', 'left', 'left', 'leaving'),
 'come': ('অহা', 'comes', 'came', 'come', 'coming'),
 'work': ('কাম কৰা', 'works', 'worked', 'worked', 'working'),
 'see': ('দেখা', 'sees', 'saw', 'seen', 'seeing'),
 'eat': ('খোৱা', 'eats', 'ate', 'eaten', 'eating'),
 'write': ('লিখা', 'writes', 'wrote', 'written', 'writing'),
 'ask': ('সুধা', 'asks', 'asked', 'asked', 'asking'),
 'help': ('সহায় কৰা', 'helps', 'helped', 'helped', 'helping'),
 'pay': ('দিয়া', 'pays', 'paid', 'paid', 'paying'),
 'win': ('জিকা', 'wins', 'won', 'won', 'winning'),
 'open': ('খোলা', 'opens', 'opened', 'opened', 'opening'),
 'cancel': ('বাতিল কৰা', 'cancels', 'cancelled', 'cancelled', 'cancelling'),
 'stop': ('ৰোৱা', 'stops', 'stopped', 'stopped', 'stopping'),
 'reach': ('পোৱা', 'reaches', 'reached', 'reached', 'reaching'),
 'stay': ('থকা', 'stays', 'stayed', 'stayed', 'staying'),
 'begin': ('আৰম্ভ কৰা', 'begins', 'began', 'begun', 'beginning'),
 'read': ('পঢ়া', 'reads', 'read', 'read', 'reading'),
}


EXTRA_DEG = {
 'easy': ('সহজ', 'easier', 'easiest'),
 'elder': ('ডাঙৰ (ভাই-ভনীৰ মাজত)', 'elder', 'eldest'),
 'few': ('কম (গণনীয়)', 'fewer', 'fewest'),
 'little': ('কম (অগণনীয়)', 'less', 'least'),
 'historic': ('ঐতিহাসিক', 'more historic', 'most historic'),
 'senior': ('জ্যেষ্ঠ', 'senior', 'senior'),
 'timid': ('লাজুকী', 'timider', 'timidest'),
}

TAG_PRON = {'i': 'মই', 'you': 'তুমি/আপুনি', 'he': 'তেওঁ', 'she': 'তাই', 'it': 'ই', 'we': 'আমি', 'they': 'তেওঁলোক'}


def tag_gloss(text):
    """'isn't she' -> what auxiliary and what pronoun the tag carries, so a wrong tag can be named as such."""
    m = re.fullmatch(r"(\w+?)(n't)?\s+(i|you|he|she|it|we|they)", text.lower())
    if not m:
        return None
    aux, neg, pron = m.group(1), bool(m.group(2)), m.group(3)
    aux = {'wo': 'will', 'sha': 'shall', 'ca': 'can', 'ai': 'is'}.get(aux, aux)
    if aux.endswith('s') and aux not in ('is', 'has', 'was', 'does'):
        aux = aux[:-1]
    return '%sৰ টেগ (%s, %s)' % (TAG_PRON[pron], 'নঞৰ্থক' if neg else 'হঁ-ধৰ্মী', aux)


MANUAL = {
 'Every': 'প্ৰতিটো (of ৰ লগত নালাগে)', 'one other': 'ভুল গাঁথনি',
 'Because': 'কাৰণ (বাক্যৰ আৰম্ভণিত)',
 # articles and determiners
 'A': 'অনিৰ্দিষ্ট আৰ্টিকেল (বাক্যৰ আৰম্ভণিত)', 'An': 'অনিৰ্দিষ্ট আৰ্টিকেল (স্বৰধ্বনিৰ আগত, বাক্যৰ আৰম্ভণিত)',
 'The': 'নিৰ্দিষ্ট আৰ্টিকেল (বাক্যৰ আৰম্ভণিত)', 'No article': 'কোনো আৰ্টিকেল নহয়',
 # prepositions
 'about': 'বিষয়ে', 'at': 'ত (স্থান বা সময়)', 'from': 'পৰা', 'in': 'ত (ভিতৰত)', 'of': 'ৰ',
 'on': 'ওপৰত', 'to': 'লৈ', 'with': 'সৈতে',
 # wh-words and indefinites
 'who': 'কোন (কৰ্তা)', 'whom': 'কাক (কৰ্ম)', 'whose': 'কাৰ', 'which': 'কোনটো (বস্তু)',
 'Who': 'কোন (কৰ্তা)', 'Whom': 'কাক (কৰ্ম)', 'Whose': 'কাৰ', 'Which': 'কোনটো (বস্তু)',
 'Somebody': 'কোনোবা এজনে', 'Someone': 'কোনোবা এজনে', 'Anybody': 'যিকোনো এজনে',
 'Anyone': 'যিকোনো এজনে', 'Everybody': 'সকলোৱে', 'Everyone': 'সকলোৱে', 'Nobody': 'কোনেও নহয়',
 'All': 'সকলো', 'Both': 'দুয়োটা', 'One of': 'এজন/এটা (বহুতৰ মাজৰ)',
 # modals written as words
 'May': 'পাৰো (অনুজ্ঞা)', 'Must': 'অবশ্যই', 'Should': 'উচিত', 'Would': 'হলহেঁতেন', 'Could': 'পাৰিছিলো',
 'can': 'পাৰো', 'could': 'পাৰিছিলো', 'may': 'পাৰো (অনুজ্ঞা)', 'might': 'হব পাৰে', 'must': 'অবশ্যই',
 'should': 'উচিত', 'would': 'হলহেঁতেন', 'had': 'আছিল (had better ৰ অংশ)',
 # one-word substitutions
 'Patriot': 'দেশপ্ৰেমী', 'Traitor': 'দেশদ্ৰোহী', 'Martyr': 'শহীদ', 'Refugee': 'শৰণাৰ্থী',
 'Optimist': 'আশাবাদী', 'Pessimist': 'নৈৰাশ্যবাদী', 'Polyglot': 'বহুভাষী', 'Orator': 'বক্তা',
 'Linguist': 'ভাষাবিদ', 'Interpreter': 'দোভাষী',
 'Illiterate': 'অশিক্ষিত (পঢ়িব-লিখিব নজনা)', 'Illegible': 'অপাঠ্য (হস্তাক্ষৰ)',
 'Illegal': 'অবৈধ', 'Ineligible': 'অযোগ্য', 'Innocent': 'নিৰ্দোষী', 'Ignorant': 'অজ্ঞ',
 'Omnipresent': 'সৰ্বব্যাপী', 'Omnipotent': 'সৰ্বশক্তিমান', 'Omniscient': 'সৰ্বজ্ঞ',
 'Omnivorous': 'সৰ্বভক্ষী', 'Atheist': 'নাস্তিক', 'Theist': 'আস্তিক',
 'Aviary': 'চৰাই ৰখা ঠাই', 'Apiary': 'মৌ-মাখি ৰখা ঠাই', 'Aquarium': 'মাছ ৰখা পাত্ৰ/ভৱন',
 'Arena': 'খেলপথাৰ/ৰঙ্গমঞ্চ',
 # gender
 'duchess': 'ডিউকৰ পত্নী বা মহিলা ডিউক', 'dukes': '“dukes” (বহুবচন, স্ত্ৰীলিঙ্গ নহয়)', 'dukeess': '“dukeess” (ভুল বানান)',
 'lady duke': '“lady duke” (ভুল গাঁথনি)',
 # vocabulary
 'courageous': 'সাহসী', 'coward': 'কাপুৰুষ', 'timid': 'লাজুকী', 'modern': 'আধুনিক',
 'commence': 'আৰম্ভ কৰা', 'departure': 'প্ৰস্থান', 'arrival': 'আগমন', 'entry': 'প্ৰৱেশ',
 'end': 'শেষ', 'past': 'অতীত', 'friend': 'বন্ধু (বহুবচনত friends)', 'senior': 'জ্যেষ্ঠ (senior to)',
 # sentence types
 'Assertive': 'বিবৃতিমূলক বাক্য', 'Imperative': 'আদেশমূলক বাক্য', 'Exclamatory': 'আবেগসূচক বাক্য',
 'Optative': 'প্ৰাৰ্থনাসূচক বাক্য',
 # idiom
 'To do the right thing exactly': 'ঠিক কামটো কৰা (হিট দ্য নেল অন দ্য হেড)',
 'To hurt someone': 'কাকোবা আঘাত কৰা', 'To make a mistake': 'ভুল কৰা',
 'To work with a hammer': 'হাতেৰে কাম কৰা',
 # conjunctions and correlatives
 'lest': 'নহ’ব যাতে (lest + should)', 'but also': 'কেৱল নহয় … কিন্তু …ও (not only … but also)',
 # reported speech and negatives
 'He requested me to help him.': 'তেওঁ মোক সহায় কৰিবলৈ অনুৰোধ কৰিলে।',
 'He asked that I help him.': 'তেওঁ মোক সহায় কৰিবলৈ ক’লে (ভুল গাঁথনি)।',
 'He said me to help him.': 'ভুল গাঁথনি (said ৰ পিছত to নালাগে)।',
 'He told me please help him.': 'ভুল গাঁথনি (please বাদ যায়)।',
 "He doesn't like tea.": 'তেওঁ চাহ ভাল নাপায়। (শুদ্ধ নঞৰ্থক)',
 "He don't like tea.": 'ভুল (একবচনত doesn’t)।',
 "He didn't likes tea.": 'ভুল (did ৰ পিছত মূল ক্ৰিয়া)।',
 'He not like tea.': 'ভুল (সহায়ক ক্ৰিয়া নাই)।',
 'He is': 'তেওঁ হয়/আছে (অসম্পূৰ্ণ বাক্য)',
 'a doctor': 'এজন চিকিৎসক',
}


def _degree_map():
    rows = {}
    for adj, (meaning, comp, sup, _e, _a) in D.ADJ.items():
        rows[adj] = meaning + ' (মূল ৰূপ)'
        rows[comp] = meaning + ' (তুলনামূলক ৰূপ)'
        rows[sup] = meaning + ' (সৰ্বোচ্চ ৰূপ)'
        if comp == 'more ' + adj:
            rows['more ' + adj] = meaning + ' (more ৰ সৈতে তুলনামূলক)'
        if sup == 'most ' + adj:
            rows['most ' + adj] = meaning + ' (most ৰ সৈতে সৰ্বোচ্চ)'
    for adj, (meaning, comp, sup) in EXTRA_DEG.items():
        rows.setdefault(adj, meaning + ' (মূল ৰূপ)')
        rows.setdefault(comp, meaning + ' (তুলনামূলক ৰূপ)')
        rows.setdefault(sup, meaning + ' (সৰ্বোচ্চ ৰূপ)')
    return rows


DEG = _degree_map()


def _verb_map():
    rows = {}
    for base, (meaning, third, past, pastp, ing) in VERB.items():
        rows.setdefault(base, meaning + ' (মূল ৰূপ)')
        rows[third] = meaning + ' (একবচন বৰ্তমান)'
        rows[past] = meaning + ' (অতীত ৰূপ)'
        rows.setdefault(pastp, meaning + ' (পূৰ্ণ কৃদন্ত)')
        rows[ing] = meaning + ' (বৰ্তমান কৃদন্ত)'
    return rows


VB = _verb_map()


def _wrong_degree(text):
    """'more fast' or 'popularest' -> say what is wrong, using the adjective's meaning when known."""
    m = re.fullmatch(r'(more|most)\s+(\w+)', text)
    if m:
        adj = m.group(2)
        meaning = D.ADJ.get(adj, (None,))[0] or EXTRA_DEG.get(adj, (None,))[0]
        if meaning:
            return meaning + ' (more/most ৰ অপপ্ৰয়োগ)'
        return None
    m = re.fullmatch(r'(\w+?)(er|est)', text)
    if m:
        stem = m.group(1)
        for cand in (stem, stem + 'e', stem + 'y', stem[:-1] if len(stem) > 3 and stem[-1] == stem[-2] else stem):
            meaning = D.ADJ.get(cand, (None,))[0] or EXTRA_DEG.get(cand, (None,))[0]
            if meaning:
                return meaning + ' (ভুল ৰূপ)'
    return None


def gloss(text):
    if text in MANUAL:
        return MANUAL[text]
    if text in PRON:
        m, role = PRON[text]
        return '%s (%s)' % (m, role)
    if text in AUX:
        m, role = AUX[text]
        return '%s (%s)' % (m, role)
    if text in A.OPT:
        return A.OPT[text]
    if text in B.OPT:
        return B.OPT[text]
    if text in DEG:
        return DEG[text]
    if text in VB:
        return VB[text]
    t = tag_gloss(text)
    if t:
        return t
    w = _wrong_degree(text)
    if w:
        return w
    ph = phrase_gloss(text)
    if ph:
        return ph
    return None


def main():
    qs = json.load(open('/tmp/b1163.json', encoding='utf8'))
    words = sorted({o['en'] for q in qs for o in q['options']})
    missing = [w for w in words if gloss(w) is None]
    print('distinct', len(words), 'missing', len(missing))
    for w in missing:
        print(' ', w)




def _verb_form(word):
    low = word.lower()
    for base, (meaning, third, past, pastp, ing) in VERB.items():
        if low == third:
            return base, 'third', meaning
        if low == past:
            return base, 'past', meaning
        if low == pastp:
            return base, 'pastp', meaning
        if low == ing:
            return base, 'ing', meaning
        if low == base:
            return base, 'base', meaning
    return None, None, None


def phrase_gloss(text):
    m = re.fullmatch(r'to (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(1))
        if b:
            return '%s (to + মূল ৰূপ)' % meaning
    m = re.fullmatch(r'(is|are|was|were) (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(2))
        if b and f == 'ing':
            return '%s (চলি থকা ক্ৰিয়া, %s)' % (meaning, m.group(1))
    m = re.fullmatch(r'(has|have|had) been (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(2))
        if b and f == 'ing':
            return '%s (সময় ধৰি চলি থকা, %s been)' % (meaning, m.group(1))
    m = re.fullmatch(r'(has|have|had) (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(2))
        if b and f in ('past', 'pastp'):
            return '%s (সম্পূৰ্ণ ৰূপ, %s)' % (meaning, m.group(1))
    m = re.fullmatch(r'(will|would) be (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(2))
        if b and f == 'ing':
            return '%s (ভৱিষ্যতে চলি থকা, %s be)' % (meaning, m.group(1))
    m = re.fullmatch(r'will have (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(1))
        if b and f in ('past', 'pastp'):
            return '%s (ভৱিষ্যতে সম্পূৰ্ণ হ’ব)' % meaning
    m = re.fullmatch(r'(will|would) (\w+)', text)
    if m:
        b, f, meaning = _verb_form(m.group(2))
        if b and f in ('base', 'past', 'pastp'):
            return '%s (ভৱিষ্যৎ, %s)' % (meaning, m.group(1))
    return None


if __name__ == '__main__':
    main()
