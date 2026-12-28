"""Batch 1169: Assamese of the verb forms in the agreement bank; everything else comes from batch 1163."""
import sys

sys.path.insert(0, 'audit')
import gloss1163 as G  # noqa: E402

V = {
 'bark': ('ভুকা', 'barks', 'barked', 'barked', 'barking'),
 'control': ('নিয়ন্ত্ৰণ কৰা', 'controls', 'controlled', 'controlled', 'controlling'),
 'flow': ('বোৱা', 'flows', 'flowed', 'flowed', 'flowing'),
 'fly': ('উৰা', 'flies', 'flew', 'flown', 'flying'),
 'function': ('কাম কৰা', 'functions', 'functioned', 'functioned', 'functioning'),
 'get': ('পোৱা', 'gets', 'got', 'gotten', 'getting'),
 'glow': ('জিলিকা', 'glows', 'glowed', 'glowed', 'glowing'),
 'grow': ('বঢ়া', 'grows', 'grew', 'grown', 'growing'),
 'know': ('জনা', 'knows', 'knew', 'known', 'knowing'),
 'labour': ('পৰিশ্ৰম কৰা', 'labours', 'laboured', 'laboured', 'labouring'),
 'lead': ('লৈ যোৱা', 'leads', 'led', 'led', 'leading'),
 'need': ('প্ৰয়োজন হোৱা', 'needs', 'needed', 'needed', 'needing'),
 'ring': ('বজোৱা', 'rings', 'rang', 'rung', 'ringing'),
 'sing': ('গোৱা', 'sings', 'sang', 'sung', 'singing'),
 'study': ('পঢ়া', 'studies', 'studied', 'studied', 'studying'),
 'teach': ('পঢ়োৱা', 'teaches', 'taught', 'taught', 'teaching'),
 'treat': ('চিকিৎসা কৰা', 'treats', 'treated', 'treated', 'treating'),
}

LABEL = {1: 'মূল ৰূপ', 2: 'একবচন বৰ্তমান', 3: 'অতীত ৰূপ', 4: 'পূৰ্ণ কৃদন্ত', 5: 'বৰ্তমান কৃদন্ত'}


def local(text):
    for verb, (meaning, *forms) in V.items():
        if text == verb:
            return '%s (%s)' % (meaning, LABEL[1])
        for n, form in enumerate(forms, start=2):
            if form == text:
                return '%s (%s)' % (meaning, LABEL[n])
    return None


def gloss(text):
    return local(text) or G.gloss(text)
