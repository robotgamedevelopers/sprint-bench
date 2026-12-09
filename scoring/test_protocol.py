"""One test per publish refusal in protocol.py. No network, no clock, no git."""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from protocol import ATTEMPT_FIELDS, EPOCH, GRANDFATHER_FIELDS, verify_protocol

PIN = 'a' * 64
CELL = ('Flash', 'card-1', 'Model')
SRC = json.dumps({'main.go': 'b' * 64})


def attempt(**over):
    row = dict(tier='Flash', card='card-1', model='Model', exact_pin=PIN, attempt_id='att-1',
               harness='codex-cli 0.167.2', requested_model='model-id', effort='medium',
               toolchains=json.dumps({'go': 'go1.25.1'}), preflight='pass', source_sha256=SRC,
               sealed_sha256=SRC, verdict='pass', limit='', native='green', code_origin='model',
               cause='', resolution='', replaces='', breach='', receipt_sha256='c' * 64)
    row.update(over)
    return row


class Protocol(unittest.TestCase):
    def setUp(self):
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        (self.root / 'scoring').mkdir()
        (self.root / 'docs/history').mkdir(parents=True)
        self.live = {CELL: 'pass'}
        self.pins = {CELL[:2]: PIN}
        self.attributed = {}
        self.epoch = {'docs/RESULTS.csv': 'Tier,Language,Card,Model\nFlash,go,card-1,pass\n',
                      'docs/history/withdrawn-grades.csv': 'tier,card,model,exact_pin\n'}

    def write(self, name, fields, rows):
        with (self.root / name).open('w', newline='') as f:
            w = csv.DictWriter(f, fields)
            w.writeheader()
            w.writerows(rows)

    def check(self, attempts=(), grandfather=(), withdrawals=()):
        self.write('scoring/attempts.csv', ATTEMPT_FIELDS, attempts)
        self.write('scoring/protocol-grandfathered.csv', GRANDFATHER_FIELDS, grandfather)
        self.write('docs/history/withdrawn-grades.csv', ('tier', 'card', 'model', 'exact_pin'), withdrawals)
        verify_protocol(self.root, self.live, self.pins, self.attributed, read_epoch=self.epoch.__getitem__)

    def refused(self, pattern, **kw):
        with self.assertRaisesRegex(ValueError, pattern):
            self.check(**kw)

    # --- a clean record passes
    def test_clean_attempt_publishes(self):
        self.check([attempt()])

    # --- holds
    def test_hold_cause_must_be_on_the_list(self):
        self.live = {}
        hold = dict(verdict='hold', native='none', code_origin='none', resolution='rerun-queued',
                    source_sha256='', sealed_sha256='')
        self.refused('named cause', attempts=[attempt(**hold, cause='')])
        self.refused('named cause', attempts=[attempt(**hold, cause='flaky: grader looked odd')])
        self.refused('named cause', attempts=[attempt(**hold, cause='our-kill:')])
        self.check([attempt(**hold, cause='missing-toolchain: odin not on PATH in the wall')])

    def test_hold_on_crashing_or_red_model_code_is_a_fail(self):
        self.live = {}
        hold = dict(verdict='hold', cause='our-kill: grader host rebooted', resolution='rerun-queued',
                    code_origin='model')
        self.refused('crash: that is a fail', attempts=[attempt(**hold, native='crash')])
        self.refused('red: that is a fail', attempts=[attempt(**hold, native='red')])
        self.check([attempt(**hold, native='none')])

    def test_hold_and_interruption_need_rerun_or_resolution(self):
        self.live = {}
        hold = dict(verdict='hold', cause='missing-referee: no private cases on host', native='none')
        self.refused('neither rerun nor resolved', attempts=[attempt(**hold, resolution='')])
        self.refused('neither rerun nor resolved', attempts=[attempt(**hold, resolution='later')])
        self.refused('unknown attempt', attempts=[attempt(**hold, resolution='rerun:att-9')])
        self.check([attempt(**hold, resolution='resolved: referee restored, regraded as att-1 bytes')])

    def test_interruption_cause(self):
        self.live = {}
        cut = dict(verdict='interrupted', native='none', code_origin='none', resolution='rerun-queued')
        self.refused('Interruption without', attempts=[attempt(**cut, cause='missing-toolchain: x')])
        self.check([attempt(**cut, cause='usage-limit: weekly cap at step 14')])

    # --- receipts
    def test_published_cell_needs_an_attempt(self):
        self.refused('without a protocol attempt', attempts=[])

    def test_receipt_lacks_model_effort_or_harness(self):
        for field in ('requested_model', 'effort', 'harness'):
            self.refused(f'lacks {field}', attempts=[attempt(**{field: ' '})])

    def test_receipt_lacks_toolchain_versions(self):
        for tools in ('', '{}', '[]', json.dumps({'go': ''}), 'not json'):
            self.refused('toolchain versions', attempts=[attempt(toolchains=tools)])

    def test_preflight_must_pass(self):
        self.refused('pre-flight', attempts=[attempt(preflight='')])

    def test_receipt_hash_required(self):
        self.refused('receipt hash', attempts=[attempt(receipt_sha256='')])

    # --- sealing
    def test_seal_check_missing(self):
        self.refused('Seal check missing', attempts=[attempt(sealed_sha256='')])

    def test_seal_differs_from_solver_files(self):
        self.refused('Sealed bytes differ', attempts=[attempt(sealed_sha256=json.dumps({'main.go': 'd' * 64}))])

    def test_attributed_source_differs_from_seal(self):
        self.attributed = {CELL: {'source_sha256': json.dumps({'main.go': 'e' * 64})}}
        self.refused('Attributed source differs', attempts=[attempt()])

    # --- verdicts
    def test_published_grade_must_match_attempt(self):
        self.refused('differs from its protocol attempt', attempts=[attempt(verdict='fail', native='red')])
        self.refused('differs from its protocol attempt', attempts=[attempt(exact_pin='f' * 64)])

    def test_pass_needs_green_model_code_and_fail_needs_red(self):
        self.refused('A pass needs', attempts=[attempt(native='red')])
        self.refused('A pass needs', attempts=[attempt(code_origin='starter')])
        self.live = {CELL: 'fail'}
        self.refused('A fail needs', attempts=[attempt(verdict='fail', native='none')])
        self.check([attempt(verdict='fail', native='crash')])

    def test_timeout_is_not_a_fail_outside_tier_limits(self):
        self.live = {CELL: 'fail'}
        self.refused('name its limit', attempts=[attempt(verdict='timeout', native='none')])
        self.refused('not a fail outside', attempts=[attempt(verdict='timeout', native='none', limit='30m')])
        inky = ('Flash', 'card-1', 'inky')
        self.live, self.pins = {inky: 'fail'}, {inky[:2]: PIN}
        self.check([attempt(model='inky', verdict='timeout', native='none', limit='10m')])

    def test_frontier_two_hour_limit(self):
        cell = ('Frontier', 'card-1', 'Model')
        self.live, self.pins = {cell: 'fail'}, {cell[:2]: PIN}
        self.check([attempt(tier='Frontier', verdict='timeout', native='none', limit='2h')])

    def test_unknown_verdict(self):
        self.refused('Unknown verdict', attempts=[attempt(verdict='held')])

    # --- one attempt per cell
    def test_second_scored_attempt_needs_a_breach(self):
        first = attempt(verdict='fail', native='red', attempt_id='att-0')
        self.refused('Two scored attempts', attempts=[first, attempt()])
        self.refused('cite the protocol breach', attempts=[first, attempt(replaces='att-0')])
        self.refused('cite the protocol breach', attempts=[first, attempt(replaces='att-0', breach='tests stripped')])
        self.check([first, attempt(replaces='att-0', breach='breach:1 tests/ stripped from the packet')])

    def test_duplicate_attempt_id(self):
        self.refused('Duplicate attempt ID', attempts=[attempt(), attempt()])

    # --- withdrawals
    def test_withdrawal_needs_a_recorded_reason(self):
        self.live = {}
        gone = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN}
        self.refused('Withdrawal without', attempts=[attempt()], withdrawals=[gone])
        hold = attempt(verdict='hold', cause='sandbox-denial: compiler blocked by the wall',
                       native='none', code_origin='none', resolution='rerun-queued')
        self.check([attempt(), hold | {'attempt_id': 'att-2'}], withdrawals=[gone])

    # --- grandfather list
    def gf(self, **over):
        row = dict(kind='cell', tier='Flash', card='card-1', model='Model', exact_pin=PIN,
                   outcome='pass', commit=EPOCH)
        row.update(over)
        return row

    def test_grandfathered_cell_publishes_without_attempt(self):
        self.check(grandfather=[self.gf()])

    def test_grandfather_row_from_another_commit(self):
        self.refused('another commit', grandfather=[self.gf(commit='0' * 40)])

    def test_grandfather_row_not_published_at_epoch(self):
        self.epoch['docs/RESULTS.csv'] = 'Tier,Language,Card,Model\nFlash,go,card-1,\n'
        self.refused('not published at the epoch', grandfather=[self.gf()])

    def test_grandfathered_cell_that_changed(self):
        self.pins = {CELL[:2]: 'f' * 64}
        self.refused('changed since the epoch', grandfather=[self.gf()])
        self.pins = {CELL[:2]: PIN}
        self.live = {}
        self.refused('changed since the epoch', grandfather=[self.gf()])

    def test_grandfathered_withdrawal_must_exist_at_epoch(self):
        self.live = {}
        gone = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN}
        self.refused('withdrawal was not recorded',
                     grandfather=[self.gf(kind='withdrawal', outcome='')], withdrawals=[gone])
        self.epoch['docs/history/withdrawn-grades.csv'] += f'Flash,card-1,Model,{PIN}\n'
        self.check(grandfather=[self.gf(kind='withdrawal', outcome='')], withdrawals=[gone])

    def test_duplicate_grandfather_row(self):
        self.refused('duplicate grandfather', grandfather=[self.gf(), self.gf()])


if __name__ == '__main__':
    unittest.main()
