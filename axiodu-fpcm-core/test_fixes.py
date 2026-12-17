from copy import deepcopy
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from engine import analyze_with_gate, direct_gate, knowledge_snapshot, md
from test_engine import BASE


class Fixes(unittest.TestCase):
    def setUp(self):
        self.data = deepcopy(BASE)
        self.row = self.data['problems'][0]
        self.options = self.row.pop('dilemma')['alternatives']
        self.options[0].update(feasibility='possible', risk='low',
                               coverage=dict.fromkeys(self.row['requirements'], 'met'))
        self.row['solutions'] = self.options
        self.row.update(direct_search_exhausted=False, exhaustion_evidence='')

    def result(self):
        return analyze_with_gate(self.data, direct_gate(knowledge_snapshot(self.data)))

    def test_01_direct(self):
        result = self.result()
        row = result['problems'][0]
        self.assertEqual(row['route'], 'problem_solved')
        self.assertIsNone(row['selection'])
        self.assertEqual(row['preliminary_candidate'], self.options[0]['id'])
        self.assertEqual(result['path']['completeness_ratio'], 0)

    def test_02_alternative(self):
        self.data = deepcopy(BASE)
        self.data['problems'][0]['dilemma']['alternatives'] = self.options
        row = self.result()['problems'][0]
        self.assertEqual(row['route'], 'dilemma')
        self.assertIsNone(row['selection'])
        self.assertEqual(row['preliminary_candidate'], self.options[0]['id'])

    def test_03_sole(self):
        self.options.pop()
        self.assertEqual(self.result()['path']['status'], 'complete_candidate')

    def test_04_comparison(self):
        self.options[1].update(feasibility='possible', risk='high', coverage=self.options[0]['coverage'])
        self.assertEqual(self.result()['problems'][0]['selection_reason'], 'selection_requires_approval')

    def test_05_impossible(self):
        self.options[1]['feasibility'] = 'impossible'
        self.assertEqual(self.result()['problems'][0]['selection'], self.options[0])

    def test_06_empty(self):
        gate = direct_gate(self.data)
        self.row.pop('exhaustion_evidence')
        self.assertEqual(gate, direct_gate(self.data))
        analyze_with_gate(self.data, gate)
        self.row['direct_search_exhausted'] = True
        with self.assertRaises(ValueError):
            direct_gate(self.data)

    def test_07_evidence(self):
        gate = direct_gate(self.data)
        self.row['exhaustion_evidence'] = 'changed'
        with self.assertRaises(ValueError):
            analyze_with_gate(self.data, gate)

    def check_log(self, tamper):
        with TemporaryDirectory() as tmp:
            path = Path(tmp) / 'research-log.jsonl'
            path.write_text('{"stage":"knowledge"}\n', encoding='utf8')
            gate = direct_gate(self.data)
            with path.open('a', encoding='utf8') as log:
                log.write('{"stage":"assessment"}\n')
            if tamper:
                self.options[0]['evidence'] += ' changed'
            return analyze_with_gate(self.data, gate)

    def test_08_log(self):
        self.assertEqual(self.check_log(False), self.result())

    def test_09_evidence_and_log(self):
        with self.assertRaisesRegex(ValueError, 'gate does not match'):
            self.check_log(True)

    def test_10_scope(self):
        self.data['scope'] = 'a\r\nb\rc\nd'
        report = md(self.result())
        self.assertIn('a b c d', report)
        self.assertNotIn('\r', report)

    def test_12_repeat(self):
        self.assertEqual(self.result(), self.result())
