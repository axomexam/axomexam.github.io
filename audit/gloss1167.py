"""Batch 1167: the Assamese of every modal and of every question tag that appears as an option."""

MODAL = {
 'must': 'অবশ্যই (বাধ্যতামূলক)', 'should': 'উচিত (কৰ্তব্য)', 'ought to': 'উচিত (নৈতিক কৰ্তব্য)',
 'ought': 'উচিত (ought to ৰ ought)', 'may': 'পাৰে (অনুমতি বা সম্ভাৱনা)',
 'might': 'হ’ব পাৰে (ক্ষীণ সম্ভাৱনা)', 'can': 'পাৰা (সামৰ্থ্য)', 'could': 'পাৰিছিল (অতীতৰ সামৰ্থ্য)',
 'would': 'হ’ব / কামনা (would rather, would you)', 'will': 'হ’ব (ভৱিষ্যৎ)', 'shall': 'হ’ব (প্ৰস্তাৱ)',
 'had': 'had (কেৱল had better ৰ লগত)', 'need': 'প্ৰয়োজন (need not)', 'dare': 'সাহ কৰা (dare not)',
}

AUX = {'am': 'am', 'is': 'is', 'are': 'are', 'was': 'was', 'were': 'were', 'has': 'has', 'have': 'have', 'had': 'had',
       'do': 'do', 'does': 'does', 'did': 'did', 'will': 'will', 'would': 'would', 'can': 'can',
       'could': 'could', 'must': 'must', 'should': 'should', 'ought': 'ought to', 'need': 'need',
       'dare': 'dare', 'shall': 'shall'}

PRON = {'i': 'মই', 'we': 'আমি', 'you': 'তুমি', 'he': 'তেওঁ', 'she': 'তাই', 'it': 'ই', 'they': 'তেওঁলোক',
        'there': 'তাত'}


def tag_gloss(text):
    words = text.replace('?', '').split()
    if len(words) != 2:
        return None
    aux, pron = words[0].lower(), words[1].lower()
    negative = "'" in words[0] or words[0].endswith('not')
    hard = {"won't": 'will', "can't": 'can', "shan't": 'shall', "ain't": 'am', "aren't": 'are', "isn't": 'is',
            "wasn't": 'was', "weren't": 'were', "hasn't": 'has', "haven't": 'have', "hadn't": 'had',
            "don't": 'do', "doesn't": 'does', "didn't": 'did', "wouldn't": 'would', "couldn't": 'could',
            "mustn't": 'must', "shouldn't": 'should', "oughtn't": 'ought', "needn't": 'need', "daren't": 'dare'}
    if aux in hard:
        base = hard[aux]
    else:
        base = aux.replace("n't", '').replace('not', '').strip()
    if base.endswith("'") or not base:
        base = {'isn': 'is', 'aren': 'are', 'wasn': 'was', 'weren': 'were', 'hasn': 'has', 'haven': 'have',
                'hadn': 'had', 'don': 'do', 'doesn': 'does', 'didn': 'did', 'won': 'will', "wouldn": 'would',
                'can': 'can', 'couldn': 'could', 'mustn': 'must', 'shouldn': 'should', 'oughtn': 'ought',
                'needn': 'need', 'daren': 'dare'}.get(aux.rstrip("'"), aux.rstrip("'"))
    if base not in AUX or pron not in PRON:
        return None
    head = 'নঞৰ্থক টেগ' if negative else 'হঁ-ধৰ্মী টেগ'
    return '%s: %s + %s' % (head, AUX[base], PRON[pron])


def gloss(text):
    low = text.lower()
    if low in MODAL:
        return MODAL[low]
    return tag_gloss(text)
