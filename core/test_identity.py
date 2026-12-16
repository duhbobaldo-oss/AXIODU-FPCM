from pathlib import Path
import re
import unittest

from engine import analyze, md
from test_engine import BASE


class Identity(unittest.TestCase):
    def test_release_identity(self):
        personal = re.compile(r'\bfound(?:ed\s+by|er)\b|duh' + 'bub|du' + 'rayhim|المؤسس', re.I)
        root = Path(__file__).resolve().parents[1]
        for file in root.rglob('*'):
            if file.is_file() and file.suffix in {'.md', '.py', '.ps1', '.json', '.txt'} and file != Path(__file__).resolve():
                with self.subTest(file=file.name):
                    self.assertIsNone(personal.search(file.read_text(encoding='utf-8-sig')))
        for lang in ('ar', 'en'):
            report = md(analyze(BASE), lang)
            self.assertIn('Developed, presented and published by AXIODU', report)
            self.assertIsNone(personal.search(report))
