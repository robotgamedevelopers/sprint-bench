"""One test per publish refusal in protocol.py. No network, no clock, no git."""
import csv
import json
from pathlib import Path
from tempfile import TemporaryDirectory
import unittest

from protocol import (ADMITTED_LANES, ATTEMPT_FIELDS, CORRECTION_FIELDS, REGRADE_FIELDS, DELETED_OWN_FILE as DELETED, EPOCH, GRANDFATHER_FIELDS, GRANDFATHER_ORIGIN, INFLIGHT_CELL_FIELDS,
                      LANE_FIELDS, verify_protocol)

PIN = 'a' * 64
CELL = ('Flash', 'card-1', 'Model')
SRC = json.dumps({'main.go': 'b' * 64})


def attempt(**over):
    row = dict(tier='Flash', card='card-1', model='Model', exact_pin=PIN, attempt_id='att-1',
               harness='codex-cli 0.167.2', requested_model='model-id', effort='medium',
               toolchains=json.dumps({'go': 'go1.25.1'}), preflight='pass', source_sha256=SRC,
               sealed_sha256=SRC, verdict='pass', limit='', native='green', code_origin='model',
               cause='', resolution='', replaces='', breach='', receipt_sha256='c' * 64,
               lane='', sealed_utc='')
    row.update(over)
    return row


class Base(unittest.TestCase):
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

    def check(self, attempts=(), grandfather=(), withdrawals=(), lanes=(), cells=(), admitted=None):
        self.write('scoring/attempts.csv', ATTEMPT_FIELDS, attempts)
        self.write('scoring/inflight-lanes.csv', LANE_FIELDS, lanes)
        self.write('scoring/inflight-cells.csv', INFLIGHT_CELL_FIELDS, cells)
        at = {'scoring/inflight-lanes.csv': (self.root / 'scoring/inflight-lanes.csv').read_text(),
              'scoring/inflight-cells.csv': (self.root / 'scoring/inflight-cells.csv').read_text()}
        at.update(admitted or {})
        self.read_at = lambda commit, path: at[(commit, path)] if (commit, path) in at else at[path]
        self.write('scoring/protocol-grandfathered.csv', GRANDFATHER_FIELDS, grandfather)
        self.write('docs/history/withdrawn-grades.csv', ('tier', 'card', 'model', 'exact_pin', 'superseding_ruling'),
                   [{'superseding_ruling': ''} | w for w in withdrawals])
        verify_protocol(self.root, self.live, self.pins, self.attributed, read_epoch=self.epoch.__getitem__,
                        read_at=lambda commit, path: self.read_at(commit, path))

    def refused(self, pattern, **kw):
        with self.assertRaisesRegex(ValueError, pattern):
            self.check(**kw)



class Protocol(Base):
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

    def test_denial_hold_on_red_code_needs_the_cited_event_and_a_rerun(self):
        ev = 'sandbox-denial: heredoc temp dir denied; event: zsh:1: can\'t create temp file for here document: operation not permitted; events_sha256: ' + 'e' * 64
        held = attempt(attempt_id='att-0', verdict='hold', native='red', cause=ev, resolution='rerun:att-1')
        self.check([held, attempt()])
        self.refused('that is a fail', attempts=[dict(held, cause='sandbox-denial: heredoc temp dir denied'), attempt()])
        self.refused('that is a fail', attempts=[dict(held, cause=ev.replace('sandbox-denial', 'our-kill')), attempt()])
        self.refused('that is a fail', attempts=[dict(held, resolution='resolved:kept'), attempt()])

    def test_deleted_own_file_fail_without_native(self):
        self.live = {CELL: 'fail'}
        cause = DELETED + ': the model deleted main.scala; event: item_4 file_change delete; events_sha256: ' + 'e' * 64 + '; normal end (GAVE-UP)'
        row = attempt(verdict='fail', native='none', source_sha256='{}', sealed_sha256='{}', cause=cause)
        self.check([row])
        self.refused('deleted-own-file fail', attempts=[dict(row, sealed_sha256=SRC, source_sha256=SRC)])
        self.refused('deleted-own-file fail', attempts=[dict(row, cause=cause.replace('; normal end (GAVE-UP)', ''))])
        self.refused('deleted-own-file fail', attempts=[dict(row, cause=DELETED + ': the model deleted main.scala; normal end')])
        self.refused('red or crash native', attempts=[dict(row, cause='')])
        self.refused('Cause or resolution', attempts=[attempt(cause='our-kill: x')])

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

    def test_regrade_of_the_same_bytes(self):
        def regrade(**over):
            row = dict(tier='Flash', card='card-1', model='Model', exact_pin=PIN, source_sha256=SRC, referee_sha256='d' * 64,
                       original_outcome='pass', original_grade_sha256='1' * 64, original_host='b2',
                       defect='per-case time limit on one host under load', new_outcome='fail', regrade_grade_sha256='2' * 64,
                       native_sha256='3' * 64, grading_host='space', ruling='Coordinator 2026-12-09')
            row.update(over)
            self.write('scoring/regrades.csv', REGRADE_FIELDS, [row])
        self.attributed = {CELL: dict(source_sha256=SRC, grade_sha256='2' * 64, outcome='fail')}
        self.live = {CELL: 'fail'}
        regrade(); self.check(grandfather=[self.gf()])
        regrade(source_sha256=json.dumps({'main.go': 'e' * 64}))
        self.refused('Regrade bytes or grade differ', grandfather=[self.gf()])
        regrade(original_host='')
        self.refused('Regrade without', grandfather=[self.gf()])
        regrade(original_outcome='fail')
        self.refused('Regrade without', grandfather=[self.gf()])
        (self.root / 'scoring/regrades.csv').unlink()
        self.refused('changed since the epoch', grandfather=[self.gf()])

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

    # --- breach withdrawal of a pre-protocol original (no attempts row)
    def origin(self, *rows):
        body = 'kind,tier,card,model,exact_pin,outcome,commit\n' + ''.join(
            f"{r['kind']},{r['tier']},{r['card']},{r['model']},{r['exact_pin']},{r['outcome']},{r['commit']}\n" for r in rows)
        return {(GRANDFATHER_ORIGIN, 'scoring/protocol-grandfathered.csv'): body}

    def test_breach_withdrawal_of_an_original_grandfather_cell(self):
        self.live = {}
        cited = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN,
                 'superseding_ruling': 'Withdrawn: breach:1 no toolchain in the solver sandbox, checks not run'}
        self.check(withdrawals=[cited], admitted=self.origin(self.gf()))  # row removed: passes

    def test_breach_withdrawal_needs_the_citation(self):
        self.live = {}
        bare = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN,
                'superseding_ruling': 'Withdrawn: off-protocol dispatch, no section cited'}
        self.refused('Withdrawal without', withdrawals=[bare], admitted=self.origin(self.gf()))

    def test_breach_withdrawal_of_a_cell_not_on_the_original_list(self):
        self.live = {}
        cited = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN,
                 'superseding_ruling': 'breach:1 tests/ stripped from the packet'}
        self.refused('Withdrawal without', withdrawals=[cited], admitted=self.origin(self.gf(card='card-2')))
        self.refused('Withdrawal without', withdrawals=[cited], admitted=self.origin(self.gf(exact_pin='e' * 64)))

    def test_breach_withdrawal_keeping_the_grandfather_row_is_refused(self):
        self.live = {}
        cited = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN,
                 'superseding_ruling': 'breach:1 tests/ stripped from the packet'}
        self.refused('changed since the epoch', grandfather=[self.gf()], withdrawals=[cited],
                     admitted=self.origin(self.gf()))

    def test_breach_withdrawn_cell_republished_without_an_attempt_is_refused(self):
        cited = {'tier': 'Flash', 'card': 'card-1', 'model': 'Model', 'exact_pin': PIN,
                 'superseding_ruling': 'breach:1 tests/ stripped from the packet'}
        self.refused('Published cell without a protocol attempt', withdrawals=[cited],
                     admitted=self.origin(self.gf()))

    def test_duplicate_grandfather_row(self):
        self.refused('duplicate grandfather', grandfather=[self.gf(), self.gf()])



LANE = 'aurora-wonder-heavy-20261209'


def lane_row(**over):
    row = dict(lane=LANE, manifest='space:/var/tmp/m.json', manifest_sha256=ADMITTED_LANES[LANE],
               host='space', toolchains=json.dumps({'go': '1.26.11'}), models=json.dumps(['Model']),
               requested_model='', effort='medium', sealed_after='', ruling='Coordinator 2026-12-09',
               admitted_commit='e' * 40)
    row.update(over)
    return row


def lane_cell(**over):
    row = dict(lane=LANE, tier='Flash', card='card-1', model='Model', exact_pin=PIN)
    row.update(over)
    return row


def inflight(**over):
    return attempt(**dict(dict(lane=LANE, preflight='inflight', toolchains='', harness='wonder subagent',
                               requested_model='model-id', sealed_utc='2026-12-09T16:00:00Z'), **over))


class InFlight(Base):
    def lane(self, attempts, lanes=None, cells=None, **kw):
        return self.check(attempts, lanes=[lane_row()] if lanes is None else lanes,
                          cells=[lane_cell()] if cells is None else cells, **kw)

    def lane_refused(self, pattern, attempts, **kw):
        with self.assertRaisesRegex(ValueError, pattern):
            self.lane(attempts, **kw)

    def test_inflight_pass_and_crash_fail_publish(self):
        self.lane([inflight()])
        self.live = {CELL: 'fail'}
        self.lane([inflight(verdict='fail', native='crash')])

    def test_unlisted_lane_is_refused(self):
        self.lane_refused('not on the in-flight list', [inflight(lane='stella-codex-reruns')])
        self.lane_refused('not on the in-flight list', [inflight()], lanes=[], cells=[])

    def test_lane_not_admitted_in_code_is_refused(self):
        self.lane_refused('not admitted', [inflight()], lanes=[lane_row(lane='new-lane')], cells=[])
        self.lane_refused('not admitted', [inflight()], lanes=[lane_row(manifest_sha256='0' * 64)])

    def test_grok_frontier_admission_keeps_the_list_closed(self):
        # Glenn's order admitted one lane by name after the launcher; the list stays closed to every other.
        self.assertEqual(set(ADMITTED_LANES), {'emma-hydrogen-redo-20261209', 'aurora-wonder-heavy-20261209',
                                               'rowan-grok-frontier-20261209'})
        for name in ('rowan-grok-frontier-20261210', 'johnny-grok-frontier-20261209', 'stella-codex-reruns'):
            self.lane_refused('not admitted', [inflight(lane=name)], lanes=[lane_row(lane=name)],
                              cells=[lane_cell(lane=name)])
        grok = 'rowan-grok-frontier-20261209'
        self.lane_refused('not admitted', [inflight(lane=grok)],
                          lanes=[lane_row(lane=grok, manifest_sha256='0' * 64)], cells=[lane_cell(lane=grok)])

    def test_lane_row_must_name_host_toolchains_and_ruling(self):
        for field in ('host', 'toolchains', 'ruling', 'models', 'effort', 'admitted_commit'):
            self.lane_refused('needs host, toolchains', [inflight()], lanes=[lane_row(**{field: ''})])

    def test_receipt_correction_of_a_start(self):
        def fix(**over):
            row = dict(tier='Flash', card='card-1', model='Model', exact_pin=PIN, attempt_id='att-1', field='started',
                       recorded='2026-12-09T15:30:00Z', effective_not_before='2026-12-09T15:36:37Z',
                       evidence='work dir ctime 15:36:39Z', ruling='Coordinator 2026-12-09')
            row.update(over)
            self.write('scoring/receipt-corrections.csv', CORRECTION_FIELDS, [row])
        lanes = [lane_row(sealed_after='2026-12-09T15:36:00Z')]
        fix(); self.lane([inflight()], lanes=lanes)
        fix(attempt_id='att-9'); self.lane_refused('no recorded attempt', [inflight()], lanes=lanes)
        fix(field='sealed_utc'); self.lane_refused('correctable field', [inflight()], lanes=lanes)
        fix(evidence=''); self.lane_refused('correctable field', [inflight()], lanes=lanes)
        fix(effective_not_before='2026-12-09T15:29:00Z'); self.lane_refused('never earlier', [inflight()], lanes=lanes)
        fix(effective_not_before='2026-12-09T16:30:00Z'); self.lane_refused('after the attempt', [inflight()], lanes=lanes)

    def test_cell_outside_its_lane(self):
        self.lane_refused('not in its in-flight lane', [inflight()], cells=[lane_cell(exact_pin='f' * 64)])

    def test_inflight_seal_check(self):
        self.lane_refused('Seal check missing', [inflight(sealed_sha256='')])
        self.lane_refused('Sealed bytes differ', [inflight(sealed_sha256=json.dumps({'main.go': 'd' * 64}))])

    def test_inflight_receipt_states_model_and_effort(self):
        self.lane_refused('lacks requested_model', [inflight(requested_model='')])
        self.lane_refused('lacks effort', [inflight(effort='')])
        self.lane_refused('model or effort differs', [inflight(effort='high')])
        self.lane_refused('different model', [inflight()], lanes=[lane_row(requested_model='other-id')])

    def test_inflight_grade_is_model_code(self):
        self.lane_refused('A pass needs', [inflight(code_origin='starter')])
        self.live = {CELL: 'fail'}
        self.lane_refused('in-flight fail needs model-written code', [inflight(verdict='fail', native='red',
                                                                               code_origin='starter')])

    def test_no_per_run_toolchains_and_no_launcher_preflight(self):
        self.lane_refused('preflight=inflight', [inflight(toolchains=json.dumps({'go': '1.26'}))])
        self.lane_refused('preflight=inflight', [inflight(preflight='pass')])
        self.refused('pre-flight', attempts=[attempt(preflight='inflight')])

    def test_seal_cutoff(self):
        lanes = [lane_row(sealed_after='2026-12-09T15:24:00Z')]
        self.lane_refused('cut-off', [inflight(sealed_utc='2026-12-09T14:19:00Z')], lanes=lanes)
        self.lane_refused('cut-off', [inflight(sealed_utc='')], lanes=lanes)
        self.lane([inflight(sealed_utc='2026-12-09T15:30:00Z')], lanes=lanes)

    def test_list_only_shrinks(self):
        empty = 'lane,manifest_sha256\n'
        self.lane_refused('at its admitting commit', [inflight()],
                          admitted={'scoring/inflight-lanes.csv': empty})
        cells_then = ','.join(INFLIGHT_CELL_FIELDS) + '\n'
        self.lane_refused('added after admission', [inflight()],
                          admitted={'scoring/inflight-cells.csv': cells_then})


if __name__ == '__main__':
    unittest.main()
