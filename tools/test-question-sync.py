"""Offline regression tests. Never edit a real source bank."""
import importlib.util
import json
import tempfile
import unittest
from pathlib import Path

spec = importlib.util.spec_from_file_location('sync', Path(__file__).with_name('sync-question-pages.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)

CARD = '<div class="qa-item qs4"><div>Q1. Old?</div><div>old answer</div></div>'
QUIZ = {'@graph': [{'@type': 'WebPage', 'name': 'leave me'}, {'@type': 'Quiz', 'hasPart': []}]}
HTML = ('<main><h2 class="qs22">1 Questions with Answers</h2>' + CARD +
        '</main><p>Article is unchanged</p><script type="application/ld+json">' +
        json.dumps(QUIZ) + '</script>')
ROW = {'q': {'en': 'Which?', 'as': 'কোনটো?'}, 'options': {'en': ['A', 'B', 'C', 'D'],
       'as': ['ক', 'খ', 'গ', 'ঘ']}, 'correct': 2, 'explanation': {'en': 'Updated.', 'as': 'নতুন।'}}


class SyncTests(unittest.TestCase):
    def test_spelling_does_not_collapse_translations(self):
        sample = dict(ROW, options={'en': ['recieve', 'receeve', 'receive', 'receve'],
                                    'as': ['গ্ৰহণ কৰা'] * 4})
        row = {lang: sync.normalize(sample, lang) for lang in ('en', 'as')}
        row['figure'] = ''
        card = sync.card(row, 'as', 1, True)
        self.assertIn('recieve (গ্ৰহণ কৰা)', card)
        self.assertIn('গ) receive (গ্ৰহণ কৰা)', card)
        self.assertEqual(sync.display_answer(row, 'en'), 'receive')

    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(setattr, sync, 'ROOT', sync.ROOT)
        sync.ROOT = Path(temp.name).resolve()

    def put(self, p, value):
        f = sync.ROOT / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text(value if isinstance(value, str) else json.dumps(value), encoding='utf8')

    def test_bilingual_change_and_schema(self):
        f = 'data/mock-test/test/topic/set-1.json'
        self.put(f, {'questions': [ROW, dict(ROW, correct=0)]})
        for prefix in ('', 'as/'):
            self.put(prefix+'mock-test/test/topic/set-1/index.html', HTML)
        tasks = sync.routes_for([f])
        proposal = sync.plan(tasks)
        self.assertEqual(len(proposal), 2)
        for p, h in proposal.items():
            lang = 'as' if p.startswith('as/') else 'en'
            self.assertEqual(len(sync.CARD.findall(h)), 2)
            self.assertIn('2 Questions with Answers', h)
            self.assertIn('Article is unchanged', h)
            self.assertNotIn('old answer', h)
            nodes = json.loads(sync.SCHEMA.search(h)[2])['@graph']
            self.assertEqual(nodes[0], QUIZ['@graph'][0])
            self.assertEqual(len(nodes[1]['hasPart']), 2)
            for idx, opt in enumerate([2, 0]):
                label = ROW['options'][lang][opt]
                self.assertIn(chr(65+opt)+') '+label, h)
                self.assertEqual(nodes[1]['hasPart'][idx]['acceptedAnswer']['text'],
                                 label+' — '+ROW['explanation'][lang])
            self.put(p, h)
        self.assertEqual(sync.plan(tasks), {})
        self.put(f, {'questions': [dict(ROW, correct=1), dict(ROW, correct=0)]})
        self.assertTrue(all('B) ' in h and '<span>C) ' not in h for h in sync.plan(tasks).values()))

    def test_assamese_figure_keys_survive_a_second_sync(self):
        row = dict(ROW, options=[
            {'en': str(i), 'as': str(i), 'fig': f'<svg><circle cx="8" cy="8" r="{i}"/></svg>'}
            for i in range(1, 5)])
        self.put('set.json', [row])
        rows = sync.questions(['set.json'])
        page = HTML.replace('old answer', '(ক) old answer')
        new = sync.render(page, rows, 'as', 'as/exams/demo/index.html')
        self.assertIn('class="nv-fig-key">(ক)</div>', new)
        self.assertIn('গ) 3</span>', new)
        self.assertEqual(new, sync.render(new, rows, 'as', 'as/exams/demo/index.html'))

    def test_nested_mapping_and_split_bank(self):
        self.put('data/categories.json', {'categories': [{'id': 'gk', 'contentLayout': 'flat',
            'subcategories': [{'id': 'history', 'sections': [{'id': 'era', 'topics': [{'id': 'king'}]}]}]}]})
        self.assertEqual(sync.practice(), {'data/content/gk/king.json': 'topic/gk/history/era/king'})
        directory = 'data/exams/exam/section/leaf/'
        self.put(directory+'index.json', {'files': ['question-10.json', 'question-2.json']})
        got = sync.routes_for([directory+'question-10.json', directory+'index.json'])
        self.assertEqual(got['exams/exam/section/leaf'],
                         [directory+'question-2.json', directory+'question-10.json'])
        with self.assertRaises(ValueError):
            sync.routes_for([directory+'question-1.json'])

    def test_flat_fields_key_types_and_figures(self):
        flat = {'question_en': 'x', 'answer_en': 'stale', 'explanation_en': 'exp',
                'options_en': ['a', 'b', 'c', 'd', 'e'], 'correct': 'e'}
        self.assertEqual(sync.normalize(flat, 'en')['answer'], 'e')
        self.assertEqual(sync.normalize(dict(ROW, correct=0), 'en')['answer'], 'A')
        current = {'question_as': 'প্ৰশ্ন', 'answer_as': 'উত্তৰ', 'explanation_as': 'কাৰণ'}
        self.assertEqual(sync.normalize(current, 'as')['label'], '')
        image = '<svg viewBox="0 0 4 4"><circle r="1"/></svg>'
        self.assertEqual(sync.figure(image), image)
        self.assertEqual(sync.figure(image[:-6]), image)
        with self.assertRaises(ValueError):
            sync.figure('<svg onload="bad()"/>')
        for key in (-1, 4, 'z', None):
            with self.assertRaises(ValueError):
                sync.normalize(dict(ROW, correct=key), 'en')

    def test_assamese_labels_and_source_links(self):
        original = HTML.replace('old answer', '(ক) old answer')
        row = {lang: sync.normalize(ROW, lang) for lang in ('en', 'as')}
        row['figure'] = ''
        row['source'] = 'https://example.org/book?a=1&b=2'
        out = sync.render(original, [row], 'as', 'as/exams/bank/index.html')
        self.assertIn('প্ৰশ্ন 1. কোনটো?', out)
        self.assertIn('lang="en">Which?', out)
        self.assertIn('(গ) গ', out)
        self.assertIn('<span>গ) গ</span>', out)
        self.assertIn('href="https://example.org/book?a=1&amp;b=2"', out)
        self.assertIn('>উৎস</a>', out)
        self.assertEqual(sync.render(out, [row], 'as', 'as/exams/bank/index.html'), out)
        self.assertIn('>Wikipedia source</a>', sync.citation('https://en.wikipedia.org/wiki/X', 'en'))
        self.assertEqual(sync.citation('javascript:alert(1)', 'as'), '')
        with self.assertRaises(ValueError):
            sync.citation('https://wikipedia.org@other.test/b', 'en')
        with self.assertRaises(ValueError):
            sync.citation('https://example.org/xx" onload="x', 'en')

    def test_safe_output_and_layout_guards(self):
        tricky = dict(ROW, q={'en': '</script><b>&', 'as': 'প্ৰশ্ন'})
        row = {k: sync.normalize(tricky, k) for k in ('en', 'as')}
        row['figure'] = ''
        html = sync.render(HTML, [row], 'en', 'topic/test/index.html')
        self.assertEqual(html.count('</script>'), 1)
        self.assertIn('&lt;/script&gt;', html)
        for bad in (HTML.replace(CARD, ''), HTML.replace(CARD, CARD+CARD),
                    HTML.replace(CARD, CARD+'<hr>'+CARD), HTML.replace(CARD, '<div class="qa-item">')):
            with self.assertRaises(ValueError):
                sync.render(bad, [row], 'en', 'topic/test/index.html')
        with self.assertRaises(ValueError):
            sync.render(HTML.replace(CARD, CARD+'</main><main>'+CARD), [row, row], 'en', 'topic/test/index.html')


if __name__ == '__main__':
    unittest.main()
