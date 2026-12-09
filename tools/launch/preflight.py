"""Pre-flight checks and sealing for one sprint-bench attempt (docs/PROTOCOL.md).

Every check runs through the same wall the solver will run in, so "the compiler works"
means it works where the solver is. A cell is refused when any check fails.
"""
from __future__ import annotations

import hashlib
import json
import re
import shlex
import shutil
import subprocess
import sys
from dataclasses import dataclass, field
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / 'scoring'))
from revised_scores import package_identity  # noqa: E402

VERSION = r'(\d+\.\d+(?:\.\d+)?)'
CHECK_EXIT = {0: 'pass', 1: 'fail', 123: 'hold', 124: 'timeout'}
DENIAL = re.compile(r'Operation not permitted|Permission denied|sandbox.*den(y|ied)|not allowed', re.I)


class Refused(Exception):
    """The cell is not launched: a pre-flight check failed."""


@dataclass
class Packet:
    tier: str
    slot: str
    language: str
    exact_pin: str
    brief: Path
    base: Path
    done_when: str
    owned: list[str]
    spec: dict = field(default_factory=dict)

    @classmethod
    def load(cls, brief: Path, tier: str) -> 'Packet':
        brief = brief.resolve()
        meta, pin = package_identity(brief)
        body = brief.read_text(encoding='utf-8')
        done = re.search(r'^DONE-WHEN: (.+)$', body, re.M)
        spec_path = brief.with_suffix('.base') / 'tests' / 'check.json'
        spec = json.loads(spec_path.read_text()) if spec_path.is_file() else {}
        return cls(tier=tier, slot=meta['slot'], language=meta['language'], exact_pin=pin, brief=brief,
                   base=brief.with_suffix('.base'), done_when=done[1].strip() if done else '',
                   owned=[p for p in re.split(r'[,\s]+', meta.get('owned', '')) if p], spec=spec)


class Wall:
    """Runs an argv inside the solver's sandbox. prefix is the lane's wall command, with
    {work} standing for the attempt's work directory, e.g.
    'nova-sandbox run --write {work} --netDeny --'  or  'bwrap ... --chdir {work} --'."""

    def __init__(self, prefix: str, work: Path):
        if not prefix.strip():
            raise Refused('no wall: every attempt runs inside a sandbox')
        self.prefix = [part.replace('{work}', str(work)) for part in shlex.split(prefix)]
        self.work = work

    def run(self, argv, timeout=600):
        try:
            done = subprocess.run(self.prefix + list(argv), cwd=self.work, capture_output=True,
                                  text=True, errors='replace', timeout=timeout)
        except FileNotFoundError as exc:
            return 127, str(exc)
        except subprocess.TimeoutExpired:
            return None, f'timed out at {timeout}s'
        return done.returncode, done.stdout + done.stderr


def prepare_work(packet: Packet, work: Path, sdk_docs: Path | None) -> None:
    """A fresh directory holding only this card: the brief, the starter (with tests/) and the docs."""
    if work.exists():
        raise Refused(f'work directory {work} already exists: an attempt starts cold in a new one')
    shutil.copytree(packet.base, work, symlinks=False)
    shutil.copy2(packet.brief, work / 'CARD.md')
    if sdk_docs:
        shutil.copytree(sdk_docs, work / 'sdk-docs')
        # The copy keeps the source's modes; a read-only docs tree would make the attempt undeletable
        # (the pre-flight scratch is removed after the checks), so the copy is made owner-writable.
        for p in [work / 'sdk-docs', *(work / 'sdk-docs').rglob('*')]:
            if not p.is_symlink():
                p.chmod(p.stat().st_mode | 0o200)


def toolchain_versions(packet: Packet, wall) -> dict:
    """Each probe from tests/check.json, run inside the wall; the version it prints."""
    probes = packet.spec.get('toolchain') or []
    versions = {}
    for probe in probes + [{'cmd': ['python3', '--version']}]:
        rc, out = wall.run(probe['cmd'], timeout=120)
        found = re.search(probe.get('pattern') or VERSION, out or '')
        if rc != 0 or not found:
            raise Refused(f'toolchain: {" ".join(probe["cmd"])} does not run inside the wall '
                          f'(exit {rc}): {(out or "").strip()[:200]}')
        version = found.group(1)
        if 'min' in probe and version_key(version) < version_key(probe['min']):
            raise Refused(f'toolchain: {probe["cmd"][0]} {version} is older than {probe["min"]}')
        if not re.fullmatch(r'\d+(\.\d+)+.*', version):
            # a probe that proves the tool runs but prints no number: pin the binary instead
            version = binary_digest(probe['cmd'][0], wall)
        versions[probe['cmd'][0]] = version
    return versions


def version_key(text: str) -> tuple:
    """Numeric components in order: 1.26.10 -> (1, 26, 10); odin's dev-2026-11 and 2026.11 -> (2026, 11)."""
    return tuple(int(x) for x in re.findall(r'\d+', text))


def binary_digest(tool, wall) -> str:
    code = ('import hashlib,shutil,sys; p=shutil.which(sys.argv[1]); '
            'print(hashlib.sha256(open(p,"rb").read()).hexdigest() if p else "")')
    rc, out = wall.run(['python3', '-c', code, tool], timeout=120)
    digest = (out or '').strip()
    if rc != 0 or not re.fullmatch(r'[0-9a-f]{64}', digest):
        raise Refused(f'toolchain: {tool} prints no version and its binary cannot be hashed in the wall')
    return 'sha256:' + digest


def check_packet(packet: Packet, work: Path) -> None:
    tests = work / 'tests'
    if not tests.is_dir() or not any(tests.iterdir()):
        raise Refused('packet: tests/ is missing or empty')
    if packet.done_when.startswith('python3 tests/check.py') and not (tests / 'check.py').is_file():
        raise Refused('packet: the checker tests/check.py is missing')
    if not packet.done_when:
        raise Refused('packet: the brief has no DONE-WHEN check')
    if not (work / 'CARD.md').is_file():
        raise Refused('packet: the brief is missing')
    missing = [p for p in packet.owned if not (work / p).exists()]
    if missing:
        raise Refused(f'packet: starter files missing: {missing}')


def check_runs_in_wall(packet: Packet, wall) -> str:
    """The solver's own check, run on the starter inside the wall, must reach a verdict:
    this proves the build, the run and the checker all work where the solver works."""
    rc, out = wall.run(shlex.split(packet.done_when), timeout=1800)
    if rc is None:
        raise Refused(f'checks: the gate on the starter {out} inside the wall')
    verdict = CHECK_EXIT.get(rc)
    if verdict not in ('pass', 'fail') or (DENIAL.search(out or '') and verdict != 'pass'):
        raise Refused(f'checks: the gate cannot run inside the wall (exit {rc}): '
                      f'{(out or "").strip().splitlines()[-1:] }')
    return verdict


TEMP_PROBE = """set -e
d=$(mktemp -d)
cat > "$d/f" <<'E'
heredoc
E
grep -q heredoc "$d/f"
if command -v zsh >/dev/null 2>&1; then zsh -fc 'cat > "$1/g" <<'"'"'E'"'"'
heredoc
E
grep -q heredoc "$1/g"' zsh "$d"; fi
python3 -c 'import tempfile; f = tempfile.NamedTemporaryFile(); f.write(b"x"); f.flush(); f.close()'
rm -rf "$d"
echo TEMP-OK"""


def check_temp_writable(wall) -> None:
    """The solver's shells and tools need a writable temp directory inside the wall: a heredoc (sh, and zsh, which
    uses TMPPREFIX rather than TMPDIR), mktemp and a python tempfile must all work there."""
    rc, out = wall.run(['/bin/sh', '-c', TEMP_PROBE], timeout=120)
    if rc != 0 or 'TEMP-OK' not in (out or ''):
        raise Refused(f'temp: the wall has no writable temp directory (heredoc / mktemp / tempfile failed, exit {rc}): '
                      f'{(out or "").strip()[-200:]}')


def check_isolated(wall, forbidden) -> None:
    """Nothing outside this card is reachable: other cards, the solutions archive, the bench repo."""
    paths = [str(p) for p in forbidden]
    if not paths:
        return
    probe = ['python3', '-c', 'import os,sys; sys.exit(3 if any(os.path.exists(p) for p in sys.argv[1:]) else 0)']
    rc, out = wall.run(probe + paths, timeout=60)
    if rc == 3:
        raise Refused(f'isolation: the wall exposes paths outside this card: {paths}')
    if rc != 0:
        raise Refused(f'isolation: probe did not run inside the wall (exit {rc}): {(out or "").strip()[:200]}')


def check_sdk_docs(packet: Packet, work: Path, required) -> None:
    if packet.language in required:
        docs = work / 'sdk-docs'
        if not docs.is_dir() or not any(docs.rglob('*')):
            raise Refused(f'docs: {packet.language} cards need its SDK docs (--sdk-docs)')


def file_hashes(directory: Path, names) -> dict:
    return {n: hashlib.sha256((directory / n).read_bytes()).hexdigest()
            for n in names if (directory / n).is_file()}


def seal(work: Path, owned, sealed: Path) -> dict:
    """Copy the solver's files as raw bytes and prove the copy hash-equals the original."""
    source = file_hashes(work, owned)
    for name in source:
        target = sealed / name
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes((work / name).read_bytes())
    copied = file_hashes(sealed, owned)
    if copied != source:
        raise RuntimeError('seal: the sealed bytes differ from the solver\'s files')
    return {'source_sha256': source, 'sealed_sha256': copied, 'seal_check': 'match'}
