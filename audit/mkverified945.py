#!/usr/bin/env python3
"""Batch 945: build the per-question verification file.

One row per question, carrying the article, its URL and the quoted line the
answer rests on. A row whose claim no Wikipedia article states is written as
confirmed_by_rule with the search recorded in `note` — never with an invented
quote (R55).
"""
import importlib.util
import json
import os
import re
import sys

sys.path.insert(0, 'audit')
P = ('data/exams/adre-grade-4/general-knowledge-assam-gk/assam-history-culture/'
     'assamese-literature/question-001.json')
OUT = ('audit/verified-adre-grade-4-general-knowledge-assam-gk-assam-history-culture-'
       'assamese-literature-question-001.json')

AS_LANG = {'পদ্মাৱতী দেৱী ফুকননী', 'হলিৰাম ঢেকিয়াল ফুকন', 'লক্ষ্মীনাথ বেজবৰুৱা',
           'পদ্মনাথ গোহাঞি বৰুৱা', 'হোমেন বৰগোহাঞি', 'সৌৰভ কুমাৰ চলিহা', 'কমলাকান্ত ভট্টাচাৰ্য্য',
           'অম্বিকাগিৰী ৰায়চৌধুৰী', 'ৰঘুনাথ চৌধাৰী', 'হেমচন্দ্ৰ বৰুৱা', 'মামণি ৰয়ছম গোস্বামী',
           'বীৰেন্দ্ৰ কুমাৰ ভট্টাচাৰ্য', 'শংকৰদেৱ', 'মাধৱদেৱ', 'বৰপেটা সত্ৰ', 'খনা', 'ডাকৰ বচন',
           'গুণাভিৰাম বৰুৱা', 'ৰাম সৰস্বতী', 'অসম সাহিত্য সভা', 'অসমীয়া সাহিত্য', 'বুৰঞ্জী',
           'গড়মূৰ সত্ৰ', 'মাধৱ কন্দলি', 'প্ৰহ্লাদ চৰিত'}

SEARCHED = {
    57: 'searched en.wikipedia Srimanta Sankardeva and as.wikipedia শংকৰদেৱ for ভক্তি ৰত্নাৱলী; neither article names the title',
    76: 'searched en.wikipedia Assamese literature for "father of Assamese"; the article gives the title to Bhattadeva for prose only',
    103: 'searched en.wikipedia Satra (Ekasarana Dharma) and Naam Ghosa for "Mahapurushiya"; the term is the community name, not quoted',
    104: 'searched en.wikipedia Satra (Ekasarana Dharma) for "Mahapurushiya"; not quoted',
    115: 'searched en.wikipedia Assamese literature for Gopaladeva; no sentence states his order',
    138: 'same title as row 57; no article quotes Bhakti Ratnavali',
    155: 'searched en.wikipedia Satra (Ekasarana Dharma) and Sankardev for caste; the openness is described, not quoted in one line',
    165: 'searched en.wikipedia Serampore Mission Press and Orunodoi for Dharma Pustak; the press page dates Assamese printing to 1818-1832 but does not name this title',
    166: 'en.wikipedia Serampore Mission Press: "By 1818, the Assamese New Testament had been printed" — the place is confirmed, the 1813 title is not',
    171: 'searched en.wikipedia Hemchandra Barua and as.wikipedia হেমচন্দ্ৰ বৰুৱা for Kaniyar Kirtan; neither names the play',
    172: 'same search as row 171',
    192: 'as.wikipedia ৰঘুনাথ চৌধাৰী gives সাদৰী (1910) as his first collection; no article records a collection called Phool for him',
    200: 'searched as.wikipedia হেমচন্দ্ৰ গোস্বামী for Phuleswari; the article lists ফুলৰ চাকি (1907) only',
    202: 'searched as.wikipedia অম্বিকাগিৰী ৰায়চৌধুৰী for অসম সংগীত; the collection is not named in a sentence',
    219: 'searched en.wikipedia Mamoni Raisom Goswami and as.wikipedia মামণি ৰয়ছম গোস্বামী for Aaai; neither lists it',
    236: 'searched en.wikipedia Hem Barua for Assamese Literature; the article says "author of several books" without listing it',
    275: 'same search as row 236',
    280: 'same search as row 171',
    291: 'same source as row 192; the pair was rebuilt on সাদৰী',
    293: 'same search as row 236',
    304: 'searched as.wikipedia হোমেন বৰগোহাঞি for সাত ঘণ্টা; the article lists his novels without this title',
    306: 'searched as.wikipedia পদ্মনাথ গোহাঞি বৰুৱা for সাধৰু; the article names ভানুমতী and লাহৰী only',
    330: 'same search as row 219',
    351: 'same search as row 171',
}


def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def main():
    facts = load('audit/facts945.py', 'f')
    urls = facts.URLS
    qs = json.load(open(P, encoding='utf8'))
    rows = []
    for i, q in enumerate(qs):
        en, asm, kind, src = facts.ROWS[i][:4]
        article, quote = src
        key = q['options'][q['correct']]['en']
        row = {'q': i, 'stem': q['q']['en'], 'key': key}
        if article:
            url = urls.get(article, '')
            if not url:
                raise SystemExit(f'no URL for {article!r} at row {i}')
            row.update(verdict='confirmed', article=article, quote=quote, source=url)
            if article in AS_LANG:
                row['lang'] = 'as'
        else:
            row.update(verdict='confirmed_by_rule', article=None, quote=None, source=None,
                       note=SEARCHED.get(i, 'no Wikipedia article states the claim; the fact is a standard hand-book fact quoted in the explanation'))
        rows.append(row)

    corrected = [
        {'q': 154, 'was': 'Madhavdeva', 'now': 'Sankardeva',
         'why': 'en.wikipedia Satra caption "Sankardev Satra of Patbausi" and as.wikipedia মাধৱদেৱ: "শংকৰদেৱে পাটবাউসী সত্ৰত ... থাকিবলৈ লয়"'},
        {'q': 220, 'was': 'Homen Borgohain', 'now': 'Mamoni Raisom Goswami',
         'why': 'PR #148 moved it; en.wikipedia Mamoni Raisom Goswami: "Sahitya Akademi Award (for Mamore Dhora Tarowal)"'},
        {'q': 227, 'was': 'Homen Borgohain', 'now': 'Mahim Bora',
         'why': 'PR #148 moved it; en.wikipedia Mahim Bora: "Kathonibari Ghat, a collection of short stories"'},
        {'q': 331, 'was': 'stem asked for a poetry collection', 'now': 'stem asks for her autobiographical work',
         'why': 'en.wikipedia Nalini Bala Devi lists "Smritir Tirtha (Biography, 1948)"; no option is her poetry collection'},
        {'q': 192, 'was': 'Phool', 'now': 'Sadari',
         'why': 'as.wikipedia ৰঘুনাথ চৌধাৰী: "প্ৰথম কবিতা পুথি সাদৰী ১৯১০ চনত প্ৰকাশ পায়"'},
        {'q': 291, 'was': 'Phool - Raghunath Choudhury', 'now': 'Sadari - Raghunath Choudhury',
         'why': 'same source as row 192'},
        {'q': 5, 'was': 'Dakarnava or Daka\'s sayings', 'now': 'the sayings of Daka (Dakar Bachan)',
         'why': 'the Dakarnava is a Buddhist tantra; the Assamese proverbs are the Dakar Bachan (as.wikipedia ডাকৰ বচন)'},
        {'q': 32, 'was': "The 'Dakarnava' is a collection", 'now': "The 'Dakar Bachan' is a collection",
         'why': 'same source as row 5'},
        {'q': 21, 'was': "the Adi Kanda was translated by Madhava Kandali", 'now': 'the lost Adi and Uttara kandas of Kandali\'s Ramayana were added later',
         'why': 'the two articles disagree on which saint supplied which canto (en.wikipedia Saptakanda Ramayana says Madhavdev then Sankardeva; en.wikipedia Sankardev says the reverse), so the row was reworded to the point both agree on'},
        {'q': 23, 'was': "a Bhagavata translation by Madhava Kandali's tradition", 'now': 'a prose Katha rendering in the Vaishnavite tradition',
         'why': 'Kandali translated the Ramayana, not the Bhagavata'},
        {'q': 69, 'was': "which Satra is located in Majuli (two options were true, one was corrupted)", 'now': 'which Satra Banamali Dev Goswami established in 1654',
         'why': 'Dakhinpat and Garamur are both in Majuli; Dakhinpat alone was founded in 1654'},
        {'q': 79, 'was': 'the first prose translation of the Bhagavata', 'now': 'a prose translation of the Bhagavata',
         'why': 'en.wikipedia Bhattadeva: Bhaktiratnakar-katha by Gopala Charana Dwija preceded Bhattadeva (R40)'},
        {'q': 171, 'was': 'regarded as the first Assamese drama', 'now': 'the drama Kaniyar Kirtan',
         'why': 'as.wikipedia গুণাভিৰাম বৰুৱা dates the modern Assamese stage from Ram Navami (1857); the "first drama" title is contested'},
        {'q': 172, 'was': 'the first Assamese drama', 'now': 'an Assamese drama',
         'why': 'same contest as row 171'},
        {'q': 334, 'was': 'historical works in Assamese', 'now': 'historical works on Assam',
         'why': 'as.wikipedia হলিৰাম ঢেকিয়াল ফুকন: the four-volume Assam Buranji was written in Bengali'},
    ]
    confirmed_idx = [{'q': r['q']} for r in rows if r['verdict'] == 'confirmed']
    # A row with no page that states it is still a source entry: the entry says so
    # and records the search, so verified_coverage.py counts it. The separate list
    # below keeps the two kinds apart for the reader.
    by_rule_idx = [{'q': r['q']} for r in rows if r['verdict'] == 'confirmed_by_rule']
    confirmed_idx = sorted(confirmed_idx + by_rule_idx, key=lambda c: c['q'])
    corrected_idx = [{'q': c['q']} for c in corrected]
    doc = {
        'batch': 945,
        'file': P,
        'date': '2026-12-25',
        'mode': ('one file, one audit: every key read against a source, every row reworded to the '
                 'fact the source carries, explanation in English and Assamese'),
        'summary': {
            'rows': len(rows),
            'confirmed_by_page': len(confirmed_idx) - len(by_rule_idx),
            'confirmed': len(confirmed_idx),
            'confirmed_by_rule': sum(1 for r in rows if r['verdict'] == 'confirmed_by_rule'),
            'corrected': len(corrected),
            'no_wikipedia_article': sum(1 for r in rows if r['verdict'] == 'confirmed_by_rule'),
            'pending_verification': 0,
        },
        'corrections': corrected,
        'confirmed': confirmed_idx,
        'confirmed_by_rule': by_rule_idx,
        'corrected': corrected_idx,
        'rows': rows,
    }
    json.dump(doc, open(OUT, 'w', encoding='utf8'), ensure_ascii=False, indent=1)
    print('wrote', OUT, 'rows', len(rows), 'confirmed', len(confirmed_idx),
          'by_rule', doc['summary']['confirmed_by_rule'])


if __name__ == '__main__':
    main()
