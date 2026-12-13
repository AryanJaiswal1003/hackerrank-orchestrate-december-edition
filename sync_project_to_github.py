"""Copy project files to the private publication checkout after secret screening."""
from pathlib import Path
import json
import re
import shutil
import zipfile
import io

ROOT = Path(__file__).resolve().parent
DEST = ROOT / 'github-publication'
EXCLUDED_DIRS = {'.git', 'github-publication', '__pycache__', '.pytest_cache', '.cache', '.venv', 'node_modules'}
SENSITIVE_NAMES = {'.env', 'auth.json', 'credentials.json', 'config.toml'}
PATTERNS = [
    re.compile(rb'\bsk-[A-Za-z0-9_-]{24,}\b'),
    re.compile(rb'\bgh[pousr]_[A-Za-z0-9]{30,}\b'),
    re.compile(rb'\bgithub_pat_[A-Za-z0-9_]{40,}\b'),
    re.compile(rb'\bAKIA[0-9A-Z]{16}\b'),
    re.compile(rb'-----BEGIN (?:RSA |OPENSSH |EC )?PRIVATE KEY-----'),
]
secrets = []
env = ROOT / '.env'
if env.exists():
    for line in env.read_text(encoding='utf-8', errors='replace').splitlines():
        key, sep, value = line.partition('=')
        if sep and re.search(r'(?:API_KEY|TOKEN|SECRET|PASSWORD)', key, re.I):
            value = value.strip().strip('"\'')
            if len(value) >= 12:
                secrets.append(value.encode())

def sensitive_name(name):
    name = Path(name.replace('\\', '/')).name.lower()
    return name in SENSITIVE_NAMES or name.endswith(('.pem', '.key', '.p12', '.pfx'))

def inspect(payload, label, depth=0):
    if any(secret in payload for secret in secrets) or any(p.search(payload) for p in PATTERNS):
        return f'{label}: credential-like content'
    if depth < 3 and payload.startswith(b'PK\x03\x04'):
        try:
            with zipfile.ZipFile(io.BytesIO(payload)) as z:
                for info in z.infolist():
                    if info.is_dir():
                        continue
                    if sensitive_name(info.filename):
                        return f'{label}: sensitive archive member {info.filename}'
                    finding = inspect(z.read(info), f'{label}!{info.filename}', depth + 1)
                    if finding:
                        return finding
        except (zipfile.BadZipFile, RuntimeError, OSError):
            return f'{label}: archive could not be screened'
    return None

copied = 0
blocked = []
for source in ROOT.rglob('*'):
    rel = source.relative_to(ROOT)
    if not source.is_file() or any(part in EXCLUDED_DIRS for part in rel.parts):
        continue
    if rel.as_posix() in {'README.md', '.gitignore', 'sync_project_to_github.py'}:
        continue
    if sensitive_name(source.name) or source.suffix.lower() in {'.pyc', '.pyo'}:
        if sensitive_name(source.name):
            blocked.append(f'{rel.as_posix()}: sensitive filename')
        continue
    finding = inspect(source.read_bytes(), rel.as_posix())
    if finding:
        blocked.append(finding)
        continue
    target = DEST / rel
    target.parent.mkdir(parents=True, exist_ok=True)
    shutil.copy2(source, target)
    copied += 1
print(json.dumps({'copied': copied, 'excluded_sensitive_or_flagged': blocked}, indent=2))
