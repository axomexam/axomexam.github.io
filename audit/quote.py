"""Pull a real prose sentence out of Wikipedia wikitext, so a stored quote reads as a sentence."""
import re

REF = re.compile(r'<ref[^>]*>.*?</ref>|<ref[^>]*/>', re.S)
TAG = re.compile(r'<[^>]+>')
TEMPLATE = re.compile(r'\{\{[^{}]*\}\}')
LINK = re.compile(r'\[\[(?:[^|\]]*\|)?([^\]]*)\]\]')
EXT = re.compile(r'\[https?://\S+\s*([^\]]*)\]')
SENT = re.compile(r'(?<=[.!?])\s+')


def clean(text):
    text = REF.sub(' ', text)
    text = TAG.sub(' ', text)
    for _ in range(3):
        text = TEMPLATE.sub(' ', text)
    text = LINK.sub(r'\1', text)
    text = EXT.sub(r'\1', text)
    text = text.replace("'''", '').replace("''", '')
    return re.sub(r'\s+', ' ', text).strip()


JUNK = ('{{', '}}', '|', '<', '>', '=', '\u2013\u2013')


def is_prose(sent):
    if any(t in sent for t in JUNK):
        return False
    words = sent.split()
    return 8 <= len(words) <= 50


def sentence_with(text, needle, min_words=6, also=None):
    """Return the first clean prose sentence that carries the needle (and also, if given), or ''."""
    body = clean(text)
    low = body.lower()
    nl = needle.lower()
    start = 0
    while True:
        pos = low.find(nl, start)
        if pos < 0:
            return ''
        left = max(body.rfind('. ', 0, pos), body.rfind('\n', 0, pos))
        right = body.find('. ', pos)
        sent = body[left + 1:(right + 1) if right > 0 else pos + 200].strip()
        ok = len(sent.split()) >= min_words and is_prose(sent)
        if ok and also and also.lower() not in sent.lower():
            ok = False
        if ok:
            return sent
        start = pos + 1
