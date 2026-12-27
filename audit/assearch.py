"""Full-text search on the Assamese Wikipedia, for titles the author pages do not list."""
import json, sys, urllib.parse, urllib.request

UA = 'axomexam-audit/1.0 (https://axomexam.in; audit@axomexam.in)'


def search(q, lang='as', limit=5):
    url = ('https://%s.wikipedia.org/w/api.php?action=query&list=search&srsearch=%s'
           '&srlimit=%d&format=json' % (lang, urllib.parse.quote(q), limit))
    req = urllib.request.Request(url, headers={'User-Agent': UA})
    with urllib.request.urlopen(req, timeout=25) as f:
        d = json.load(f)
    return [(h['title'], h['snippet']) for h in d['query']['search']]


if __name__ == '__main__':
    for t, s in search(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else 'as'):
        print(t, '|', s.replace('<span class="searchmatch">', '[').replace('</span>', ']')[:180])
