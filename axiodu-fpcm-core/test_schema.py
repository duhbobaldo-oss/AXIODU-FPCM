import copy
import json
from pathlib import Path
import unittest

from engine import analyze
from test_engine import BASE

try:
    from jsonschema import Draft202012Validator
except ImportError:
    Draft202012Validator = None


@unittest.skipIf(Draft202012Validator is None, 'jsonschema is needed for schema conformance tests')
class TestSchema(unittest.TestCase):
    def test_meta_schema_and_valid_example(self):
        schema = json.loads(Path(__file__).with_name('schema.json').read_text(encoding='utf-8'))
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        validator.validate(BASE)
        self.assertEqual(analyze(BASE)['summary']['dilemmas'], 1)

    def test_structural_and_cross_field_constraints(self):
        schema = json.loads(Path(__file__).with_name('schema.json').read_text(encoding='utf-8'))
        validator = Draft202012Validator(schema)
        for field, value in (('dilemma', None), ('exhaustion_evidence', '  '), ('priority', [])):
            with self.subTest(field=field):
                data = copy.deepcopy(BASE)
                data['problems'][0][field] = value
                # Dilemma presence depends on runtime evidence and its option references.
                self.assertEqual(validator.is_valid(data), field == 'dilemma')
                with self.assertRaises(ValueError):
                    analyze(data)
        data = copy.deepcopy(BASE)
        problem = data['problems'][0]
        problem['solutions'][0]['coverage'] = {'different': 'unmet'}
        with self.assertRaisesRegex(ValueError, 'coverage must include every requirement'):
            analyze(data)
