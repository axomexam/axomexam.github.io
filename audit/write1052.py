"""Batch 1052: Assamese options and explanations for the tenses bank."""
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = 'data/exams/assam-police-combo/general-english/grammar/tenses/question-001.json'
LABEL = [
 (r'^will have been (\w+ing)$', 'পূৰ্ণ ঘটমান ভৱিষ্যত'),
 (r'^will have (\w+)$', 'পূৰ্ণ ভৱিষ্যত'),
 (r'^will be (\w+ing)$', 'ঘটমান ভৱিষ্যত'),
 (r'^will (\w+)$', 'সাধাৰণ ভৱিষ্যত'),
 (r'^would have (\w+)$', 'শৰ্তসাপেক্ষ পূৰ্ণ'),
 (r'^would (\w+)$', 'শৰ্তসাপেক্ষ'),
 (r'^had been (\w+ing)$', 'পূৰ্ণ ঘটমান অতীত'),
 (r'^had (\w+)$', 'পূৰ্ণ অতীত'),
 (r'^has been (\w+ing)$', 'পূৰ্ণ ঘটমান বৰ্তমান'),
 (r'^have been (\w+ing)$', 'পূৰ্ণ ঘটমান বৰ্তমান'),
 (r'^has (\w+)$', 'পূৰ্ণ বৰ্তমান'),
 (r'^have (\w+)$', 'পূৰ্ণ বৰ্তমান'),
 (r'^is (\w+ing)$', 'ঘটমান বৰ্তমান'),
 (r'^am (\w+ing)$', 'ঘটমান বৰ্তমান'),
 (r'^are (\w+ing)$', 'ঘটমান বৰ্তমান'),
 (r'^was (\w+ing)$', 'ঘটমান অতীত'),
 (r'^were (\w+ing)$', 'ঘটমান অতীত'),
 (r'^is (\w+)$', 'বৰ্তমান কালৰ passive'),
 (r'^are (\w+)$', 'বৰ্তমান কালৰ passive'),
 (r'^was (\w+)$', 'অতীত কালৰ passive'),
 (r'^were (\w+)$', 'অতীত কালৰ passive'),
 (r'^can$', 'অনুমতি/সামৰ্থ্যৰ modal'),
 (r'^could$', 'অতীতৰ modal'),
]
CAT = {}
for r in range(0, 6):
    CAT[r] = 'pres_simple'
for r in range(6, 12):
    CAT[r] = 'pres_cont'
for r in range(12, 18):
    CAT[r] = 'pres_perf'
for r in range(18, 24):
    CAT[r] = 'pres_perf_cont'
for r in range(24, 30):
    CAT[r] = 'past_simple'
for r in range(30, 36):
    CAT[r] = 'past_cont'
for r in range(36, 42):
    CAT[r] = 'past_perf'
for r in range(42, 48):
    CAT[r] = 'past_perf_cont'
for r in range(48, 54):
    CAT[r] = 'fut_simple'
for r in range(54, 60):
    CAT[r] = 'fut_cont'
for r in range(60, 66):
    CAT[r] = 'fut_perf'
for r in range(66, 72):
    CAT[r] = 'fut_perf_cont'
for r in range(72, 78):
    CAT[r] = 'cond1'
for r in range(78, 84):
    CAT[r] = 'cond2'
for r in range(84, 90):
    CAT[r] = 'cond3'
for r in range(90, 96):
    CAT[r] = 'time_clause'
for r in range(96, 102):
    CAT[r] = 'stative'
for r in range(102, 108):
    CAT[r] = 'pass_pres'
for r in range(108, 114):
    CAT[r] = 'pass_past'
for r in range(114, 120):
    CAT[r] = 'backshift'
RULE = {
 'pres_simple': ('the time word shows a habit, and a habit in the present takes the simple present',
                 'সময়বোধক শব্দই অভ্যাস দেখুৱায়, বৰ্তমানৰ অভ্যাসত simple present লাগে'),
 'pres_cont': ('"now" or "at the moment" marks an action going on at this moment, which takes the present '
               'continuous',
               '"now" বা "at the moment" এ এই মুহূৰ্তত চলি থকা কাৰ্য দেখুৱায়, য\u2019ত present continuous লাগে'),
 'pres_perf': ('"already" or "before" links a finished action to the present, which takes the present perfect',
               '"already" বা "before" এ শেষ হোৱা কাৰ্যক বৰ্তমানৰ লগত জোৰে, য\u2019ত present perfect লাগে'),
 'pres_perf_cont': ('"since" or "for" with an action still going on takes the present perfect continuous',
                    '"since" বা "for" ৰ লগত চলি থকা কাৰ্যত present perfect continuous লাগে'),
 'past_simple': ('"yesterday" or "last week" fixes the action in finished past time, which takes the simple past',
                 '"yesterday" বা "last week" এ কাৰ্যক শেষ হোৱা অতীতত ৰাখে, য\u2019ত simple past লাগে'),
 'past_cont': ('a longer action running when another past action happened takes the past continuous',
               'আন এটা অতীত কাৰ্য ঘটোতে চলি থকা দীঘল কাৰ্যত past continuous লাগে'),
 'past_perf': ('"before" with two past actions puts the earlier one in the past perfect',
               '"before" ৰ সৈতে দুটা অতীত কাৰ্যৰ আগৰটো past perfect ত যায়'),
 'past_perf_cont': ('an action running for a period up to a past moment takes the past perfect continuous',
                    'অতীতৰ এটা সময়লৈকে চলি থকা কাৰ্যত past perfect continuous লাগে'),
 'fut_simple': ('a plain future time takes "will" with the base verb',
                'সাধাৰণ ভৱিষ্যত সময়ত "will" ৰ লগত base verb'),
 'fut_cont': ('an action that will be going on at a future moment takes the future continuous',
              'ভৱিষ্যতৰ এটা মুহূৰ্তত চলি থাকিব লগা কাৰ্যত future continuous লাগে'),
 'fut_perf': ('"by" plus a future time marks an action finished before then, which takes the future perfect',
              '"by" ৰ লগত ভৱিষ্যত সময়ে তেতিয়ালৈকে শেষ হোৱা কাৰ্য দেখুৱায়, য\u2019ত future perfect লাগে'),
 'fut_perf_cont': ('"by" plus "for" marks a duration running up to a future moment, which takes the future '
                   'perfect continuous',
                   '"by" ৰ লগত "for" এ ভৱিষ্যতৰ সময়লৈকে চলি থকা সময়সীমা দেখুৱায়, য\u2019ত future perfect '
                   'continuous লাগে'),
 'cond1': ('a real condition with "if" plus the present takes "will" in the main clause',
           '"if" ৰ লগত বৰ্তমান কাল থকা সম্ভৱ চৰ্তত মূল clause ত "will" লাগে'),
 'cond2': ('an unreal condition in the present takes "would" with the base verb',
           'বৰ্তমানৰ অবাস্তৱ চৰ্তত "would" ৰ লগত base verb'),
 'cond3': ('an unreal past condition takes "would have" with the past participle',
           'অতীতৰ অবাস্তৱ চৰ্তত "would have" ৰ লগত past participle'),
 'time_clause': ('after when, before, until or as soon as the future idea takes the present simple',
                 'when, before, until, as soon as ৰ পিছত ভৱিষ্যতৰ ভাৱত present simple লাগে'),
 'stative': ('a stative verb of feeling or possession is not used in the continuous, so the simple present stands',
             'অনুভূতি বা অধিকাৰৰ stative verb continuous ত নহয়, সেয়ে simple present'),
 'pass_pres': ('the subject receives the action and the time is present, so the present passive is needed',
               'কৰ্তা কাৰ্য গ্ৰহণ কৰে আৰু সময় বৰ্তমান, সেয়ে present passive লাগে'),
 'pass_past': ('the subject receives the action and the time is past, so the past passive is needed',
               'কৰ্তা কাৰ্য গ্ৰহণ কৰে আৰু সময় অতীত, সেয়ে past passive লাগে'),
 'backshift': ('the reporting verb is in the past, so the reported verb steps one tense back',
               'reporting verb অতীতত, সেয়ে reported verb এ এখোজ পিছলৈ যায়'),
}
TRAP = {
 'pres_simple': ('the base form drops the -s that a third-person singular needs, "went" changes the time and "is '
                 'going" would claim the action is happening now',
                 'base ৰূপত একবচনৰ -s নাথাকে, "went" এ সময় সলায় আৰু "is going" এ কাৰ্য এতিয়া চলি থকা বুজায়'),
 'pres_cont': ('the simple present would describe a habit rather than this moment, and the past and perfect forms '
               'move the time away',
               'simple present এ অভ্যাস বুজায়, আৰু অতীত বা perfect ৰূপে সময় আঁতৰাই নিয়ে'),
 'pres_perf': ('the simple past would cut the action off from the present, and the present forms would deny that '
               'it is finished',
               'simple past এ কাৰ্যক বৰ্তমানৰ পৰা কাটি দিয়ে, বৰ্তমানৰ ৰূপে শেষ হোৱা নুই কৰে'),
 'pres_perf_cont': ('the simple present would state a habit instead of a length of time, and the simple past '
                    'would end the action',
                    'simple present এ অভ্যাস কয়, simple past এ কাৰ্য শেষ কৰি দিয়ে'),
 'past_simple': ('the present forms move the action to now, and the perfect form would tie it to a present '
                 'moment the sentence does not give',
                 'বৰ্তমানৰ ৰূপে কাৰ্য এতিয়ালৈ নিয়ে, perfect ৰূপে বাক্যত নথকা বৰ্তমান মুহূৰ্তত বান্ধে'),
 'past_cont': ('the simple present would describe a habit, and the perfect forms would make the action earlier '
               'than the moment it was running at',
               'simple present এ অভ্যাস বুজায়, perfect ৰূপে কাৰ্যটো চলি থকা মুহূৰ্ততকৈ আগলৈ ঠেলি দিয়ে'),
 'past_perf': ('the simple past would put both actions on the same level, and the present perfect would tie the '
               'earlier one to now',
               'simple past এ দুয়ো কাৰ্যক একে স্তৰত ৰাখে, present perfect এ আগৰটো এতিয়াৰ লগত বান্ধে'),
 'past_perf_cont': ('the simple past would lose the length of time, and the present form would move the period '
                    'to now',
                    'simple past এ সময়সীমা হেৰুৱায়, বৰ্তমানৰ ৰূপে সময়সীমা এতিয়ালৈ নিয়ে'),
 'fut_simple': ('the past forms move the plan into finished time, and the continuous forms would need a moment '
                'to be in progress',
                'অতীত ৰূপে পৰিকল্পনা শেষ সময়লৈ নিয়ে, continuous ৰূপত চলি থকা মুহূৰ্ত লাগে'),
 'fut_cont': ('the simple future would state a fact rather than an action in progress at that moment',
              'simple future এ সেই মুহূৰ্তত চলি থকা কাৰ্য নহয়, মাত্ৰ তথ্য কয়'),
 'fut_perf': ('the simple future would leave the action unfinished at that deadline, which "by" forbids',
              'simple future এ সেই সময়সীমালৈ কাৰ্য অসম্পূৰ্ণ ৰাখে, যি "by" ৰ বিৰোধী'),
 'fut_perf_cont': ('"will work" would state a plan, not the length of time running up to that moment',
                   '"will work" এ পৰিকল্পনা কয়, সেই মুহূৰ্তলৈ চলি থকা সময়সীমা নহয়'),
 'cond1': ('"would" belongs to an unreal condition, "had stayed" to a past one and "stayed" to no condition at '
           'all',
           '"would" অবাস্তৱ চৰ্তৰ, "had stayed" অতীতৰ, "stayed" ৰ লগত চৰ্ত নাই'),
 'cond2': ('"will" would break the unreal condition, and the past forms would change the time',
           '"will" এ অবাস্তৱ চৰ্ত ভাঙে, অতীত ৰূপে সময় সলায়'),
 'cond3': ('the bare past would lose the unreal result, and the present forms would move the condition to now',
           'মাত্ৰ past এ অবাস্তৱ ফল হেৰুৱায়, বৰ্তমানৰ ৰূপে চৰ্ত এতিয়ালৈ নিয়ে'),
 'time_clause': ('"will" cannot follow when, before, until or as soon as in a future sentence, and the past '
                 'forms would change the time',
                 'ভৱিষ্যতৰ বাক্যত when/before/until/as soon as ৰ পিছত "will" নহয়, অতীত ৰূপে সময় সলায়'),
 'stative': ('"is knowing" and its like use a stative verb in the continuous, which English does not allow',
             '"is knowing" আদিয়ে stative verb continuous ত ব্যৱহাৰ কৰে, যি ইংৰাজীত নহয়'),
 'pass_pres': ('the active forms would make the subject do the action, which it does not',
               'active ৰূপে কৰ্তাক কাৰ্য কৰোঁতা কৰি দিয়ে, যি ইয়াত নহয়'),
 'pass_past': ('the active forms would make the subject the doer, and the present passive would change the time',
               'active ৰূপে কৰ্তাক কৰোঁতা কৰে, present passive এ সময় সলায়'),
 'backshift': ('the present forms keep the direct tense, which a past reporting verb forbids',
               'বৰ্তমানৰ ৰূপে direct ৰ tense ৰাখে, যি অতীত reporting verb ত নহয়'),
}


PAST = set('''accepted arrested arrived ate believed bought broke built called came caught cleaned completed
cooked did discovered drove finished got grew helped invited knew left lived made met owned passed planted played
preferred prepared rained reached returned saw spoke stayed stopped studied taught told understood visited waited
wanted went won wrote read had was were'''.split())
AUX = {'is', 'are', 'was', 'were', 'has', 'have', 'had', 'will', 'would', 'can', 'could'}


def label(form):
    for pat, name in LABEL:
        if re.match(pat, form):
            return name
    if form.endswith('ing'):
        return 'মাত্ৰ -ing ৰূপ, finite verb নহয়'
    if form == 'read':
        return 'read — বৰ্তমান আৰু অতীতত একে ৰূপ'
    if form in AUX:
        return 'সহায়ক verb'
    if form in PAST:
        return 'সাধাৰণ অতীত'
    if form.endswith('s') and form not in ('is', 'was', 'has'):
        return 'সাধাৰণ বৰ্তমান (একবচন কৰ্তা)'
    return 'সাধাৰণ বৰ্তমান (মূল ৰূপ)'


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        key = q['options'][q['correct']]['en']
        sent = re.search(r'"(.+)"', q['q']['en']).group(1)
        m = re.search(r'(every \w+|now|at the moment|already|before [a-z ]+|since [\w ]+|for [\w ]+|'
                      r'yesterday|last \w+|when [a-z ]+|until [a-z ]+|as soon as [a-z ]+|'
                      r'by [\w ]+|next \w+|tomorrow|at [\w. ]+|if [a-z ]+)', sent, re.I)
        clue = m.group(1).strip().rstrip('.') if m and '___' not in m.group(1) else None
        for o in q['options']:
            o['as'] = '%s — %s' % (o['en'], label(o['en']))
        rule_en, rule_as = RULE[CAT[i]]
        trap_en, trap_as = TRAP[CAT[i]]
        filled = sent.replace('___', key)
        q['explanation'] = {
            'en': ('In "%s" %s, and %s. So the blank takes "%s". %s. Check: "%s"'
                   % (sent, ('the phrase "%s" sets the time' % clue) if clue else
                      'no separate time word appears', rule_en, key,
                      trap_en[:1].upper() + trap_en[1:], filled)),
            'as': ('"%s" বাক্যটোত %s, আৰু %s. সেয়ে খালি ঠাইত "%s" লাগে. %s. পৰীক্ষা: "%s"'
                   % (sent, ('"%s" অংশই সময় নিৰ্ধাৰণ কৰে' % clue) if clue else 'আলাদা সময়বোধক শব্দ নাই',
                      rule_as, key, trap_as, filled)),
        }
    render.save(F, qs)
    print('done')


if __name__ == '__main__':
    main()
