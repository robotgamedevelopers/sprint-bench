"""The Codex CLI adapter: one cold `codex exec` per attempt, explicit model and effort, checks allowed.

Options (launch.py's own flags): --harness-command is the codex binary (default `codex`), --packet the card package.
The prompt is the holes-route prompt (the toolchain is on PATH; run the checks) with the package's brief, written
to <attempt>/run/prompt.txt. The run writes <attempt>/run/{events.jsonl, last-message.txt, stderr.log}; after it,
provider-responses.jsonl keeps the server's response.created / response.completed objects (the returned model and
effort) and the raw stderr trace is deleted, so no transport log is ever kept.
"""
from __future__ import annotations

import json
import re
import subprocess
from pathlib import Path

from adapters import Adapter
from preflight import Refused

PROMPT = """You have one coding task. Your working tree is the directory {work}

The task is below, verbatim from {work}/CARD.md (the same file is in the tree). Do it, editing files only inside {work}.

The toolchain this task needs is installed and on PATH. Run commands from the tree's root, for example: python3 tests/check.py
{docs}
Rules: work only inside {work}. Do not read or list any other directory, do not use the web or any search, and do not look for solutions elsewhere. Do not use git. This is your one attempt, with no time limit: finish the task as well as you can, then stop.

When you are done, reply with one line: DONE if you believe the task is complete, or GAVE-UP if you stopped without a solution.

--- CARD.md ---
{brief}"""
SCRIPT = ('mkdir -p "$2" && cd "$3" && export RUST_LOG="error,tungstenite::protocol=trace" && '
          'exec "$1" exec --strict-config -m "$4" -c model_reasoning_effort="\\"$5\\"" '
          '--dangerously-bypass-approvals-and-sandbox --skip-git-repo-check -C "$3" --json '
          '-o "$2/last-message.txt" - < "$2/prompt.txt" > "$2/events.jsonl" 2> "$2/stderr.log"')
USAGE = re.compile(r'usage limit|rate.?limit|quota|too many requests|429', re.I)
DRIVER = re.compile(r'stream disconnected|stream error|connection (reset|closed)|reconnect|websocket', re.I)


class Codex(Adapter):
    name = 'codex'

    def binary(self) -> str:
        return (self.options.get('harness_command') or 'codex').strip()

    def version(self) -> str:
        done = subprocess.run([self.binary(), '--version'], capture_output=True, text=True)
        text = (done.stdout + done.stderr).strip()
        if done.returncode or not text:
            raise Refused(f'attribution: {self.binary()} --version printed no version (exit {done.returncode})')
        return text.splitlines()[-1]

    def argv(self, launch: dict) -> list[str]:
        work = Path(launch['work'])
        run = work.parent / 'run'
        run.mkdir(parents=True, exist_ok=True)
        packet = Path(self.options['packet'])
        body = packet.read_text(encoding='utf-8')
        brief = body.split('---\n', 2)[2] if body.startswith('---\n') else body
        docs = '' if not self.options.get('sdk_docs') else f'The language SDK documentation is in {work}/sdk-docs (part of your tree).\n'
        (run / 'prompt.txt').write_text(PROMPT.format(work=work, brief=brief, docs=docs), encoding='utf-8')
        self.run_dir = run
        return ['/bin/sh', '-c', SCRIPT, 'codex-exec', self.binary(), str(run), str(work),
                launch['model'], launch['effort']]

    def check(self, argv, launch) -> None:
        super().check(argv, launch)
        if argv[-2:] != [launch['model'], launch['effort']] or '-m "$4"' not in argv[2]:
            raise Refused('attribution: the codex argv must pass -m <model> and the effort explicitly')
        if '--sandbox' in argv[2] and 'read-only' in argv[2]:
            raise Refused('checks: a read-only codex sandbox forbids the solver from building and checking')

    def interruption(self, rc, output: str) -> str:
        run = getattr(self, 'run_dir', None)
        events, errors = [], []
        if run and (run / 'events.jsonl').is_file():
            for line in (run / 'events.jsonl').read_text(errors='replace').splitlines():
                try:
                    events.append(json.loads(line))
                except ValueError:
                    continue
            errors = [json.dumps(e) for e in events if e.get('type') in ('error', 'turn.failed')]
        self.keep_responses()
        if rc == 0 and events and events[-1].get('type') == 'turn.completed':
            return ''
        text = ' '.join(errors) + ' ' + (output or '')
        if USAGE.search(text):
            return 'usage-limit: ' + (errors[-1] if errors else text)[:300]
        if DRIVER.search(text):
            return 'driver-restart: ' + (errors[-1] if errors else text)[:300]
        return ''

    def keep_responses(self) -> None:
        """Keep the server's response objects (returned model, effort, usage); delete the raw trace."""
        run = getattr(self, 'run_dir', None)
        if not run or not (run / 'stderr.log').is_file():
            return
        out = []
        for line in (run / 'stderr.log').read_text(errors='replace').splitlines():
            m = re.search(r'Received message (\{"type":"response\.(?:created|completed)".*)$', line)
            if m:
                try:
                    o = json.loads(m.group(1))
                except ValueError:
                    continue
                r = o.get('response') or {}
                out.append({'type': o.get('type'), 'id': r.get('id'), 'model': r.get('model'), 'status': r.get('status'),
                            'reasoning': r.get('reasoning'), 'incomplete_details': r.get('incomplete_details'),
                            'usage': r.get('usage')})
        (run / 'provider-responses.jsonl').write_text(''.join(json.dumps(x) + '\n' for x in out))
        (run / 'stderr.log').unlink()
