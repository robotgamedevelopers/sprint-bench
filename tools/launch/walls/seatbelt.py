#!/usr/bin/env python3
"""A macOS kernel wall for tools/launch/launch.py --wall: nova-sandbox's own darwin profile, filled here.

    --wall 'python3 tools/launch/walls/seatbelt.py --attempt {work} --read <toolchain dir> --env-file <lane.env>
            [--login <auth file> --login-to <relative path in the attempt home>] --'

The attempt directory is the parent of {work} (launch.py's --out): it is the only write grant, and the solver's
HOME, TMPDIR and per-run harness home live in it. Reads are an allow-list: the system roots nova-sandbox grants
(darwinRoots in nova-tools tools/sandbox/profile.go, template darwin.sb.tmpl), each --read, and the attempt.
Network: IP only plus DNS, no unix socket anywhere (as nexus_sandbox under an AI's outer wall).

--env-file: KEY=VALUE lines, with ${ATTEMPT} and ${HOME} (the attempt home) expanded; it sets PATH and the
toolchain caches. SSH_AUTH_SOCK is always removed.
--login: copied into the attempt home only for a command that runs the harness (argv carries `codex-exec`), and the
whole harness home is deleted when the command ends, pass or fail; its session logs are moved to
<attempt>/records/ first. Never copied into a pre-flight probe.
"""
from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
from pathlib import Path

ROOTS = ["/usr", "/bin", "/sbin", "/opt/homebrew", "/opt/local",
         "/System/Library", "/System/Cryptexes", "/System/Volumes/Preboot/Cryptexes", "/System/iOSSupport",
         "/System/DriverKit", "/Library/Developer", "/Library/Frameworks", "/Library/Apple", "/Library/Java",
         "/Library/Preferences/com.apple.dt.Xcode.plist", "/private/etc", "/private/var/select",
         "/private/var/db/timezone", "/dev"]
HEAD = """(version 1)
(deny default (with no-report))
(allow process-exec* process-fork)
(allow signal (target self) (target children))
(allow sysctl-read)
(allow mach-lookup
  (global-name "com.apple.system.opendirectoryd.libinfo")
  (global-name "com.apple.SecurityServer")
  (global-name "com.apple.system.logger")
  (global-name "com.apple.trustd.agent"))
(allow file-read* (literal "/") (literal "/etc") (literal "/tmp") (literal "/var"))
(allow file-read* (literal "/var/db/xcode_select_link") (literal "/private/var/db/xcode_select_link"))
"""
META = """(allow file-read-metadata (literal "/System") (literal "/System/Volumes") (literal "/System/Volumes/Preboot")
  (literal "/Library") (literal "/opt") (literal "/private") (literal "/private/var") (literal "/private/var/db"))
"""
TAIL = """(allow file-write* (literal "/dev/null") (literal "/dev/tty"))
(allow network-outbound (remote ip) (literal "/private/var/run/mDNSResponder"))
"""
BAD = set('"\\()')


def ancestors(paths):
    out = set()
    for p in paths:
        d = os.path.dirname(os.path.normpath(p))
        while os.path.dirname(d) != d:
            out.add(d); d = os.path.dirname(d)
    return sorted(out)


def profile(reads, writes):
    for p in reads + writes:
        if BAD & set(p):
            raise SystemExit(f'seatbelt: refused path with a profile metacharacter: {p}')
    lines = [HEAD] + [f'(allow file-read* (subpath "{r}"))' for r in ROOTS] + [META]
    lines += [f'(allow file-read-metadata (literal "{d}"))' for d in ancestors(reads + writes)]
    lines += [f'(allow file-read* (subpath (param "READ{i}")))' for i in range(len(reads))]
    lines += [f'(allow file-read* file-write* (subpath (param "WRITE{i}")))' for i in range(len(writes))]
    lines += [TAIL]
    params = [f'READ{i}={r}' for i, r in enumerate(reads)] + [f'WRITE{i}={w}' for i, w in enumerate(writes)]
    return '\n'.join(lines), params


def wall_env(home: Path, tmp: Path, env_text: str) -> dict:
    """The solver's environment: HOME and every temp path inside the attempt. TMPDIR serves python, bash, the JDK,
    go, cargo, node and dotnet; TMP and TEMP the rest; TMPPREFIX is where zsh writes heredocs (it ignores TMPDIR, and
    its default /tmp/zsh is outside the wall). Then the lane's KEY=VALUE lines; SSH_AUTH_SOCK is always removed."""
    env = {'HOME': str(home), 'TMPDIR': str(tmp) + '/', 'TMP': str(tmp), 'TEMP': str(tmp), 'TMPPREFIX': str(tmp / 'zsh'),
           'LANG': 'en_US.UTF-8', 'USER': os.environ.get('USER', 'solver')}
    for line in env_text.splitlines():
        if line.strip() and not line.lstrip().startswith('#'):
            k, _, v = line.partition('=')
            env[k.strip()] = v.strip().replace('${ATTEMPT}', str(home.parent)).replace('${HOME}', str(home))
    for k in ('TMPDIR', 'TMP', 'TEMP', 'TMPPREFIX'):
        if not env[k].startswith(str(tmp)):
            raise SystemExit(f'seatbelt: {k} must stay inside the attempt ({env[k]})')
    env.pop('SSH_AUTH_SOCK', None)
    return env


def main(argv):
    if '--' not in argv:
        raise SystemExit('seatbelt: usage: seatbelt.py --attempt <work> --read <dir> ... -- <command>')
    cut = argv.index('--')
    ap = argparse.ArgumentParser()
    ap.add_argument('--attempt', required=True)
    ap.add_argument('--read', action='append', default=[])
    ap.add_argument('--env-file', required=True)
    ap.add_argument('--login')
    ap.add_argument('--login-to', default='.codex/auth.json')
    ap.add_argument('--seed', action='append', default=[], help='SRC=DEST: copy a read-only cache to <attempt home>/DEST once')
    a = ap.parse_args(argv[:cut])
    command = argv[cut + 1:]
    attempt = Path(os.path.realpath(a.attempt)).parent
    home = attempt / 'home'
    tmp = Path(os.path.realpath(attempt / 'tmp')) if (attempt / 'tmp').exists() else attempt / 'tmp'
    home.mkdir(exist_ok=True); tmp.mkdir(exist_ok=True)
    reads = [os.path.realpath(r) for r in a.read]
    for seed in a.seed:
        src, _, dest = seed.partition('=')
        if not (home / dest).exists():
            shutil.copytree(src, home / dest)
            for p in [home / dest, *(home / dest).rglob('*')]:
                p.chmod(p.stat().st_mode | 0o200)
    text, params = profile(reads, [str(attempt)])
    env = wall_env(home, tmp, Path(a.env_file).read_text())
    harness_home = None
    runs_harness = bool(a.login) and 'codex-exec' in command  # the codex adapter's marker argument
    if runs_harness:
        target = home / a.login_to
        harness_home = target.parent
        harness_home.mkdir(parents=True, exist_ok=True)
        shutil.copyfile(a.login, target); target.chmod(0o600)
        env.setdefault('CODEX_HOME', str(harness_home))
    full = ['/usr/bin/sandbox-exec', '-p', text] + [x for p in params for x in ('-D', p)] + command
    try:
        rc = subprocess.run(full, env=env, cwd=os.getcwd()).returncode
    finally:
        if harness_home is not None:
            keep = attempt / 'records'
            sessions = harness_home / 'sessions'
            if sessions.is_dir():
                keep.mkdir(exist_ok=True)
                for f in sessions.rglob('rollout-*.jsonl'):
                    shutil.copyfile(f, keep / f.name)
            shutil.rmtree(harness_home, ignore_errors=True)
            if harness_home.exists():
                print('seatbelt: could not delete the harness home', harness_home, file=sys.stderr); rc = rc or 70
    return rc


if __name__ == '__main__':
    sys.exit(main(sys.argv[1:]))
