"""Batch 1164: why each distractor fails, as a short Assamese tag added to the row's reported sentence."""

PAST_OF = {
 'is': 'was', 'am': 'was', 'are': 'were', 'does': 'did', 'do': 'did', 'has': 'had', 'have': 'had',
 'likes': 'liked', 'wants': 'wanted', 'needs': 'needed', 'sings': 'sang', 'runs': 'ran', 'rises': 'rose',
 'boils': 'boiled', 'revolves': 'revolved', 'make': 'made', 'shines': 'shone', 'fly': 'flew',
 'melts': 'melted', 'will': 'would', 'can': 'could', 'may': 'might', 'shall': 'would',
}

PRONOUN_PAIRS = [('I', 'he'), ('I', 'she'), ('my', 'his'), ('my', 'her'), ('me', 'him'), ('me', 'her')]


def tag(opt, key, row, group):
    if opt == key:
        return ''
    if opt.startswith(('He says that', 'She says that')):
        return 'ৰিপৰ্টিং ক্ৰিয়া “says” হৈ ৰ’ল'
    if 'said me' in opt:
        return 'said ৰ লগত me ভুল'
    if 'said if' in opt:
        return 'asked ৰ সলনি said, if ৰ সৈতে'
    if 'said whether' in opt:
        return 'asked ৰ সলনি said, whether ৰ সৈতে'
    if 'told me what' in opt or 'told me why' in opt or 'told me when' in opt or 'told me how' in opt:
        return 'asked ৰ সলনি told'
    if any(opt.startswith(x) for x in ('She said what', 'He said why', 'She said when', 'He said how')):
        return 'asked ৰ সলনি said'
    if 'She said that he was doing.' == opt:
        return 'asked লাগে, said নহয়'
    for wrong, right in PRONOUN_PAIRS:
        if wrong in opt.split() and right in key.split():
            return 'সৰ্বনাম সলনি কৰা নাই'
    if 'exclaimed if' in opt or 'exclaimed whether' in opt:
        return 'exclaimed ৰ লগত if ভুল'
    if 'asked that' in opt and group == 'question':
        if 'that how' in opt:
            return 'that + how ভুল'
        return 'that ভুল, if বা প্ৰশ্নশব্দ লাগে'
    if group == 'exclamation' and opt.startswith(('He said that', 'She said that')):
        return 'exclaimed লাগে, said নহয়'
    if group == 'optative' and opt.startswith(('He said that', 'She said that')):
        return 'wished লাগে, said নহয়'
    if group == 'optative' and opt.startswith(('He exclaimed that', 'She exclaimed that')):
        return 'wished লাগে, exclaimed নহয়'
    if group == 'imperative' and ('that close' in opt or 'that open' in opt or 'that sit' in opt
                                  or 'that stand' in opt or 'that bring' in opt or 'that write' in opt
                                  or 'that wait' in opt or 'that come' in opt or 'not that' in opt):
        return 'that ৰ পিছত মূল ক্ৰিয়া ভুল'
    if group == 'imperative' and 'requested me' in opt:
        return 'আদেশ দিয়া হৈছে, অনুৰোধ নহয়'
    if group == 'imperative' and 'said me to' in opt:
        return 'ordered/told লাগে, said me নহয়'
    if group == 'universal' and 'said whether' in opt:
        return 'whether ভুল'
    if group == 'universal' and 'said if' in opt:
        return 'if ভুল'
    if group == 'universal':
        return 'সত্যই সদায় বৰ্তমান, কাল সৰকাব নালাগে'
    if ' if ' in opt:
        return 'if ৰ অপপ্ৰয়োগ'
    if ' whether ' in opt:
        return 'whether ৰ অপপ্ৰয়োগ'
    if 'very' in key and 'very' not in opt:
        return 'very নাই'
    if 'may' in opt.split() and 'might' in key.split():
        return 'may → might নহয়'
    for pres, past in PAST_OF.items():
        if pres in opt.split() and past in key.split():
            return 'কাল সৰকা নাই'
    return 'গাঁথনি ভুল'
