"""Batch 1167: the tag rule or the modal rule each row turns on."""

NEGATIVE_MARKERS = ('not', "n't", 'never', 'hardly', 'seldom', 'rarely', 'nobody', 'nothing', 'no ')

SPECIAL_TAG = {
 'shall we': ('“Let’s” makes a suggestion, and the tag for a suggestion is always “shall we”.',
              '“Let’s” ৰে দিয়া প্ৰস্তাৱৰ টেগ সদায় “shall we”।'),
 'will you': ('An imperative takes the tag “will you”, positive or negative.',
              'আদেশমূলক বাক্যৰ টেগ “will you”, হঁ-ধৰ্মী হওক বা নঞৰ্থক।'),
 "aren't I": ('With “I am” the tag is “aren’t I”, never “am not I”.',
              '“I am” ৰ টেগ “aren’t I”, “am not I” নহয়।'),
}

MODAL = {
 'must': ('Obligation takes “must”, and a strong deduction about the present also takes “must”.',
          'বাধ্যবাধকতা বা নিশ্চিত অনুমানত “must” লাগে।'),
 'must_past': ('A strong deduction about the past takes “must have + past participle”.',
               'অতীতৰ নিশ্চিত অনুমানত “must have + পূৰ্ণ কৃদন্ত” লাগে।'),
 'should': ('Duty or advice takes “should”.', 'কৰ্তব্য বা পৰামৰ্শত “should” লাগে।'),
 'should_past': ('An unfulfilled duty about the past takes “should have + past participle”.',
                 'অতীতৰ অপূৰ্ণ কৰ্তব্যত “should have + পূৰ্ণ কৃদন্ত” লাগে।'),
 'ought': ('Moral duty takes “ought to”, and the blank before “to” takes only “ought”.',
           'নৈতিক কৰ্তব্যত “ought to” লাগে, “to” ৰ আগৰ খালী ঠাইত কেৱল “ought”।'),
 'may': ('Permission, or a real possibility, takes “may”.', 'অনুমতি বা সম্ভাৱনাত “may” লাগে।'),
 'may_past': ('A possibility about the past takes “may have + past participle”.',
              'অতীতৰ সম্ভাৱনাত “may have + পূৰ্ণ কৃদন্ত” লাগে।'),
 'might': ('A weak or doubtful possibility takes “might”.', 'ক্ষীণ বা সন্দেহজনক সম্ভাৱনাত “might” লাগে।'),
 'might_past': ('A weak possibility about the past takes “might have + past participle”.',
                'অতীতৰ ক্ষীণ সম্ভাৱনাত “might have + পূৰ্ণ কৃদন্ত” লাগে।'),
 'can': ('Ability, or a request, takes “can”.', 'সামৰ্থ্য বা অনুৰোধত “can” লাগে।'),
 'could': ('Past ability takes “could”, and a polite request also takes “could”.',
           'অতীতৰ সামৰ্থ্য বা বিনয়ী অনুৰোধত “could” লাগে।'),
 'could_past': ('A past possibility takes “could have + past participle”.',
                'অতীতৰ সম্ভাৱনাত “could have + পূৰ্ণ কৃদন্ত” লাগে।'),
 'would': ('“Would rather” states a preference, and “Would you…” makes a polite request.',
           '“would rather” ৰে পছন্দ আৰু “Would you…” ৰে বিনয়ী অনুৰোধ হয়।'),
 'had': ('The fixed pair for advice is “had better”.', 'পৰামৰ্শৰ স্থিৰ যোৰ “had better”।'),
 'need': ('“Need not” states that there is no necessity.', '“need not” ৰে প্ৰয়োজন নাই বুলি কোৱা হয়।'),
 'dare': ('“Dare not” states a lack of courage.', '“dare not” ৰে সাহ নাই বুলি কোৱা হয়।'),
 'shall': ('A suggestion with “Shall we / Shall I” takes “shall”.',
           '“Shall we / Shall I” ৰ প্ৰস্তাৱত “shall” লাগে।'),
}


def is_negative(sentence):
    low = sentence.lower()
    return any(m in low for m in NEGATIVE_MARKERS)


def tag_rule(sentence, key):
    if key in SPECIAL_TAG:
        return SPECIAL_TAG[key]
    low = sentence.lower()
    words = key.replace('?', '').split()
    aux, pron = words[0], words[-1]
    if 'there is' in low or 'there was' in low or 'there are' in low or 'there were' in low:
        body = ('“There” stays as the subject of the tag, so the tag is “%s”.' % key,
                'টেগত “there” কৰ্তা হৈয়ে থাকে, সেয়ে টেগ “%s”।' % key)
    elif 'used to' in low:
        body = ('“Used to” is past, so the tag uses “did”.', '“used to” অতীত, সেয়ে টেগত “did”।')
    elif 'had better' in low:
        body = ('“Had better” carries “had”, so the tag uses “had”.', '“had better” ৰ “had” টেগত যায়।')
    elif 'need not' in low or 'need not' in key:
        body = ('“Need not” makes the sentence negative, so the positive tag is “need he/she”.',
                '“need not” নঞৰ্থক, সেয়ে হঁ-ধৰ্মী টেগ “need …”।')
    elif 'dare not' in low:
        body = ('“Dare not” makes the sentence negative, so the positive tag is “dare …”.',
                '“dare not” নঞৰ্থক, সেয়ে হঁ-ধৰ্মী টেগ “dare …”।')
    elif 'nobody' in low or 'nothing' in low or 'never' in low or 'hardly' in low or 'seldom' in low or 'rarely' in low:
        body = ('The words nobody, nothing, never, hardly, seldom and rarely make the sentence negative, so the tag is positive.',
                'nobody, nothing, never, hardly, seldom, rarely ৰে বাক্য নঞৰ্থক হয়, সেয়ে টেগ হঁ-ধৰ্মী।')
    elif 'everyone' in low or 'someone' in low or 'everybody' in low or 'somebody' in low:
        body = ('Everyone and someone stand for people, so the tag takes “they”.',
                'everyone, someone ৰে মানুহ বুজায়, সেয়ে টেগত “they”।')
    elif is_negative(sentence):
        body = ('The statement is negative, so the tag is positive and repeats the auxiliary “%s”.' % aux,
                'বাক্য নঞৰ্থক, সেয়ে টেগ হঁ-ধৰ্মী আৰু সহায়ক ক্ৰিয়া “%s” পুনৰায় লয়।' % aux)
    else:
        body = ('The statement is positive, so the tag is negative and repeats the auxiliary “%s”.' % aux,
                'বাক্য হঁ-ধৰ্মী, সেয়ে টেগ নঞৰ্থক আৰু সহায়ক ক্ৰিয়া “%s” পুনৰায় লয়।' % aux)
    return body


def modal_rule(sentence, key):
    low_key = key.lower()
    past = ' have ' in sentence or sentence.rstrip().endswith('have')
    if low_key == 'must' and past:
        return MODAL['must_past']
    if low_key == 'should' and past:
        return MODAL['should_past']
    if low_key == 'ought' or low_key == 'ought to':
        return MODAL['ought']
    if low_key == 'may' and past:
        return MODAL['may_past']
    if low_key == 'might' and past:
        return MODAL['might_past']
    if low_key == 'could' and past:
        return MODAL['could_past']
    return MODAL.get(low_key)


def rule(i, sentence, key):
    if i <= 82:
        return tag_rule(sentence, key)
    return modal_rule(sentence, key)
