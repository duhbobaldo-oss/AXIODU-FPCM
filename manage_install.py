import argparse
import hashlib
import json
from pathlib import Path
import sys

FILES = {
    'axiodu-fpcm-core': ('engine.py', 'report.py', 'schema.json', 'MODEL.md',
                        'approvals.schema.json', 'conflicts.schema.json'),
    'axiodu-fpcm-ar': ('SKILL.md',),
    'axiodu-fpcm-en': ('SKILL.md',),
}
SOURCE = Path(__file__).resolve().parent


def fingerprint(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def manage(action, root):
    root = root.expanduser().resolve()
    manifest = root / '.axiodu-fpcm-install.json'
    if manifest.is_symlink():
        raise ValueError('Installation manifest is a symbolic link')
    owned = json.loads(manifest.read_text(encoding='utf8')) if manifest.exists() else {}
    files = {f'{name}/{file}': SOURCE / name / file
             for name, entries in FILES.items() for file in entries}
    if not isinstance(owned, dict) or not set(owned) <= files.keys():
        raise ValueError('Unexpected installation manifest')
    for name in files:
        target = root / name
        if target.is_symlink() or target.parent.is_symlink() or target.resolve() != target:
            raise ValueError(f'Unsafe symbolic link or junction: {target}')
    if action == 'uninstall':
        for name, old_hash in owned.items():
            target = root / name
            if target.is_file() and fingerprint(target) == old_hash:
                target.unlink()
            elif target.exists():
                print(f'Retained modified file: {target}', file=sys.stderr)
        manifest.unlink(missing_ok=True)
        for name in {key.split('/')[0] for key in owned}:
            folder = root / name
            if folder.is_dir() and not any(folder.iterdir()):
                folder.rmdir()
        return

    for name, source in files.items():
        target = root / name
        if target.exists():
            current = fingerprint(target)
            if current != fingerprint(source) and current != owned.get(name):
                raise ValueError(f'Existing unmanaged or modified file: {target}')

    for name, source in files.items():
        target = root / name
        if target.exists() and name not in owned:
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        content = source.read_bytes()
        target.write_bytes(content)
        owned[name] = hashlib.sha256(content).hexdigest()
    if owned:
        manifest.write_text(json.dumps(owned, indent=2), encoding='utf8')


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('action', choices=['install', 'uninstall'])
    parser.add_argument('--agent', choices=['codex', 'gemini'], default='codex')
    parser.add_argument('--skills-root', type=Path)
    args = parser.parse_args()
    if sys.version_info < (3, 10):
        sys.exit('Python 3.10 or newer is required')
    try:
        default = Path.home() / ('.agents' if args.agent == 'codex' else '.gemini') / 'skills'
        manage(args.action, args.skills_root or default)
    except (OSError, ValueError) as exc:
        sys.exit(str(exc))
