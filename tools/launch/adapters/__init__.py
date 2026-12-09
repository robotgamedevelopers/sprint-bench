"""Harness adapters: the only per-harness code in the launcher.

An adapter turns a pinned launch into an argv and says whether that argv keeps the
protocol (explicit model and effort, cold, checks allowed). Add one per harness
(codex, claude, opencode, a lane's own driver) by subclassing Adapter and adding it
to ADAPTERS; the pre-flight checks and sealing stay shared in preflight.py.
"""
from __future__ import annotations

import shlex
import subprocess

from preflight import Refused

# Tokens that make an attempt warm or forbid the solver from running checks.
WARM = ('--resume', '--continue', 'resume', '--session-id', '--fork-session')
NO_CHECKS = ('read-only', '--disallowedTools', '--disallowed-tools', '--no-tools', '--no-exec',
             '--deny-shell', 'approval=never-run')


class Adapter:
    name = 'base'

    def __init__(self, options: dict):
        self.options = options

    def version(self) -> str:
        """The harness's version string, for the receipt."""
        raise NotImplementedError

    def argv(self, launch: dict) -> list[str]:
        """The harness command for this launch: launch has model (requested id), effort,
        prompt (path to CARD.md), work (the solver's directory)."""
        raise NotImplementedError

    def check(self, argv: list[str], launch: dict) -> None:
        """Refuse an argv that breaks the protocol."""
        if launch['model'] not in argv or launch['effort'] not in ' '.join(argv):
            raise Refused('attribution: the harness argv must name the model and the effort explicitly')
        if any(token in WARM for token in argv):
            raise Refused('cold: the harness argv resumes or shares a session')
        joined = ' '.join(argv)
        if any(token in joined for token in NO_CHECKS):
            raise Refused('checks: the harness argv forbids the solver from running its checks')

    def interruption(self, rc, output: str) -> str:
        """'' for an attempt that ended on its own, else 'usage-limit: ...' or 'driver-restart: ...'."""
        return ''


class Command(Adapter):
    """A lane's own command: --harness-command with {model}, {effort}, {prompt} and {work}."""
    name = 'command'

    def version(self) -> str:
        probe = self.options.get('harness_version_command')
        if not probe:
            raise Refused('attribution: --harness-version-command is required for the command adapter')
        done = subprocess.run(shlex.split(probe), capture_output=True, text=True)
        text = (done.stdout + done.stderr).strip()
        if done.returncode or not text:
            raise Refused(f'attribution: {probe} printed no version (exit {done.returncode})')
        return text.splitlines()[0]

    def argv(self, launch: dict) -> list[str]:
        template = self.options.get('harness_command') or ''
        if '{model}' not in template or '{effort}' not in template:
            raise Refused('attribution: --harness-command must contain {model} and {effort}')
        return [part.format(**launch) for part in shlex.split(template)]


ADAPTERS = {cls.name: cls for cls in (Command,)}


from adapters.codex import Codex  # noqa: E402

ADAPTERS[Codex.name] = Codex
