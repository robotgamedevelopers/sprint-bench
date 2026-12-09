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
        if argv[:2] == ['/bin/sh', '-c'] and 'TEMP-OK' in argv[2]:
            return 0, 'TEMP-OK\n'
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
    def test_solver_that_deletes_its_owned_file_is_not_sealed(self):
        FakeWall.script = {'codex exec': lambda work: ((work / 'task458.go').unlink(), (0, 'GAVE-UP'))[1]}
        with _Capture():
            self.assertEqual(self.run_launch(), 0)
        receipt = json.loads((self.tmp / 'out/receipt.json').read_text())
        self.assertTrue(receipt['seal_check'].startswith('refused: owned files missing'), receipt['seal_check'])
        self.assertEqual(receipt['missing_owned'], ['task458.go'])

    def test_no_wall(self):
        self.refused('no wall', **{'--wall': ' '})

    def test_toolchain_must_run_inside_the_wall(self):
        FakeWall.script = {'go env': (127, 'go: not found')}
        self.refused('toolchain: go env GOVERSION does not run inside the wall')

    def test_toolchain_older_than_min(self):
        FakeWall.script = {'go env': (0, 'go1.21.0')}
        self.refused('older than 1.26')

    def test_version_key_orders_dev_dates_and_plain_numbers(self):
        from preflight import version_key
        self.assertGreaterEqual(version_key('dev-2026-11'), version_key('2026.11'))
        self.assertLess(version_key('dev-2026-10'), version_key('dev-2026-11'))
        self.assertGreaterEqual(version_key('21'), version_key('21'))
        self.assertLess(version_key('1.9'), version_key('1.26'))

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

    def test_temp_dir_must_be_writable_inside_the_wall(self):
        FakeWall.script = {'/bin/sh -c': (1, "zsh:1: can't create temp file for here document: operation not permitted")}
        self.refused('no writable temp directory')

    def test_other_cards_not_visible(self):
        FakeWall.script = {'python3 -c': (3, '')}
        self.refused('exposes paths outside this card')

    def test_read_only_sdk_docs_do_not_break_the_attempt(self):
        import os, stat
        docs = self.tmp / 'docs'
        (docs / 'modules').mkdir(parents=True)
        (docs / 'modules' / 'std.lobster').write_text('// docs\n')
        for p in [docs / 'modules' / 'std.lobster', docs / 'modules', docs]:
            p.chmod(stat.S_IRUSR | (stat.S_IXUSR if p.is_dir() else 0))
        self.addCleanup(lambda: [p.chmod(0o755) for p in (docs, docs / 'modules')])
        with _Capture():
            self.assertEqual(self.run_launch(**{'--sdk-docs': str(docs)}), 0)
        self.assertFalse((self.tmp / 'out/preflight').exists())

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


class CodexAdapter(unittest.TestCase):
    """The codex adapter: explicit model and effort, cold, checks allowed; interruptions named; no trace kept."""
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        FakeWall.script = {}

    def adapter(self):
        from adapters.codex import Codex
        return Codex({'harness_command': sys.executable, 'packet': str(GO), 'sdk_docs': None})

    def launch(self):
        work = self.tmp / 'out' / 'work'
        work.parent.mkdir(parents=True)
        return {'model': 'gpt-6.1-terra', 'effort': 'medium', 'prompt': str(work / 'CARD.md'), 'work': str(work)}

    def test_argv_names_model_and_effort_and_allows_checks(self):
        a, launch_ = self.adapter(), self.launch()
        argv = a.argv(launch_)
        a.check(argv, launch_)
        self.assertEqual(argv[-2:], ['gpt-6.1-terra', 'medium'])
        self.assertIn('codex-exec', argv)
        prompt = (self.tmp / 'out/run/prompt.txt').read_text()
        self.assertIn('python3 tests/check.py', prompt)
        self.assertNotIn('---\nslot:', prompt)  # the brief, without the package front matter

    def test_read_only_or_missing_model_refused(self):
        a, launch_ = self.adapter(), self.launch()
        argv = a.argv(launch_)
        with self.assertRaisesRegex(Refused, 'checks'):
            a.check(argv[:2] + [argv[2] + ' --sandbox read-only'] + argv[3:], launch_)
        with self.assertRaisesRegex(Refused, 'attribution'):
            a.check(argv[:-2] + ['gpt-6.1-terra', 'high'], launch_)

    def test_interruptions_are_named_and_trace_is_dropped(self):
        a, launch_ = self.adapter(), self.launch()
        a.argv(launch_)
        run = self.tmp / 'out/run'
        resp = '{"type":"response.created","response":{"id":"r1","model":"gpt-6.1-terra","reasoning":{"effort":"medium"}}}'
        for events, want in (('{"type":"turn.completed"}', ''),
                             ('{"type":"error","message":"You have hit your usage limit"}', 'usage-limit: '),
                             ('{"type":"turn.failed","error":{"message":"stream disconnected before completion"}}', 'driver-restart: ')):
            (run / 'events.jsonl').write_text('{"type":"thread.started"}\n' + events + '\n')
            (run / 'stderr.log').write_text('TRACE Authorization: Bearer secret\nx Received message ' + resp + '\n')
            got = a.interruption(0 if not want else 1, '')
            self.assertTrue(got.startswith(want) and (want or got == ''), got)
            self.assertFalse((run / 'stderr.log').exists())
            self.assertIn('gpt-6.1-terra', (run / 'provider-responses.jsonl').read_text())
            self.assertNotIn('secret', (run / 'provider-responses.jsonl').read_text())

    def test_launch_with_codex_harness(self):
        out = self.tmp / 'cell'
        argv = ['--packet', str(GO), '--tier', 'Flash', '--model', 'Terra 6.1', '--requested-model', 'gpt-6.1-terra',
                '--effort', 'medium', '--harness', 'codex', '--harness-command', sys.executable,
                '--wall', 'sandbox --write {work} --', '--out', str(out)]
        with _Capture():
            self.assertEqual(launch.main(argv, wall_for=FakeWall), 0)
        receipt = json.loads((out / 'receipt.json').read_text())
        self.assertEqual((receipt['harness'], receipt['preflight'], receipt['seal_check']), ('codex', 'pass', 'match'))
        self.assertTrue(receipt['harness_version'].startswith('Python'))


class SeatbeltWall(unittest.TestCase):
    """The seatbelt wall prefix: nova-sandbox's allow-list profile, the attempt the only write."""
    def test_profile_is_an_allow_list_with_one_write(self):
        sys.path.insert(0, str(Path(__file__).resolve().parent / 'walls'))
        import seatbelt
        text, params = seatbelt.profile(['/opt/tc'], ['/x/attempt'])
        self.assertIn('(deny default (with no-report))', text)
        self.assertIn('(allow file-read* (subpath (param "READ0")))', text)
        self.assertIn('(allow file-read* file-write* (subpath (param "WRITE0")))', text)
        self.assertNotIn('(allow network*', text)
        self.assertNotIn('(allow default', text)
        self.assertEqual(params, ['READ0=/opt/tc', 'WRITE0=/x/attempt'])
        with self.assertRaises(SystemExit):
            seatbelt.profile(['/opt/t"c'], [])

    def test_every_temp_path_is_inside_the_attempt(self):
        sys.path.insert(0, str(Path(__file__).resolve().parent / 'walls'))
        import seatbelt
        env = seatbelt.wall_env(Path('/x/a/home'), Path('/x/a/tmp'), 'PATH=/tc/bin\nGOCACHE=${HOME}/go\n')
        self.assertEqual((env['TMP'], env['TEMP'], env['TMPPREFIX']), ('/x/a/tmp', '/x/a/tmp', '/x/a/tmp/zsh'))
        self.assertTrue(env['TMPDIR'].startswith('/x/a/tmp'))
        self.assertEqual(env['GOCACHE'], '/x/a/home/go')
        self.assertNotIn('SSH_AUTH_SOCK', env)
        with self.assertRaises(SystemExit):
            seatbelt.wall_env(Path('/x/a/home'), Path('/x/a/tmp'), 'TMPDIR=/tmp\n')


class Intake(unittest.TestCase):
    """The shared grader intake: immutable manifest, only pre-flight-passed finished attempts, sealed bytes."""
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.tmp = Path(tmp.name)
        FakeWall.script = {}
        self.root = self.tmp / 'attempts'
        self.cell = self.root / 'Flash' / 'gpt-6.1-terra' / 'pin1'
        argv = ['--packet', str(GO), '--tier', 'Flash', '--model', 'Terra 6.1', '--requested-model', 'gpt-6.1-terra',
                '--effort', 'medium', '--harness', 'command',
                '--harness-command', 'codex exec -m {model} -c effort={effort} --cd {work} {prompt}',
                '--harness-version-command', 'echo codex-cli 0.167.2', '--wall', 'sandbox --write {work} --',
                '--out', str(self.cell)]
        with _Capture():
            self.assertEqual(launch.main(argv, wall_for=FakeWall), 0)
        import intake
        self.intake = intake

    def run_intake(self, models=()):
        man = self.tmp / 'batch.json'
        if man.exists():
            man.chmod(0o644); man.unlink()
        digest = self.intake.manifest(self.root, man, list(models))
        return self.intake.inputs(man, digest, self.tmp / ('dest-%d' % len(list(self.tmp.glob('dest-*')))), list(models))

    def test_finished_attempt_is_an_input_with_unavailable_returned_model(self):
        rep = self.run_intake()
        self.assertEqual(rep['not_input'], [])
        self.assertEqual(rep['input'], [['Flash', 'gpt-6.1-terra', 'mbpp-458-go', 'unavailable']])
        answer = json.loads(next(self.tmp.glob('dest-*/gpt-6.1-terra/*/answer.json')).read_text())
        self.assertEqual(answer['files'], {'task458.go': 'package main\n// solved\n'})

    def test_returned_model_must_match_when_reported(self):
        (self.cell / 'run').mkdir()
        (self.cell / 'run/provider-responses.jsonl').write_text('{"model": "gpt-6-luna"}\n')
        self.assertIn('differs from the requested', self.run_intake()['not_input'][0][-1])
        (self.cell / 'run/provider-responses.jsonl').write_text('{"model": "gpt-6.1-terra"}\n')
        self.assertEqual(self.run_intake()['input'][0][-1], 'gpt-6.1-terra')

    def test_not_finished_or_no_preflight_or_bad_seal_is_not_an_input(self):
        r = json.loads((self.cell / 'receipt.json').read_text())
        for over, why in (({'state': 'interrupted', 'cause': 'usage-limit: x'}, 'not a finished attempt: interrupted'),
                          ({'preflight': 'refused'}, 'pre-flight did not pass'),
                          ({'toolchains': {}}, 'pre-flight did not pass')):
            (self.cell / 'receipt.json').write_text(json.dumps(r | over))
            self.assertIn(why, self.run_intake()['not_input'][0][-1])
        (self.cell / 'receipt.json').write_text(json.dumps(r))
        (self.cell / 'sealed/task458.go').write_text('tampered')
        self.assertIn('differs from its receipt hash', self.run_intake()['not_input'][0][-1])

    def test_empty_or_partial_owned_set_is_not_an_input(self):
        r = json.loads((self.cell / 'receipt.json').read_text())
        self.assertEqual(r['owned'], ['task458.go'])
        for over, why in (({'sealed_sha256': {}, 'source_sha256': {}}, 'no owned file sealed'),
                          ({'owned': ['task458.go', 'extra.go']}, 'differ from the owned set')):
            (self.cell / 'receipt.json').write_text(json.dumps(r | over))
            self.assertIn(why, self.run_intake()['not_input'][0][-1])

    def test_manifest_is_immutable_and_hash_checked(self):
        man = self.tmp / 'm.json'
        digest = self.intake.manifest(self.root, man, [])
        with self.assertRaises(SystemExit):
            self.intake.manifest(self.root, man, [])
        with self.assertRaises(SystemExit):
            self.intake.inputs(man, '0' * 64, self.tmp / 'd', [])
        rep = self.intake.inputs(man, digest, self.tmp / 'd', [])
        self.assertEqual(len(rep['input']), 1)
        (self.cell / 'receipt.json').write_text((self.cell / 'receipt.json').read_text() + ' ')
        self.assertIn('receipt changed', self.intake.inputs(man, digest, self.tmp / 'd2', [])['not_input'][0][-1])


if __name__ == '__main__':
    unittest.main()
