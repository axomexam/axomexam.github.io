"""Offline regression tests for the registered legacy banks and their page pairs."""
import copy
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

spec = importlib.util.spec_from_file_location('sync', Path(__file__).with_name('sync-question-pages.py'))
sync = importlib.util.module_from_spec(spec)
spec.loader.exec_module(sync)
links = sync.linked
EXTRA = 'data/exam-mock-sets/extra/demo/science/question-001.json'
PAPER = 'data/exam-mock-sets/demo/set-3.json'
HUB = 'exam-wise-mock-test/demo'
REG = {EXTRA: {'hub': HUB, 'copies': {PAPER: ['a', 'b']}}}
BASE = 'a' * 40
BOT = 'b' * 40


def sample(key):
    return {'id': key, 'q': {'en': 'Question ' + key, 'as': 'প্ৰশ্ন ' + key},
            'options': {'en': ['A', 'B', 'C', 'D'], 'as': ['ক', 'খ', 'গ', 'ঘ']},
            'correct': 1, 'explanation': {'en': 'Old solution.', 'as': 'পুৰণি সমাধান।'}}


class LinkedTests(unittest.TestCase):
    def setUp(self):
        temp = tempfile.TemporaryDirectory()
        self.addCleanup(temp.cleanup)
        self.addCleanup(setattr, sync, 'ROOT', sync.ROOT)
        sync.ROOT = Path(temp.name).resolve()
        self.data = {EXTRA: [sample('a'), sample('b'), sample('c')],
                     PAPER: {'duration': 120, 'questions': [sample('b'), sample('a')]}}
        self.initial = copy.deepcopy(self.data)
        self.put(links.MANIFEST, REG)
        for prefix in ['', 'as/']:
            self.put(prefix + HUB + '/index.html', '<main>Guide</main><footer>Footer</footer>')
            self.put(prefix + HUB + '/set-3/index.html',
                     '<main><h2>2 Questions with Answers</h2><div class="qa-item">old</div></main>')

    def put(self, name, value):
        file = sync.ROOT / name
        file.parent.mkdir(parents=True, exist_ok=True)
        file.write_bytes((value if isinstance(value, str) else json.dumps(value)).encode('utf8'))

    def run_plan(self, files):
        for k, v in self.data.items():
            self.put(k, v)

        def git(cmd, *args):
            if cmd == 'log':
                return BOT + ' ' + BASE
            self.assertEqual(cmd, 'show')
            rev, name = args[0].split(':')
            self.assertEqual(rev, BOT)
            return json.dumps(self.initial[name])

        with patch.object(sync, 'git', git):
            return sync.prepare(files, BASE)[1]

    def test_change_in_either_file_uses_ids_and_keeps_unassigned_items(self):
        self.data[EXTRA][0]['correct'] = 2
        self.data[PAPER]['questions'][0]['explanation']['as'] = 'নতুন সমাধান।'
        out = self.run_plan([PAPER, EXTRA])
        self.assertEqual(sync.load(PAPER), self.data[PAPER])  # dry run
        self.assertEqual(json.loads(out[PAPER])['duration'], 120)
        self.assertEqual(json.loads(out[PAPER])['questions'][1]['correct'], 2)
        self.assertEqual(json.loads(out[EXTRA])[1]['explanation']['as'], 'নতুন সমাধান।')
        self.assertIn('C) C', out[HUB + '/set-3/index.html'])
        self.assertIn('নতুন সমাধান।', out['as/' + HUB + '/set-3/index.html'])
        self.assertIn('Question c', out[HUB + '/index.html'])
        self.assertNotIn('Question a', out[HUB + '/index.html'])
        self.assertIn('data-axo-path="/as/' + HUB + '/"', out['as/' + HUB + '/index.html'])
        for name, text in out.items():
            self.put(name, text)
        self.assertFalse(sync.prepare([PAPER, EXTRA])[1])

    def test_forward_and_reverse(self):
        self.data[EXTRA][0]['correct'] = 0
        self.assertIn(PAPER, self.run_plan([EXTRA]))
        self.data = copy.deepcopy(self.initial)
        self.data[PAPER]['questions'][0]['correct'] = 2
        self.assertIn(EXTRA, self.run_plan([PAPER]))

    def test_conflicting_edits_and_id_loss_stop_publication(self):
        self.data[EXTRA][0]['correct'] = 0
        self.data[PAPER]['questions'][1]['correct'] = 2
        with self.assertRaisesRegex(ValueError, 'Conflicting edits'):
            self.run_plan([EXTRA, PAPER])
        self.data[PAPER]['questions'].pop()
        with self.assertRaisesRegex(ValueError, 'Missing linked ID'):
            self.run_plan([PAPER])
        self.data[EXTRA][2]['id'] = 'a'
        with self.assertRaisesRegex(ValueError, 'duplicate ID'):
            self.run_plan([EXTRA])

    def test_registration_cannot_write_to_other_exams(self):
        self.put(links.MANIFEST, {EXTRA: {'hub': HUB, 'copies': {
            'data/exam-mock-sets/other/set-1.json': ['a']}}})
        with self.assertRaisesRegex(ValueError, 'Unexpected destination'):
            links.mapping(sync.ROOT)

    def test_assam_police_hub_and_no_card_removal(self):
        src = 'data/exams/assam-police/general-english.json'
        hub = 'exams/assam-police/general-english'
        self.put(links.MANIFEST, {src: {'hub': hub, 'copies': {}}})
        q = {'question_en': 'Test <b>', 'question_as': 'প্ৰশ্ন', 'answer_en': 'OK',
             'answer_as': 'সঠিক', 'explanation_en': 'Details', 'explanation_as': 'বিৱৰণ'}
        self.put(src, {'questions': [q, q]})
        for prefix in ['', 'as/']:
            self.put(prefix + hub + '/index.html', '<main>Guide</main><footer>Footer</footer>')
        changes = sync.prepare([src])[1]
        self.assertIn('Test &lt;b&gt;', changes[hub + '/index.html'])
        for p, text in changes.items():
            self.put(p, text)
        self.put(src, {'questions': [q]})
        with self.assertRaisesRegex(ValueError, 'remove practice'):
            sync.prepare([src])

    def test_three_way_merge_rejects_bad_key_before_writing(self):
        self.data[EXTRA][0]['correct'] = 9
        with self.assertRaisesRegex(ValueError, 'Invalid option key'):
            self.run_plan([EXTRA])
        self.assertEqual(sync.load(PAPER), self.initial[PAPER])


if __name__ == '__main__':
    unittest.main()
