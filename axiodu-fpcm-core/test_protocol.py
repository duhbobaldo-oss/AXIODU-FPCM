import copy
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from test_engine import BASE


ENGINE = Path(__file__).with_name('engine.py').resolve()


class TestProtocol(unittest.TestCase):
    def test_gate_round_trip_and_input_tampering(self):
        full = copy.deepcopy(BASE)
        knowledge = copy.deepcopy(full)
        knowledge['problems'][0].pop('dilemma')
        pending = dict(knowledge['problems'][0], id='P-02', direct_search_exhausted=False)
        knowledge['problems'].append(pending)
        full['problems'].append(copy.deepcopy(pending))
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            source, final, gate = (root / name for name in ('direct.json', 'final.json', 'gate.json'))

            def invoke(path, *args, data):
                path.write_text(json.dumps(data), encoding='utf-8')
                return subprocess.run([sys.executable, str(ENGINE), str(path), *map(str, args)],
                                      capture_output=True)

            denied = invoke(final, '--classify-direct', data=full)
            self.assertEqual(denied.returncode, 2)
            self.assertEqual(invoke(final, data=full).returncode, 2)
            first = invoke(source, '--classify-direct', '--json-out', gate, data=knowledge)
            self.assertEqual(first.returncode, 0, first.stderr)
            snapshot = json.loads(gate.read_bytes())
            self.assertEqual(snapshot['dilemma_candidates'], ['P-01'])
            self.assertEqual(snapshot['routes'], {'P-01': 'dilemma', 'P-02': 'pending'})

            full['problems'][0]['solutions'][0]['risk'] = 'low'
            final_run = invoke(final, '--gate', gate, data=full)
            self.assertEqual(final_run.returncode, 0, final_run.stderr)
            self.assertEqual(json.loads(final_run.stdout)['dilemma_order'], ['P-01'])
            full['problems'][1]['dilemma'] = copy.deepcopy(full['problems'][0]['dilemma'])
            self.assertEqual(invoke(final, '--gate', gate, data=full).returncode, 2)
            full['problems'][1].pop('dilemma')
            full['problems'][0]['exhaustion_evidence'] += ' altered'
            self.assertEqual(invoke(final, '--gate', gate, data=full).returncode, 2)

    def test_multiple_adequate_options_are_not_ranked_in_operational_path(self):
        full = copy.deepcopy(BASE)
        problem = full['problems'][0]
        for option, risk in zip(problem['dilemma']['alternatives'], ('low', 'high')):
            option.update(feasibility='possible', risk=risk, coverage=dict.fromkeys(problem['requirements'], 'met'))
        from engine import analyze_with_gate, direct_gate
        knowledge = copy.deepcopy(full)
        knowledge['problems'][0].pop('dilemma')
        result = analyze_with_gate(full, direct_gate(knowledge))
        self.assertIsNone(result['problems'][0]['selection'])
        self.assertEqual(result['problems'][0]['selection_reason'], 'selection_requires_approval')
        self.assertEqual(result['path']['completeness_ratio'], 0)
        self.assertIn('multiple', result['path']['note'])
        from engine import md
        self.assertIn('اختيار من المستخدم', md(result))
