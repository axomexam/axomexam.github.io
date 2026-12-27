"""Batch 1110: write the 65 narration explanations from the per-row change and its Assamese rendering."""
import importlib.util
import json
import sys

sys.path.insert(0, 'audit')
import render  # noqa: E402
import verify1110  # noqa: E402

F = verify1110.F
spec = importlib.util.spec_from_file_location('d', 'audit/pp1110/facts.py')
mod = importlib.util.module_from_spec(spec)
spec.loader.exec_module(mod)
FACTS = mod.FACTS

WHY_EN = {
    'reporting:says': "switch the reporting verb to the present 'says'",
    'reporting:said+object': "use 'said' where the verb needs 'told' or 'asked' plus the person",
    'question:asked to': "write 'asked to me' instead of 'asked me'",
    'time:': "keep the speaker's own time word",
    'person:I': "keep the speaker's 'I' in the reported clause",
    'person:me': "keep the speaker's 'me' in the reported clause",
    'person:my': "keep the speaker's 'my' in the reported clause",
    'person:you': "keep the listener's 'you' in the reported clause",
    'person:your': "keep the listener's 'your' in the reported clause",
    'modal:will': "leave 'will' unshifted",
    'modal:shall': "leave 'shall' unshifted",
    'modal:can': "leave 'can' unshifted",
    'modal:may': "leave 'may' unshifted",
    'modal:need': "leave 'need not' unshifted",
    'modal:must': "leave 'must' without 'had to'",
    'form:participle after modal': "put a past form after the modal",
    'tense:past perfect lost': "drop the past perfect the speaker used",
    'tense:present auxiliary kept': 'keep a present auxiliary after a past reporting verb',
    'tense:universal truth changed': 'shift a universal truth into the past',
    'tense:continuous not shifted': 'leave the continuous form unshifted',
    'question:no asked': "keep a reporting verb that is not 'asked'",
    'question:that': "join a question with 'that'",
    'question:no linker': 'drop the linking if or question word',
    'question:inverted order': 'keep the question order of subject and verb',
    'question:inverted after asked': 'keep the question order after asked',
    'exclamation:verb': 'use a reporting verb that is not an exclamation',
    'exclamation:words kept': "keep the exclamatory 'what a' or 'how'",
    'exclamation:wrong feeling': 'name the wrong feeling',
    'suggestion:no suggested': "report a suggestion without 'suggested'",
    'permission:no asked': "report a request for permission without 'asked'",
    'permission:that': "join a request for permission with 'that'",
    'permission:no to': 'leave out the to-infinitive',
    'imperative:no order verb': 'use a reporting verb that does not match the command',
    'imperative:that': "join a command with 'that'",
    'imperative:no to': 'leave out the to-infinitive',
    'imperative:negative kept': "keep the imperative 'do not'",
    'imperative:to not': "write 'to not' instead of 'not to'",
    'imperative:order for a request': 'order where the speaker asked',
    'imperative:request for an order': 'request where the speaker ordered',
    'advice:no advised': "report advice without 'advised'",
    'advice:that': "join advice with 'that'",
    'advice:no to': 'leave out the to-infinitive',
}
WHY_AS = {
    'reporting:says': "reporting verb 'says' লৈ সলনি কৰে",
    'reporting:said+object': "'said' ৰ লগত ব্যক্তি নিদিয়াকৈ ৰাখে",
    'question:asked to': "'asked me' ৰ ঠাইত 'asked to me' লিখে",
    'time:': 'বক্তাৰ নিজৰ কাল-শব্দ ৰাখি দিয়ে',
    'person:I': "বক্তাৰ 'I' reported খণ্ডত ৰাখে",
    'person:me': "বক্তাৰ 'me' ৰাখে",
    'person:my': "বক্তাৰ 'my' ৰাখে",
    'person:you': "শ্ৰোতাৰ 'you' ৰাখে",
    'person:your': "শ্ৰোতাৰ 'your' ৰাখে",
    'modal:will': "'will' পিছলৈ নিনিয়ে",
    'modal:shall': "'shall' পিছলৈ নিনিয়ে",
    'modal:can': "'can' পিছলৈ নিনিয়ে",
    'modal:may': "'may' পিছলৈ নিনিয়ে",
    'modal:need': "'need not' পিছলৈ নিনিয়ে",
    'modal:must': "'must' ক 'had to' নকৰে",
    'form:participle after modal': 'modal ৰ পিছত past ৰূপ দিয়ে',
    'tense:past perfect lost': 'বক্তাৰ past perfect বাদ দিয়ে',
    'tense:present auxiliary kept': 'অতীত reporting verb ৰ পিছতো present সহায়ক ৰাখে',
    'tense:universal truth changed': 'সাৰ্বজনীন সত্যক অতীতলৈ নিয়ে',
    'tense:continuous not shifted': 'continuous ৰূপ পিছলৈ নিনিয়ে',
    'question:no asked': "'asked' নহয় অন্য ক্ৰিয়া ৰাখে",
    'question:that': "প্ৰশ্নক 'that' ৰে যোগ কৰে",
    'question:no linker': 'if বা প্ৰশ্ন-শব্দ এৰি দিয়ে',
    'question:inverted order': 'কৰ্তা-ক্ৰিয়াৰ প্ৰশ্ন ক্ৰম ৰাখে',
    'question:inverted after asked': "'asked' ৰ পিছতো প্ৰশ্ন ক্ৰম ৰাখে",
    'exclamation:verb': 'আশ্চৰ্যসূচক ক্ৰিয়া নহয় অন্য ক্ৰিয়া লয়',
    'exclamation:words kept': "'what a' বা 'how' ৰাখি দিয়ে",
    'exclamation:wrong feeling': 'ভুল ভাৱ (আনন্দ/দুখ) কয়',
    'suggestion:no suggested': "প্ৰস্তাৱত 'suggested' নিদিয়ে",
    'permission:no asked': "অনুমতিৰ অনুৰোধত 'asked' নিদিয়ে",
    'permission:that': "অনুমতিৰ অনুৰোধত 'that' যোগ কৰে",
    'permission:no to': 'to-infinitive এৰি দিয়ে',
    'imperative:no order verb': 'আদেশৰ লগত নিমিলা ক্ৰিয়া লয়',
    'imperative:that': "আদেশত 'that' যোগ কৰে",
    'imperative:no to': 'to-infinitive এৰি দিয়ে',
    'imperative:negative kept': "imperative 'do not' ৰাখে",
    'imperative:to not': "'not to' ৰ ঠাইত 'to not' লিখে",
    'imperative:order for a request': 'অনুৰোধত আদেশৰ ক্ৰিয়া লয়',
    'imperative:request for an order': 'আদেশত অনুৰোধৰ ক্ৰিয়া লয়',
    'advice:no advised': "উপদেশত 'advised' নিদিয়ে",
    'advice:that': "উপদেশত 'that' যোগ কৰে",
    'advice:no to': 'to-infinitive এৰি দিয়ে',
}


def why(code):
    if code.startswith('time:'):
        return "keep the speaker's own '%s'" % code.split(':', 1)[1], 'বক্তাৰ নিজৰ কাল-শব্দ "%s" ৰাখি দিয়ে' % code.split(':', 1)[1]
    return WHY_EN.get(code, 'break the reported form'), WHY_AS.get(code, 'reported ৰূপ ভাঙে')


def main():
    qs = json.load(open(F, encoding='utf8'))
    for i, q in enumerate(qs):
        f = FACTS[i]
        stem = q['q']['en']
        rend = list(f['as'])
        for a in set(rend):
            if rend.count(a) > 1:
                for j, val in enumerate(rend):
                    if val == a:
                        rend[j] = '%s (%s)' % (val, q['options'][j]['en'])
        for j, o in enumerate(q['options']):
            o['as'] = rend[j]
        key_en = q['options'][q['correct']]['en']
        key_as = rend[q['correct']]
        codes = [c for j, o in enumerate(q['options']) if j != q['correct']
                 for c in verify1110.fails(verify1110.direct(q), o['en'])[:1]]
        other = next(o['en'] for j, o in enumerate(q['options']) if j != q['correct']
                     and verify1110.fails(verify1110.direct(q), o['en']))
        code = verify1110.fails(verify1110.direct(q), other)[0]
        w_en, w_as = why(code)
        en = ('%s. Reading %r would not work here: that rendering would %s, which the move to reported speech forbids. '
              'Check: %r.' % (f['rule_en'].rstrip('.'), other, w_en, key_en))
        as_ = ('%s। %r বাছনি কৰিলে হ’ব নোৱাৰে: সেই ৰূপে %s, যিটো reported speech লৈ যাওঁতে চলিব নহয়। পৰীক্ষা: %r।'
               % (f['rule_as'].rstrip('।'), other, w_as, key_as))
        q['explanation'] = {'en': en, 'as': as_}
    render.save(F, qs)
    print('rows', len(qs))


if __name__ == '__main__':
    main()
