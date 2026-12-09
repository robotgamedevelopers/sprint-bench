"""The launcher refuses every cell that breaks docs/PROTOCOL.md. A fake wall stands in for the
sandbox: no network, no real solver, no clock."""
import json
import shutil
import sys
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory

sys.path.insert(0, str(Path(__file__).resolve().parent))
import launch  # noqa: E402
from preflight import ROOT, Refused, Wall, seal  # noqa: E402

GO = ROOT / 'extra/flash/corpus/go2/mbpp-458-go.md'
LOBSTER = ROOT / 'extra/pro/corpus/lobster2/codecontests-1581-b-diameter-of-graph-lobster.md'


class FakeWall:
    """Answers like a sandbox would; `script` overrides an answer by the argv's first words."""
    script = {}

    def __init__(self, prefix, work):
        if not prefix.strip():
            raise Refused('no wall: every attempt runs inside a sandbox')
        self.work = Path(work)

    def run(self, argv, timeout=600):
        key = ' '.join(argv[:2])
        for prefix, answer in self.script.items():
            if key.startswith(prefix):
                return answer(self.work) if callable(answer) else answer
        if argv[:2] == ['go', 'env']:
            return 0, 'go1.26.1\n'
        if argv[:2] == ['python3', '--version']:
            return 0, 'Python 3.13.2\n'
        if argv[:2] == ['python3', 'tests/check.py']:
            return 1, 'RESULT fail 0/7\n'
        if argv[:2] == ['python3', '-c']:
            return 0, ''
        # the harness: write a solution into the work directory
        (self.work / 'task458.go').write_text('package main\n// solved\n')
        return 0, 'done\n'


class Launcher(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        FakeWall.script = {}

    def args(self, **over):
        opts = {'--packet': str(GO), '--tier': 'Flash', '--model': 'Terra 6.1',
                '--requested-model': 'gpt-6.1-terra', '--effort': 'medium', '--harness': 'command',
                '--harness-command': 'codex exec -m {model} -c effort={effort} --cd {work} {prompt}',
                '--harness-version-command': 'echo codex-cli 0.167.2',
                '--wall': 'sandbox --write {work} --', '--out': str(self.tmp / 'out')}
        opts.update(over)
        argv = []
        for k, v in opts.items():
            if v is not None:
                argv += [k, v]
        return argv

    def run_launch(self, **over):
        return launch.main(self.args(**over), wall_for=FakeWall)

    def refused(self, pattern, **over):
        with _Capture() as out:
            rc = self.run_launch(**over)
        self.assertEqual(rc, 3, out.text)
        self.assertRegex(json.loads(out.text.splitlines()[-1])['refused'], pattern)

    # --- a clean launch
    def test_clean_launch_records_and_seals(self):
        with _Capture():
            self.assertEqual(self.run_launch(), 0)
        receipt = json.loads((self.tmp / 'out/receipt.json').read_text())
        self.assertEqual(receipt['preflight'], 'pass')
        self.assertEqual(receipt['toolchains'], {'go': '1.26.1', 'python3': '3.13.2'})
        self.assertEqual(receipt['harness_version'], 'codex-cli 0.167.2')
        self.assertEqual((receipt['requested_model'], receipt['effort']), ('gpt-6.1-terra', 'medium'))
        self.assertEqual(receipt['source_sha256'], receipt['sealed_sha256'])
        self.assertIn('task458.go', receipt['sealed_sha256'])
        self.assertEqual(receipt['state'], 'finished')
        self.assertEqual((self.tmp / 'out/sealed/task458.go').read_bytes(), b'package main\n// solved\n')

    # --- environment
    def test_no_wall(self):
        self.refused('no wall', **{'--wall': ' '})

    def test_toolchain_must_run_inside_the_wall(self):
        FakeWall.script = {'go env': (127, 'go: not found')}
        self.refused('toolchain: go env GOVERSION does not run inside the wall')

    def test_toolchain_older_than_min(self):
        FakeWall.script = {'go env': (0, 'go1.21.0')}
        self.refused('older than 1.26')

    def test_tests_and_checker_present(self):
        packet = self.copy_packet(GO)
        shutil.rmtree(packet.with_suffix('.base') / 'tests')
        self.refused('tests/ is missing', **{'--packet': str(packet)})
        packet = self.copy_packet(GO, 'again')
        (packet.with_suffix('.base') / 'tests/check.py').unlink()
        self.refused('checker tests/check.py is missing', **{'--packet': str(packet)})

    def test_gate_must_reach_a_verdict_inside_the_wall(self):
        FakeWall.script = {'python3 tests/check.py': (123, 'RESULT hold go not found')}
        self.refused('gate cannot run inside the wall')
        FakeWall.script = {'python3 tests/check.py': (1, 'open main.go: Operation not permitted')}
        self.refused('gate cannot run inside the wall')

    def test_other_cards_not_visible(self):
        FakeWall.script = {'python3 -c': (3, '')}
        self.refused('exposes paths outside this card')

    def test_sdk_docs_required(self):
        FakeWall.script = {'lobster --help': (0, 'Usage: lobster [options] file')}
        self.refused('SDK docs', **{'--packet': str(LOBSTER), '--tier': 'Pro'})

    def test_versionless_probe_pins_the_binary(self):
        docs = self.tmp / 'docs'
        docs.mkdir()
        (docs / 'lobster.md').write_text('reference')
        FakeWall.script = {'lobster --help': (0, 'Usage: lobster [options] file'),
                           'python3 tests/check.py': (1, 'RESULT fail 0/3')}
        digest = 'ab' * 32
        FakeWall.script['python3 -c'] = lambda work: (0, digest + '\n')
        # the isolation probe shares the prefix; a digest line and exit 0 still means nothing exposed
        with _Capture():
            rc = self.run_launch(**{'--packet': str(LOBSTER), '--tier': 'Pro', '--sdk-docs': str(docs)})
        self.assertEqual(rc, 0)
        receipt = json.loads((self.tmp / 'out/receipt.json').read_text())
        self.assertEqual(receipt['toolchains']['lobster'], 'sha256:' + digest)
        self.assertTrue((self.tmp / 'out/work/sdk-docs/lobster.md').is_file())

    def test_refusal_leaves_no_attempt_and_keeps_existing_dirs(self):
        FakeWall.script = {'go env': (127, 'go: not found')}
        self.refused('does not run inside the wall')
        self.assertFalse((self.tmp / 'out').exists())
        (self.tmp / 'out').mkdir()
        (self.tmp / 'out/keep').write_text('x')
        self.refused('already exists')
        self.assertTrue((self.tmp / 'out/keep').exists())

    # --- attribution and cold start
    def test_model_and_effort_explicit(self):
        self.refused('must contain {model} and {effort}', **{'--harness-command': 'codex exec {prompt}'})

    def test_harness_version_recorded(self):
        self.refused('harness-version-command is required', **{'--harness-version-command': None})

    def test_model_on_roster(self):
        self.refused('not on the Flash roster', **{'--model': 'Muse Wonder 1.0'})

    def test_cold(self):
        self.refused('cold', **{'--harness-command': 'codex exec --resume -m {model} -c e={effort}'})
        (self.tmp / 'out').mkdir()
        self.refused('already exists')

    def test_checks_allowed(self):
        self.refused('forbids the solver from running its checks',
                     **{'--harness-command': 'codex exec -m {model} -c e={effort} --sandbox read-only'})

    # --- sealing
    def test_seal_detects_a_changed_copy(self):
        work, sealed = self.tmp / 'w', self.tmp / 's'
        work.mkdir()
        (work / 'a.go').write_bytes(b'x\r\n')
        self.assertEqual(seal(work, ['a.go'], sealed)['seal_check'], 'match')
        self.assertEqual((sealed / 'a.go').read_bytes(), b'x\r\n')

    def copy_packet(self, packet, tag=''):
        dest = self.tmp / f'pkt{tag}'
        dest.mkdir()
        for suffix in ('.md', '.identity.json'):
            shutil.copy2(packet.with_suffix(suffix), dest / packet.with_suffix(suffix).name)
        shutil.copytree(packet.with_suffix('.base'), dest / packet.with_suffix('.base').name)
        return dest / packet.name


class _Capture:
    """Collect what the launcher prints."""
    def __enter__(self):
        import io
        self.buf, self.old = io.StringIO(), sys.stdout
        sys.stdout = self.buf
        return self

    def __exit__(self, *exc):
        sys.stdout = self.old

    @property
    def text(self):
        return self.buf.getvalue()


if __name__ == '__main__':
    unittest.main()
