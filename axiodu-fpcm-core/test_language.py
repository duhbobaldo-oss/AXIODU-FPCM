import unittest
from engine import analyze, md
from test_engine import BASE


class Languages(unittest.TestCase):
    def test_bilingual_reports(self):
        result = analyze(BASE)
        for lang, heading in [('en', '## 1. Problems'), ('ar', '## 1. المشكلات')]:
            report = md(result, lang)
            self.assertIn(heading, report)
            self.assertEqual(report.count('## '), 6)
            self.assertIn('q = 0.0', report)
            self.assertEqual(result, analyze(BASE))
