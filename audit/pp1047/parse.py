"""Parse the 120 voice rows into (object, agent, verb, rail, tail)."""
import json
import re
import sys

sys.path.insert(0, 'audit')
sys.path.insert(0, 'audit/pp1047')
from data import AGENT, OBJ, VERB

F = ('data/exams/assam-police-combo/general-english/grammar/active-passive-voice/'
     'question-001.json')
PP = {v[0]: k for k, v in VERB.items()}


def parse(i, q):
    key = q['options'][q['correct']]['en']
    stem = q['q']['en']
    act = re.search(r'"(.+)"', stem).group(1)
    rail = 'stmt'
    if 'Choose the active voice' in stem:
        rail = 'active'
    elif act.startswith('Do not '):
        rail = 'imp_neg'
    elif re.match(r'^(Close|Open|Clean|Write|Post|Turn off)\b', act):
        rail = 'imp_pos'
    elif act.startswith(('Who ', 'What ', 'Where ', 'When ', 'Why ', 'How ')):
        rail = 'wh'
    elif act.endswith('?'):
        rail = 'ynq'
    elif re.search(r'(remember|likes|avoids|enjoy|do not like|hates) ', act):
        rail = 'gerund'
    elif re.search(r'^\w+.*\b(expect|believe|ask|asks|asked|told|advise|advised)\b', act):
        rail = 'inf'
    elif re.search(r'(say|says|believe|report|think|know) that ', act):
        rail = 'report'
    obj = agent = verb = tail = None
    m = re.search(r' by ([a-z ]+?)( here| in (\w+)|\.|\?|$)', key)
    if m:
        agent = m.group(1).strip()
        tail = (m.group(2) or '').strip()
    m2 = re.search(r'\b(' + '|'.join(sorted(PP, key=len, reverse=True)) + r')\b', key)
    if m2:
        verb = PP[m2.group(1)]
    head = key[m.start():] if m else key
    core = key[:key.find(' by ')] if ' by ' in key else key
    objs = sorted(OBJ, key=len, reverse=True)
    for o in objs:
        if core.lower().startswith(o.lower() + ' ') or core.lower().endswith(' ' + o.lower()) or \
                re.search(r'\b' + re.escape(o) + r'\b', core, re.I):
            obj = o
            break
    return {'i': i, 'rail': rail, 'obj': obj, 'agent': agent, 'verb': verb, 'tail': tail, 'key': key}


def main():
    qs = json.load(open(F, encoding='utf8'))
    bad = []
    for i, q in enumerate(qs):
        r = parse(i, q)
        if not (r['obj'] and r['verb']) or (r['agent'] and r['agent'] not in AGENT) \
                or (r['obj'] and r['obj'] not in OBJ):
            bad.append(r)
    print('rows', len(qs), 'incomplete', len(bad))
    for r in bad:
        print(r)


if __name__ == '__main__':
    main()
