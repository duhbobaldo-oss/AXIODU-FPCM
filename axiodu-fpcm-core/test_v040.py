from copy import deepcopy
import unittest

from engine import analyze_with_gate, direct_gate, knowledge_snapshot, md
from test_engine import BASE


class DecisionsAndEvidence(unittest.TestCase):
    def setUp(self):
        self.data = deepcopy(BASE)
        row = self.data['problems'][0]
        self.pid = row['id']
        for option in row['dilemma']['alternatives']:
            option.update(feasibility='possible', risk='low', coverage=dict.fromkeys(row['requirements'], 'met'))
        self.options = row['dilemma']['alternatives']
        self.gate = direct_gate(knowledge_snapshot(self.data))
        self.binding = self.run_analysis()['audit_binding']

    def run_analysis(self, **kwargs):
        return analyze_with_gate(self.data, self.gate, **kwargs)

    def approval(self, **kwargs):
        record = dict(problem_id=self.pid, approved_option=self.options[0]['id'], source='User message 42')
        record.update(kwargs)
        return dict(binding=self.binding, approvals=[record])

    def test_t40_two_adequate(self):
        self.assertEqual(self.run_analysis()['problems'][0]['selection_reason'], 'selection_requires_approval')

    def test_t41_approved(self):
        result = self.run_analysis(approvals=self.approval())
        self.assertEqual(result['path']['completeness_ratio'], 1)
        self.assertIn('User message 42', md(result, 'en'))

    def test_direct_approval(self):
        row = self.data['problems'][0]
        row['solutions'] = row.pop('dilemma')['alternatives']
        row['direct_search_exhausted'] = False
        self.gate = direct_gate(knowledge_snapshot(self.data))
        self.binding = self.run_analysis()['audit_binding']
        self.assertEqual(self.run_analysis(approvals=self.approval())['path']['completeness_ratio'], 1)

    def test_t42_missing_option(self):
        with self.assertRaisesRegex(ValueError, 'adequate'):
            self.run_analysis(approvals=self.approval(approved_option='fake'))

    def test_t43_inadequate(self):
        self.options[0]['feasibility'] = 'impossible'
        self.binding = self.run_analysis()['audit_binding']
        with self.assertRaisesRegex(ValueError, 'adequate'):
            self.run_analysis(approvals=self.approval())

    def test_approval_unknown_competitor(self):
        self.options[1]['feasibility'] = 'unknown'
        self.binding = self.run_analysis()['audit_binding']
        with self.assertRaisesRegex(ValueError, 'competitor'):
            self.run_analysis(approvals=self.approval())

    def add_problem(self, pid):
        row = deepcopy(self.data['problems'][0])
        row['id'] = pid
        for option in row['dilemma']['alternatives']:
            option['id'] += pid
        self.data['problems'].append(row)
        self.gate = direct_gate(knowledge_snapshot(self.data))
        self.binding = self.run_analysis()['audit_binding']
        return row

    def test_t44_wrong_problem(self):
        other = self.add_problem('OTHER')
        with self.assertRaisesRegex(ValueError, 'active case'):
            self.run_analysis(approvals=self.approval(approved_option=other['dilemma']['alternatives'][0]['id']))

    def test_t45_keep_all(self):
        row = self.run_analysis(approvals=self.approval())['problems'][0]
        self.assertEqual(row['dilemma']['alternatives'], self.options)

    def test_t46_undocumented(self):
        with self.assertRaisesRegex(ValueError, 'human source'):
            self.run_analysis(approvals=self.approval(source=' '))

    def test_t47_stale_approval(self):
        approval = self.approval()
        self.options[0]['evidence'] += ' amended'
        with self.assertRaisesRegex(ValueError, 'binding'):
            self.run_analysis(approvals=approval)

    def test_t48_empty(self):
        direct = knowledge_snapshot(self.data)
        row = direct['problems'][0]
        row['solutions'] = []
        row.pop('knowledge_attempts')
        self.assertEqual(direct_gate(direct)['routes'][self.pid], 'pending')

    def test_t49_unsubstantiated(self):
        direct = knowledge_snapshot(self.data)
        direct['problems'][0]['knowledge_attempts'] = [{'source': 'generic'}]
        self.assertEqual(direct_gate(direct)['routes'][self.pid], 'pending')

    def test_t50_documented_no_options(self):
        direct = knowledge_snapshot(self.data)
        row = direct['problems'][0]
        row['solutions'] = []
        row['knowledge_attempts'][0].update(outcome='no_options', option_ids=[])
        self.assertEqual(direct_gate(direct)['dilemma_candidates'], [self.pid])

    def test_t51_bypass(self):
        self.data['problems'][0].pop('knowledge_attempts')
        self.gate = direct_gate(knowledge_snapshot(self.data))
        with self.assertRaisesRegex(ValueError, 'outside the gate'):
            self.run_analysis()

    def resolved_edges(self, count):
        for i in range(1, count):
            self.add_problem(f'P-{i + 10}')
        records = []
        endpoints = []
        for row in self.data['problems']:
            pid = row['id']
            oid = row['dilemma']['alternatives'][0]['id']
            records.append(dict(problem_id=pid, approved_option=oid, source='Decision 42'))
            endpoints.append(dict(problem_id=pid, option_id=oid))
        edges = [dict(left=left, right=right, evidence='Shared resource capacity review')
                 for left, right in zip(endpoints, endpoints[1:])]
        return self.run_analysis(approvals=dict(binding=self.binding, approvals=records),
                                 conflicts=dict(binding=self.binding, conflicts=edges)), edges

    def test_t52_pair(self):
        result, edges = self.resolved_edges(2)
        self.assertEqual(result['path']['integrity']['selected_conflicts'], edges)

    def test_t53_chain(self):
        result, edges = self.resolved_edges(3)
        self.assertEqual(len(edges), 2)
        self.assertEqual(result['path']['integrity']['selected_conflicts'], edges)

    def test_t54_unverified(self):
        self.assertEqual(self.run_analysis()['path']['integrity']['status'], 'compatibility_unverified')

    def test_t55_conflict_at_q1(self):
        result, _ = self.resolved_edges(2)
        self.assertEqual(result['path']['completeness_ratio'], 1)
        self.assertEqual(result['path']['integrity']['status'], 'conflict_detected')
        self.assertIn('documented conflicts', md(result, 'en'))

    def test_t56_gate_tamper(self):
        self.data['problems'][0]['knowledge_attempts'][0]['source'] += ' amended'
        with self.assertRaisesRegex(ValueError, 'gate does not match'):
            self.run_analysis()

    def test_t62_language(self):
        result = self.run_analysis()
        self.assertIn('Path integrity', md(result, 'en'))
        self.assertIn('سلامة المسار', md(result, 'ar'))
        self.assertEqual(result, self.run_analysis())
        # Equivalent required facts, expressed with different narrative strings.
        for row in self.data['problems']:
            translated = {key: f'Requirement {i}' for i, key in enumerate(row['requirements'], 1)}
            row['requirements'] = list(translated.values())
            row['description'] = 'Equivalent scenario'
            for option in row['solutions'] + row['dilemma']['alternatives']:
                option['coverage'] = {translated[key]: state for key, state in option['coverage'].items()}
        self.gate = direct_gate(knowledge_snapshot(self.data))
        equivalent = self.run_analysis()
        self.assertEqual(result['summary'], equivalent['summary'])
        self.assertEqual(result['dilemma_order'], equivalent['dilemma_order'])
        self.assertEqual(result['path'], equivalent['path'])

    def test_t64_determinism(self):
        self.assertEqual(self.run_analysis(approvals=self.approval()), self.run_analysis(approvals=self.approval()))
