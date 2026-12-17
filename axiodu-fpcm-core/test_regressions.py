import copy
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

from engine import analyze, md
from test_engine import BASE


ROOT = Path(__file__).resolve().parent


class TestRegressions(unittest.TestCase):
    def test_completeness_uses_all_problems_and_empty_is_undefined(self):
        data = copy.deepcopy(BASE)
        solved = copy.deepcopy(data['problems'][0])
        solved['id'] = 'P-02'
        solved['solutions'][0].update(feasibility='possible', risk='low')
        solved['solutions'][0]['coverage'] = dict.fromkeys(solved['requirements'], 'met')
        data['problems'].append(solved)
        result = analyze(data)
        self.assertEqual(result['summary']['completeness_ratio'], 0.5)
        self.assertEqual(result['path']['completeness_ratio'], 0.5)
        self.assertEqual(result['path']['status'], 'incomplete')
        self.assertIn('0.5', md(result))
        data['problems'] = [solved]
        self.assertEqual(analyze(data)['path']['completeness_ratio'], 1)
        data['problems'] = []
        self.assertIsNone(analyze(data)['path']['completeness_ratio'])

    def test_unhashable_enum_values_raise_value_error(self):
        for value in ([], {}):
            for field in ('priority', 'dilemma.priority', 'feasibility', 'risk', 'coverage'):
                with self.subTest(value=value, field=field):
                    data = copy.deepcopy(BASE)
                    problem = data['problems'][0]
                    option = problem['solutions'][0]
                    if field == 'priority':
                        problem[field] = value
                    elif field == 'dilemma.priority':
                        problem['dilemma']['priority'] = value
                    elif field == 'coverage':
                        option[field][problem['requirements'][0]] = value
                    else:
                        option[field] = value
                    with self.assertRaises(ValueError):
                        analyze(data)

    def test_padded_duplicates_are_rejected(self):
        for kind in ('problems', 'solutions', 'alternatives', 'requirements'):
            with self.subTest(kind=kind):
                data = copy.deepcopy(BASE)
                problem = data['problems'][0]
                if kind == 'requirements':
                    req = problem[kind][0]
                    problem[kind].append(f' {req} ')
                    for option in problem['solutions'] + problem['dilemma']['alternatives']:
                        option['coverage'][f' {req} '] = option['coverage'][req]
                else:
                    seq = {'problems': data['problems'], 'solutions': problem['solutions'],
                           'alternatives': problem['dilemma']['alternatives']}[kind]
                    duplicate = copy.deepcopy(seq[0])
                    duplicate['id'] = f" {duplicate['id']} "
                    seq.append(duplicate)
                with self.assertRaises(ValueError):
                    analyze(data)

    def test_exhaustion_evidence_is_text_even_if_not_exhausted(self):
        data = copy.deepcopy(BASE)
        data['problems'][0].update(direct_search_exhausted=False, exhaustion_evidence=42)
        with self.assertRaises(ValueError):
            analyze(data)

    def test_report_indexes_dilemmas_in_one_iteration(self):
        class CountRows(list):
            iterations = 0

            def __iter__(self):
                self.iterations += 1
                return super().__iter__()

        data = copy.deepcopy(BASE)
        data['problems'] = [dict(data['problems'][0], id=f'P-{i:03}') for i in range(100)]
        result = analyze(data)
        rows = CountRows(result['problems'])
        result['problems'] = rows
        report = md(result)
        self.assertIn('P-099', report)
        self.assertLessEqual(rows.iterations, 5)

    def test_windows_line_endings_and_pipes_in_markdown(self):
        data = copy.deepcopy(BASE)
        data['problems'][0]['description'] = 'one\r\ntwo\rthree\nfour|five'
        report = md(analyze(data))
        self.assertNotIn('\r', report)
        self.assertIn(r'one two three four\|five', report)

    def test_outputs_are_detached_in_both_directions(self):
        data = copy.deepcopy(BASE)
        result = analyze(data)
        problem = data['problems'][0]
        row = result['problems'][0]
        problem['requirements'].append('extra')
        self.assertNotIn('extra', row['requirements'])
        row['solutions'][0]['coverage'].clear()
        self.assertTrue(problem['solutions'][0]['coverage'])
        row['dilemma']['alternatives'][0]['coverage'].clear()
        self.assertTrue(problem['dilemma']['alternatives'][0]['coverage'])

    def test_cli_rejects_io_aliases_duplicate_keys_and_write_errors(self):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp)
            source = path / 'مدخل.json'
            alias = path / 'alias.json'
            original = json.dumps(BASE, ensure_ascii=False).encode('utf-8-sig')
            source.write_bytes(original)
            try:
                os.link(source, alias)
            except PermissionError:
                alias = source
            duplicate = path / 'duplicate.json'
            duplicate.write_text('{"scope":"first","scope":"second","problems":[]}', encoding='utf-8')
            for input_path, flags in (
                (source, ['--report', str(source)]),
                (source, ['--json-out', str(alias)]),
                (source, ['--json-out', str(path / 'out'), '--report', str(path / 'out')]),
                (source, ['--report', str(path / 'missing' / 'report.md')]),
                (duplicate, []),
            ):
                with self.subTest(flags=flags, input_path=input_path):
                    run = subprocess.run([sys.executable, str(ROOT / 'engine.py'), '--replay', str(input_path), *flags],
                                         capture_output=True)
                    self.assertEqual(run.returncode, 2, run.stderr)
                    self.assertNotIn(b'Traceback', run.stderr)
                    self.assertEqual(source.read_bytes(), original)
            report = path / 'تقرير.md'
            run = subprocess.run([sys.executable, str(ROOT / 'engine.py'), '--replay', str(source), '--report', str(report)],
                                 capture_output=True)
            self.assertEqual(run.returncode, 0, run.stderr)
            self.assertIn('المشكلات', report.read_text(encoding='utf-8'))
