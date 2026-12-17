import hashlib
import json
import os
from pathlib import Path
import subprocess
import shutil
import sys
from tempfile import TemporaryDirectory
import unittest

ROOT = Path(__file__).resolve().parent


class Installation(unittest.TestCase):
    def test_install_run_remove(self):
        with TemporaryDirectory(prefix='fpcm-') as tmp:
            work = Path(tmp)
            skills = work / 'مهارات عربية with spaces'
            project = work / 'مشروع مستقل with spaces'
            project.mkdir()
            unrelated = skills / 'other-skill'
            unrelated.mkdir(parents=True)
            (unrelated/'SKILL.md').write_text('other skill', encoding='utf8')

            def lifecycle(action):
                if os.name == 'nt':
                    cmd = [shutil.which('pwsh') or 'powershell.exe', '-NoProfile', '-File', str(ROOT/f'{action}.ps1'), '-SkillsRoot', str(skills)]
                else:
                    cmd = ['bash', str(ROOT/f'{action}.sh'), '--skills-root', str(skills)]
                subprocess.run(cmd, check=True, cwd=project, env=dict(os.environ, PYTHON=sys.executable))

            lifecycle('install')
            lifecycle('install')
            installed = skills/'axiodu-fpcm-core'
            self.assertTrue((skills/'axiodu-fpcm-ar/SKILL.md').is_file())
            self.assertTrue((skills/'axiodu-fpcm-en/SKILL.md').is_file())
            data = json.loads((ROOT/'axiodu-fpcm-core/example.json').read_text(encoding='utf8'))
            (project/'analysis.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf8')
            for row in data['problems']:
                row.pop('dilemma', None)
            (project/'knowledge.json').write_text(json.dumps(data, ensure_ascii=False), encoding='utf8')
            def engine(*args):
                subprocess.run([sys.executable, '-B', str(installed/'engine.py'), *args],
                               check=True, cwd=project)
            engine('knowledge.json', '--classify-direct', '--json-out', 'gate.json')
            for lang in ('en', 'ar'):
                engine('analysis.json', '--gate', 'gate.json', '--lang', lang, '--report', f'{lang}.md',
                       '--json-out', f'{lang}.json')
            result = (project/'en.json').read_bytes()
            self.assertEqual(result, (project/'ar.json').read_bytes())
            expected = (ROOT/'expected-result.sha256').read_text(encoding='ascii').strip()
            self.assertEqual(hashlib.sha256(result).hexdigest(), expected)
            self.assertIn('Dilemmas', (project/'en.md').read_text(encoding='utf8'))
            self.assertIn('المعضلات', (project/'ar.md').read_text(encoding='utf8'))
            modified = skills/'axiodu-fpcm-ar/SKILL.md'
            modified.write_text('local edit', encoding='utf8')
            lifecycle('uninstall')
            self.assertFalse((installed/'engine.py').exists())
            self.assertFalse((skills/'axiodu-fpcm-en/SKILL.md').exists())
            self.assertEqual(modified.read_text(encoding='utf8'), 'local edit')
            self.assertEqual((unrelated/'SKILL.md').read_text(encoding='utf8'), 'other skill')
