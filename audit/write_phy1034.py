"""Batch 1034 (physics file): rewrite every explanation from its own stem and key."""
import glob
import json
import sys

sys.path.insert(0, 'audit')
import render

F = ('data/exams/assam-police-combo/general-awareness-gk-current-affairs/general-science/'
     'physics-light-sound-electricity/question-001.json')



SPELL = {
    'v = f / λ': 'v = f ÷ λ, ভুল', 'v = λ / f': 'v = λ ÷ f, ভুল',
    'v = f λ': 'v = f × λ, শুদ্ধ', 'v = f + λ': 'v = f + λ, ভুল',
    'V = IR': 'V = IR, শুদ্ধ', 'V = I/R': 'V = I ÷ R, ভুল',
    'V = I + R': 'V = I + R, ভুল', 'V = R/I': 'V = R ÷ I, ভুল',
    'F = ma': 'F = ma, নিউটনৰ সূত্ৰ', 'H = I²Rt': 'H = I²Rt, জুলৰ সূত্ৰ',
    'P = mv': 'P = mv, ভৰবেগৰ ৰাশি',
    '1/v − 1/u = 1/f': '1/v − 1/u = 1/f, চিহ্ন ভুল',
    'v + u = f': 'v + u = f, ভুল',
    '1/v + 1/u = 1/f': '1/v + 1/u = 1/f, শুদ্ধ',
    'v × u = f': 'v × u = f, ভুল',
    'I²Rt': 'I²Rt, শুদ্ধ', 'I²R/t': 'I²R ÷ t, ভুল',
    'IR²t': 'IR²t, বৰ্গ ভুল ঠাইত', 'IRt': 'IRt, বৰ্গ নাই',
    '1000 J': '1000 জুল', '3.6 × 10³ J': '3.6 × 10³ জুল',
    '3.6 × 10⁶ J': '3.6 × 10⁶ জুল', '360 J': '360 জুল',
    'B = 2πI/r': 'B = 2πI ÷ r, ভুল', 'B = μ₀I': 'B = μ₀I, দূৰত্ব নাই',
    'B = I/μ₀r': 'B = I ÷ μ₀r, ভুল', 'B = μ₀I/2πr': 'B = μ₀I ÷ 2πr, শুদ্ধ',
    '100 Hz': '100 হাৰ্টজ', '25 Hz': '25 হাৰ্টজ', '60 Hz': '60 হাৰ্টজ', '50 Hz': '50 হাৰ্টজ',
    '−1.6 × 10⁻¹⁹ C': '−1.6 × 10⁻¹⁹ কুলম্ব',
    '-u/v': '−u ÷ v, ভুল', 'uv': 'u × v, ভুল',
    '-v/u': '−v ÷ u, শুদ্ধ', 'v/u': 'v ÷ u, ওলোটা চিহ্ন নাই',
    '1/f = 1/v + 1/u': '1/f = 1/v + 1/u, চিহ্ন ভুল',
    '1/f = 1/v - 1/u': '1/f = 1/v − 1/u, শুদ্ধ',
    'f = uv': 'f = u × v, ভুল', 'f = v + u': 'f = v + u, ভুল',
    'f = 2T': 'f = 2T, ভুল', 'f = T': 'f = T, ভুল', 'f = T^2': 'f = T², ভুল',
    'f = 1/T': 'f = 1 ÷ T, শুদ্ধ',
    'e': 'e, মৌলিক আধান',
    'I = VR': 'I = VR, ভুল', 'R = VI': 'R = VI, ভুল',
    'P = I/V': 'P = I ÷ V, ভুল', 'P = V/I': 'P = V ÷ I, ভুল',
    'P = VIR': 'P = VIR, ভুল', 'P = VI': 'P = V × I, শুদ্ধ',
}

OPT_FIX = {13: (1, 'reflection of light', 'পোহৰৰ প্ৰতিফলনৰ')}


def load():
    facts = {}
    for p in sorted(glob.glob('audit/phy1034/p0*.py')):
        ns = {}
        exec(open(p, encoding='utf8').read(), ns)
        facts.update(ns['FACTS'])
    return facts


def main():
    qs = json.load(open(F, encoding='utf8'))
    facts = load()
    assert len(facts) == len(qs), (len(facts), len(qs))
    for i, q in enumerate(qs):
        en, asm = facts[i]
        q['explanation'] = {'en': en, 'as': asm}
        for o in q['options']:
            if o['en'].strip() in SPELL:
                o['as'] = SPELL[o['en'].strip()]
        if i in OPT_FIX:
            j, en2, as2 = OPT_FIX[i]
            q['options'][j] = {'en': en2, 'as': as2}
    render.save(F, qs)
    print('written', len(qs))


if __name__ == '__main__':
    main()
