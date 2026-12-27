"""Batch 1042: rewrite the 2026 awards bank and give every Latin-only option Assamese text."""
import glob
import json
import re
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/static-gk-current-affairs/'
     'awards-honours/question-001.json')

STEM_FIX = {
    64: ("The Infosys Prize 2026 in Economics went to a researcher working on which subject?",
         "2026 চনৰ ইনফ'ছিছ অৰ্থনীতি বঁটা কোনটো বিষয়ত কাম কৰা গৱেষকলৈ গৈছিল?"),
    67: ("The Infosys Prize 2026 in Engineering and Computer Science went to a professor at which institution?",
         "2026 চনৰ ইনফ'ছিছ অভিযান্ত্ৰিকী আৰু কম্পিউটাৰ বিজ্ঞান বঁটা কোনটো প্ৰতিষ্ঠানৰ অধ্যাপকলৈ গৈছিল?"),
    73: ("The Infosys Prize 2026 in Life Sciences went to a professor at which university?",
         "2026 চনৰ ইনফ'ছিছ জীৱ বিজ্ঞান বঁটা কোনটো বিশ্ববিদ্যালয়ৰ অধ্যাপকলৈ গৈছিল?"),
    76: ("The Infosys Prize 2026 in Mathematical Sciences went to a professor at which institute?",
         "2026 চনৰ ইনফ'ছিছ গণিত বিজ্ঞান বঁটা কোনটো প্ৰতিষ্ঠানৰ অধ্যাপকলৈ গৈছিল?"),
    79: ("The Infosys Prize 2026 in Physical Sciences went to a professor of which subject?",
         "2026 চনৰ ইনফ'ছিছ ভৌতিক বিজ্ঞান বঁটা কোনটো বিষয়ৰ অধ্যাপকলৈ গৈছিল?"),
    84: ("Who won the Fields Medal 2026 for his work on partial differential equations?",
         "2026 চনত আংশিক অন্তৰকলন সমীকৰণৰ কৰ্মৰ বাবে ফিল্ডছ মেডেল কোনে লাভ কৰিছিল?"),
    85: ("The Fields Medal 2026 given to Yu Deng was awarded for which work or field?",
         "য়ু ডেংলৈ দিয়া 2026 চনৰ ফিল্ডছ মেডেল কোনটো কৰ্ম বা ক্ষেত্ৰৰ বাবে প্ৰদান কৰা হৈছিল?"),
}

# The 2026 Fields medals were given for partial differential equations (Deng),
# symplectic geometry (Pardon), the Andre-Oort conjecture (Tsimerman) and the
# three-dimensional Kakeya problem (Wang); "Hilbert's sixth problem" appears in no
# 2026 citation, so those option texts are replaced.
OPT_TEXT = {
    (64, 1): "climate change",
    (67, 0): "Princeton University",
    (67, 1): "University of Toronto",
    (67, 2): "Indian Institute of Science",
    (67, 3): "Carnegie Mellon University",
    (73, 0): "Princeton University",
    (73, 1): "University of California, San Francisco",
    (73, 2): "University of Toronto",
    (73, 3): "Carnegie Mellon University",
    (76, 0): "Indian Institute of Science",
    (76, 1): "International Centre for Theoretical Sciences",
    (76, 2): "University of Chicago",
    (76, 3): "Stony Brook University",
    (79, 0): "quantum technology",
    (5, 0): "Fields Medal 2026 for partial differential equations",
    (7, 1): "work on partial differential equations and the Boltzmann equation",
    (83, 1): "Fields Medal 2026 for the Andre-Oort conjecture",
    (85, 2): "work on partial differential equations and the Boltzmann equation",
    (86, 3): "Fields Medal 2026 for partial differential equations",
    (95, 1): "Fields Medal 2026 for the Andre-Oort conjecture",
    (124, 0): "work on partial differential equations and the Boltzmann equation",
    (148, 3): "work on partial differential equations and the Boltzmann equation",
}
OPT_TEXT_AS = {
    (64, 1): 'জলবায়ু পৰিৱৰ্তন',
    (67, 0): 'প্ৰিন্সটন বিশ্ববিদ্যালয়',
    (67, 1): 'টৰণ্টো বিশ্ববিদ্যালয়',
    (67, 2): 'ভাৰতীয় বিজ্ঞান প্ৰতিষ্ঠান',
    (67, 3): 'কাৰ্নেগী মেলন বিশ্ববিদ্যালয়',
    (73, 0): 'প্ৰিন্সটন বিশ্ববিদ্যালয়',
    (73, 1): 'কেলিফৰ্নিয়া বিশ্ববিদ্যালয়, ছান ফ্ৰান্সিস্কো',
    (73, 2): 'টৰণ্টো বিশ্ববিদ্যালয়',
    (73, 3): 'কাৰ্নেগী মেলন বিশ্ববিদ্যালয়',
    (76, 0): 'ভাৰতীয় বিজ্ঞান প্ৰতিষ্ঠান',
    (76, 1): 'আন্তৰ্জাতিক তাত্ত্বিক বিজ্ঞান কেন্দ্ৰ',
    (76, 2): 'চিকাগো বিশ্ববিদ্যালয়',
    (76, 3): 'ষ্টনি ব্ৰুক বিশ্ববিদ্যালয়',
    (79, 0): 'কোৱাণ্টাম প্ৰযুক্তি',
    (5, 0): '2026 চনৰ ফিল্ডছ মেডেল (আংশিক অন্তৰকলন সমীকৰণ)',
    (7, 1): 'আংশিক অন্তৰকলন সমীকৰণ আৰু ব\'ল্টজমেন সমীকৰণৰ কৰ্ম',
    (83, 1): '2026 চনৰ ফিল্ডছ মেডেল (আন্দ্ৰে-অৰ্ট অনুমান)',
    (85, 2): 'আংশিক অন্তৰকলন সমীকৰণ আৰু ব\'ল্টজমেন সমীকৰণৰ কৰ্ম',
    (86, 3): '2026 চনৰ ফিল্ডছ মেডেল (আংশিক অন্তৰকলন সমীকৰণ)',
    (95, 1): '2026 চনৰ ফিল্ডছ মেডেল (আন্দ্ৰে-অৰ্ট অনুমান)',
    (124, 0): 'আংশিক অন্তৰকলন সমীকৰণ আৰু ব\'ল্টজমেন সমীকৰণৰ কৰ্ম',
    (148, 3): 'আংশিক অন্তৰকলন সমীকৰণ আৰু ব\'ল্টজমেন সমীকৰণৰ কৰ্ম',
}
# 72nd National Film Awards spell the name Varkady.
NAME_FIX = [('Roopashree Vorkady', 'Roopashree Varkady'),
            ('সচনা নামিদাছ আৰু ৰূপশ্ৰী বৰ্কাডী', 'সচনা নামিদাছ আৰু ৰূপশ্ৰী বৰ্কাডী')]

AS = re.compile('[\u0980-\u09FF]')


def load():
    out = {}
    for p in sorted(glob.glob('audit/pp1042/g0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        out.update(ns['EXPL'])
    ns = {}
    exec(open('audit/pp1042/opt_as.py', encoding='utf8').read(), ns)
    return out, ns['OPT_AS']


def main():
    qs = json.load(open(F, encoding='utf8'))
    expl, opt_as = load()
    assert len(expl) == len(qs), (len(expl), len(qs))
    for i, q in enumerate(qs):
        en, asm = expl[i]
        q['explanation'] = {'en': en, 'as': asm}
        if i in STEM_FIX:
            q['q']['en'], q['q']['as'] = STEM_FIX[i]
        for (row, idx), text in OPT_TEXT.items():
            if row == i:
                q['options'][idx] = {'en': text, 'as': OPT_TEXT_AS[(row, idx)]}
        for opt in q['options']:
            for old, new in NAME_FIX:
                opt['en'] = opt['en'].replace(old, new)
                opt['as'] = opt['as'].replace(old, new)
        for opt in q['options']:
            if opt['as'] == opt['en'] and not AS.search(opt['as']):
                if opt['en'] not in opt_as:
                    raise SystemExit(f'row {i}: no Assamese text for {opt["en"]!r}')
                opt['as'] = opt_as[opt['en']]
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
