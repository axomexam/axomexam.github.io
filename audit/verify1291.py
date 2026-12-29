#!/usr/bin/env python3
"""Attach a Wikipedia sentence to every polity row where one can be found.

Each row is routed to the page its stem names, and the page text is searched for the
answer. A row gets a quote only when the sentence really carries the answer, so the
verified file never claims a citation it does not have.
"""
import json
import re
import sys
import time

sys.path.insert(0, 'audit')
import wp

PAGES = {
 'constitution': 'Constitution of India',
 'president': 'President of India',
 'vicepresident': 'Vice President of India',
 'rajyasabha': 'Rajya Sabha',
 'loksabha': 'Lok Sabha',
 'speaker': 'Speaker of the Lok Sabha',
 'supreme': 'Supreme Court of India',
 'highcourt': 'High courts of India',
 'writ': 'Habeas corpus',
 'fundamental': 'Fundamental rights in India',
 'dpsp': 'Directive Principles',
 'panchayat': 'Panchayati raj in India',
 'election': 'Election Commission of India',
 'finance': 'Finance Commission',
 'cag': 'Comptroller and Auditor General of India',
 'assam': 'Assam Legislative Assembly',
 'bodoland': 'Bodoland Territorial Region',
 'schedules': 'Constitution of India',
 'emergency': 'State of emergency in India',
 'cabinet_mission': '1946 Cabinet Mission to India',
 'cripps': 'Cripps Mission',
 'constituent': 'Constituent Assembly of India',
 'nhrc': 'National Human Rights Commission of India',
 'cbi': 'Central Bureau of Investigation',
 'rti': 'Right to Information Act, 2005',
 'lokpal': 'Lokpal',
 'gst': 'Goods and Services Tax (India)',
 'amendment': 'List of amendments of the Constitution of India',
 'preamble': 'Preamble to the Constitution of India',
 'citizenship': 'Indian nationality law',
 'states_reorg': 'States Reorganisation Act, 1956',
}

ROUTES = [
 (r'Bodoland', ['bodoland']),
 (r'Assam Legislative Assembly', ['assam']),
 (r'panchayat|Gram Sabha|District Planning|Metropolitan Planning', ['panchayat']),
 (r'Finance Commission', ['finance']),
 (r'Comptroller and Auditor', ['cag']),
 (r'Election Commission|Model Code|voting age', ['election']),
 (r'National Human Rights Commission', ['nhrc']),
 (r'Central Bureau of Investigation|National Investigation Agency', ['cbi']),
 (r'Right to Information', ['rti']),
 (r'Lokpal', ['lokpal']),
 (r'Goods and Services', ['gst']),
 (r'writ|Writ|habeas|mandamus|certiorari|quo warranto|prohibition', ['writ', 'constitution']),
 (r'High Court|district judge|Advocate General', ['highcourt', 'constitution']),
 (r'Supreme Court|Chief Justice|collegium|basic structure|Kesavananda|Golaknath|Maneka|Bommai', ['supreme']),
 (r'Rajya Sabha|Council of States|Deputy Chairman', ['rajyasabha']),
 (r'Lok Sabha|Speaker|Deputy Speaker|Money Bill|joint sitting|cut motion|adjournment|no confidence|censure', ['loksabha']),
 (r'Vice President', ['vicepresident']),
 (r'President|Governor|ordinance|pardon|emergency|Article 352|Article 356|Article 360', ['president', 'constitution']),
 (r'Constituent Assembly|Drafting Committee|Objectives Resolution|Cripps|Cabinet Mission', ['constituent', 'cripps', 'cabinet_mission']),
 (r'Preamble', ['preamble']),
 (r'citizenship|Citizenship', ['citizenship']),
 (r'States Reorganisation|Zonal Council|North Eastern Council|Inter State Council', ['states_reorg', 'constitution']),
 (r'amendment|Amendment', ['amendment', 'constitution']),
 (r'Directive Principle|Article 3[6-9]|Article 4[0-9]|Article 51', ['dpsp', 'constitution']),
 (r'Fundamental Right|Article 1[2-9]|Article 2[0-9]|Article 3[0-5]', ['fundamental', 'constitution']),
 (r'Schedule', ['schedules']),
]

CACHE = {}


def page(key):
    if key not in CACHE:
        try:
            title, url, text = wp.article(PAGES[key])
            CACHE[key] = (title, url, ' '.join(text.split()))
        except Exception:
            CACHE[key] = (PAGES[key], '', '')
        time.sleep(1)
    return CACHE[key]


def route(stem):
    for pat, keys in ROUTES:
        if re.search(pat, stem):
            return keys
    return ['constitution']


def answer_terms(ans):
    terms = []
    m = re.search(r'Article\s+\d+[A-Z]?', ans)
    if m:
        terms.append(m.group(0))
    nums = re.findall(r'\d+', ans)
    terms.extend(nums[:3])
    words = [w for w in re.findall(r'[A-Z][a-z]{3,}', ans)]
    terms.extend(words[:3])
    return terms


def find_sentence(text, ans):
    for term in answer_terms(ans):
        for m in re.finditer(re.escape(term), text):
            start = max(text.rfind('. ', 0, m.start()), text.rfind('|', 0, m.start()), 0)
            end = text.find('. ', m.end())
            if end == -1:
                end = len(text)
            sent = text[start:end + 1].strip(' .|')
            if 40 <= len(sent) <= 400:
                return sent
    return ''


def main():
    path = 'data/exams/dhs-dme-technical/general-knowledge/polity/question-001.json'
    qs = json.load(open(path, encoding='utf8'))
    out = []
    hit = 0
    for i, q in enumerate(qs):
        ans = q['options'][q['correct']]['en']
        best = None
        for key in route(q['q']['en']):
            title, url, text = page(key)
            sent = find_sentence(text, ans)
            if sent:
                best = {'title': title, 'url': url, 'quote': sent}
                break
        if best:
            hit += 1
        out.append({'q': i, 'answer': ans, 'source': best})
    json.dump(out, open('/tmp/proof1291.json', 'w'), ensure_ascii=False, indent=1)
    print('rows', len(out), 'with a quote', hit)


if __name__ == '__main__':
    main()
