"""Publish guards for docs/PROTOCOL.md.

check_results.py calls verify_protocol(). It refuses, with a ValueError naming the cell:

- a hold whose cause is not one of HOLD_CAUSES, or has no detail;
- a hold whose native grade of model-written code shows a crash or a red case (that is a fail);
- a hold or interruption with no rerun or resolution;
- a published cell with no protocol attempt (unless grandfathered), or whose attempt lacks
  harness, model, effort or toolchain versions, did not pass pre-flight, or has no seal
  check or a seal that differs from the solver's files or the attributed source;
- a second scored attempt on a cell that does not cite a protocol breach;
- a timeout published as a fail outside the tier-placement limits;
- a withdrawal with no recorded hold, interruption or breach;
- a grandfather row that is stale, carries another commit, or was not published at that commit.

A pre-protocol original has no attempts.csv row (it predates the launcher). It is withdrawn for a
breach by removing its grandfather row in the same commit and adding a withdrawn-grades row whose
superseding ruling cites the section it broke (breach:<1-6> <what>); the reason check accepts that
row only if (tier, card, model, exact_pin) was a kind=cell row of the grandfather list at
GRANDFATHER_ORIGIN. The rerun then publishes through attempts.csv as the cell's first attempt.
"""
from __future__ import annotations

import csv
import json
import re
import subprocess

# The main commit at which this protocol was adopted. Every grandfather row names it.
EPOCH = '6c7986747f013ec4e4425746ec8837f08afff6f8'

HOLD_CAUSES = ('missing-toolchain', 'our-kill', 'sandbox-denial', 'missing-referee')
INTERRUPTION_CAUSES = ('usage-limit', 'driver-restart')
VERDICTS = ('pass', 'fail', 'timeout', 'hold', 'interrupted')
NATIVE = ('green', 'red', 'crash', 'none')
ORIGINS = ('model', 'starter', 'none')
ATTEMPT_FIELDS = ('tier', 'card', 'model', 'exact_pin', 'attempt_id', 'harness', 'requested_model',
                  'effort', 'toolchains', 'preflight', 'source_sha256', 'sealed_sha256', 'verdict',
                  'limit', 'native', 'code_origin', 'cause', 'resolution', 'replaces', 'breach',
                  'receipt_sha256', 'lane', 'sealed_utc')
GRANDFATHER_FIELDS = ('kind', 'tier', 'card', 'model', 'exact_pin', 'outcome', 'commit')
# A regrade corrects a grading error on an existing attempt (coordinator 2026-12-09): the same source bytes, the same referee,
# both routes under the current classify(); it changes a grandfathered cell's outcome only through its own row here.
REGRADE_FIELDS = ('tier', 'card', 'model', 'exact_pin', 'source_sha256', 'referee_sha256', 'original_outcome',
                  'original_grade_sha256', 'original_host', 'defect', 'new_outcome', 'regrade_grade_sha256', 'native_sha256',
                  'grading_host', 'ruling')
LANE_FIELDS = ('lane', 'manifest', 'manifest_sha256', 'host', 'toolchains', 'models', 'requested_model',
               'effort', 'sealed_after', 'ruling', 'admitted_commit')
INFLIGHT_CELL_FIELDS = ('lane', 'tier', 'card', 'model', 'exact_pin')
# A recorded receipt field shown wrong by evidence (never by editing the receipt): scoring/receipt-corrections.csv.
CORRECTION_FIELDS = ('tier', 'card', 'model', 'exact_pin', 'attempt_id', 'field', 'recorded', 'effective_not_before',
                     'evidence', 'ruling')
CORRECTABLE = ('started',)

# Lanes launched before the launcher existed (coordinator's ruling, 2026-12-09), by manifest
# SHA-256. Closed: a lane leaves when its cells are published; none is added except on Glenn's own order.
ADMITTED_LANES = {
    'emma-hydrogen-redo-20261209': '7455b75ed406e5fa2a838b21576266305d9a0088eb2b1b3e3925e26d0b41c4f5',
    'aurora-wonder-heavy-20261209': '7a9898c6385b43421a02886551fc5ce867d1f5f0e42b6891d90785b027e95aad',
    # Glenn's live order, 2026-12-09: Grok on the nine Frontier cards now, before the launcher can drive
    # a Nexus AI. Same seal, receipt and model-code grade rules as the lanes above.
    # The last exception: launch.py had no stage/finish mode on 2026-12-09; once it lands, every lane uses it.
    'rowan-grok-frontier-20261209': 'a31b075c6afdb7c033c8971a781dec1ef012d7ef3972a691a78a30e44ca83bbc',
}
HEX = re.compile(r'[a-f0-9]{64}')
# Narrow, cited exceptions (coordinator 2026-12-09):
# - a hold on red or crashing model code is admitted only for a sandbox denial that broke the solver's own commands, citing
#   the denial event line and the events file's SHA-256, with a rerun that supersedes it; the real native verdict is kept;
# - a fail with no native grade is admitted only when the model deleted its own owned file and ended normally, citing the
#   delete event and the events file's SHA-256, with the seal showing no owned file.
CITED_EVENT = re.compile(r'event: \S.*; events_sha256: [a-f0-9]{64}')
DELETED_OWN_FILE = 'model-deleted-owned-file'
BREACH = re.compile(r'breach:[1-6]\s+\S.*')
BREACH_CITED = re.compile(r'breach:[1-6]\s+\S')
# The commit that introduced scoring/protocol-grandfathered.csv. A breach withdrawal of a pre-protocol
# cell is checked against the list as it was there, never against the current file (its row is removed).
GRANDFATHER_ORIGIN = '34833423ab03a3fb9898939f2cb165170a83519a'


def tier_limit_fail(tier, model, limit):
    """The scoped exception: tier-placement limits under which a timeout counts as a fail."""
    return (tier == 'Flash' and model == 'inky' and limit == '10m') or (tier == 'Frontier' and limit == '2h')


def read_csv(path, fields):
    if not path.exists():
        return []
    with path.open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        if tuple(reader.fieldnames or ()) != fields:
            raise ValueError(f'Invalid header in {path.name}')
        return list(reader)


def file_hashes(text, what, cell):
    try:
        value = json.loads(text) if text else None
    except ValueError:
        value = None
    if not isinstance(value, dict) or not all(
            isinstance(k, str) and k and isinstance(v, str) and HEX.fullmatch(v) for k, v in value.items()):
        raise ValueError(f'Seal check missing: {what} is not a file-to-SHA-256 map: {cell}')
    return value


def toolchain_map(text):
    try:
        tools = json.loads(text or 'null')
    except ValueError:
        return None
    if not isinstance(tools, dict) or not tools or not all(
            isinstance(k, str) and k.strip() and isinstance(v, str) and v.strip() for k, v in tools.items()):
        return None
    return tools


def utc(text):
    from datetime import datetime
    try:
        stamp = datetime.fromisoformat(text.replace('Z', '+00:00'))
    except (ValueError, AttributeError):
        return None
    return stamp if stamp.tzinfo else None


def verify_lanes(root, by_id, read_at):
    """Refuse an attempt from a lane that is not admitted, or outside what its lane admits."""
    lanes = {}
    for row in read_csv(root / 'scoring/inflight-lanes.csv', LANE_FIELDS):
        lane = row['lane']
        if lane in lanes or ADMITTED_LANES.get(lane) != row['manifest_sha256']:
            raise ValueError(f'In-flight lane not admitted (closed list): {lane}')
        try:
            models = json.loads(row['models'])
        except ValueError:
            models = None
        if (not row['host'].strip() or not toolchain_map(row['toolchains']) or not row['ruling'].strip()
                or not isinstance(models, list) or not models or not row['effort'].strip()
                or (row['sealed_after'] and not utc(row['sealed_after']))
                or not re.fullmatch(r'[0-9a-f]{40}', row['admitted_commit'])):
            raise ValueError(f'In-flight lane needs host, toolchains, models, effort, ruling and admitting commit: {lane}')
        admitted = list(csv.DictReader(read_at(row['admitted_commit'], 'scoring/inflight-lanes.csv').splitlines()))
        if not any(r['lane'] == lane and r['manifest_sha256'] == row['manifest_sha256'] for r in admitted):
            raise ValueError(f'In-flight lane is not in the list at its admitting commit: {lane}')
        lanes[lane] = dict(row, models=models)
    cells = set()
    for row in read_csv(root / 'scoring/inflight-cells.csv', INFLIGHT_CELL_FIELDS):
        key = tuple(row[f] for f in INFLIGHT_CELL_FIELDS)
        if row['lane'] not in lanes or key in cells:
            raise ValueError(f'In-flight cell of an unlisted lane, or listed twice: {key}')
        cells.add(key)
    for lane in lanes.values():
        at = read_at(lane['admitted_commit'], 'scoring/inflight-cells.csv')
        admitted = {tuple(r[f] for f in INFLIGHT_CELL_FIELDS) for r in csv.DictReader(at.splitlines())}
        if not {c for c in cells if c[0] == lane['lane']} <= admitted:
            raise ValueError(f'In-flight cells added after admission: {lane["lane"]}')

    for row in by_id.values():
        if not row['lane']:
            continue
        cell = row['tier'], row['card'], row['model']
        lane = lanes.get(row['lane'])
        if lane is None:
            raise ValueError(f'Attempt from a lane not on the in-flight list: {row["lane"]}: {cell}')
        if (row['lane'], *cell, row['exact_pin']) not in cells:
            raise ValueError(f'Cell is not in its in-flight lane: {cell}')
        if row['model'] not in lane['models'] or row['effort'].lower() != lane['effort'].lower():
            raise ValueError(f'In-flight attempt model or effort differs from its lane: {cell}')
        if lane['requested_model'] and row['requested_model'] != lane['requested_model']:
            raise ValueError(f'In-flight attempt launched a different model than its lane admits: {cell}')
        if lane['sealed_after']:
            sealed = utc(row['sealed_utc'])
            if sealed is None or sealed <= utc(lane['sealed_after']):
                raise ValueError(f'In-flight seal is not after its lane\'s cut-off: {cell}')
    verify_corrections(root, by_id, lanes)


def verify_corrections(root, by_id, lanes):
    """Refuse a receipt correction that names no attempt, a field that cannot be corrected, no evidence or ruling, a
    corrected start earlier than the recorded one, or one after the attempt's own seal. The lane cut-off still applies to
    the seal (verify_lanes). Only an attempt with a correction row has its recorded start replaced, by the corrected value."""
    seen = set()
    for row in read_csv(root / 'scoring/receipt-corrections.csv', CORRECTION_FIELDS):
        key = (row['attempt_id'], row['field'])
        attempt = by_id.get(row['attempt_id'])
        cell = row['tier'], row['card'], row['model']
        if (key in seen or attempt is None or (attempt['tier'], attempt['card'], attempt['model'], attempt['exact_pin'])
                != (*cell, row['exact_pin'])):
            raise ValueError(f'Receipt correction for no recorded attempt, or listed twice: {cell}')
        seen.add(key)
        effective, recorded = utc(row['effective_not_before']), utc(row['recorded'])
        if (row['field'] not in CORRECTABLE or effective is None or recorded is None
                or not row['evidence'].strip() or not row['ruling'].strip()):
            raise ValueError(f'Receipt correction needs a correctable field, both times, evidence and a ruling: {cell}')
        sealed = utc(attempt['sealed_utc'])
        if effective <= recorded:
            raise ValueError(f'A start correction only moves a placeholder later, never earlier: {cell}')
        if sealed is not None and effective > sealed:
            raise ValueError(f'Corrected start is after the attempt\'s own seal: {cell}')


def check_attempt(row):
    """Refuse one attempts.csv row that breaks the protocol on its own."""
    cell = row['tier'], row['card'], row['model']
    verdict = row['verdict']
    if verdict not in VERDICTS:
        raise ValueError(f'Unknown verdict {verdict!r}: {cell}')
    if not row['attempt_id'].strip() or not HEX.fullmatch(row['exact_pin']):
        raise ValueError(f'Attempt without an ID or exact pin: {cell}')
    for field in ('harness', 'requested_model', 'effort'):
        if not row[field].strip():
            raise ValueError(f'Receipt lacks {field}: {cell}')
    if row['lane']:
        # an admitted in-flight lane: no launcher, toolchains recorded once for the lane's host
        if row['preflight'] != 'inflight' or row['toolchains'].strip():
            raise ValueError(f'In-flight attempt must say preflight=inflight and leave toolchains to its lane: {cell}')
        if verdict == 'fail' and row['code_origin'] != 'model':
            raise ValueError(f'An in-flight fail needs model-written code graded red or a crash: {cell}')
    else:
        if not toolchain_map(row['toolchains']):
            raise ValueError(f'Receipt lacks toolchain versions: {cell}')
        if row['preflight'] != 'pass':
            raise ValueError(f'Attempt did not pass pre-flight: {cell}')
    if not HEX.fullmatch(row['receipt_sha256']):
        raise ValueError(f'Attempt without a receipt hash: {cell}')
    if row['native'] not in NATIVE or row['code_origin'] not in ORIGINS:
        raise ValueError(f'Native grade or code origin not recorded: {cell}')

    if verdict in ('pass', 'fail', 'timeout'):
        source = file_hashes(row['source_sha256'], 'source_sha256', cell)
        sealed = file_hashes(row['sealed_sha256'], 'sealed_sha256', cell)
        if source != sealed:
            raise ValueError(f'Sealed bytes differ from the solver\'s files: {cell}')
        if verdict == 'pass' and (not source or row['native'] != 'green' or row['code_origin'] != 'model'):
            raise ValueError(f'A pass needs model-written code graded green: {cell}')
        deleted = verdict == 'fail' and row['cause'].partition(':')[0] == DELETED_OWN_FILE
        if deleted and (row['native'] != 'none' or sealed or not CITED_EVENT.search(row['cause'])
                        or 'normal end' not in row['cause']):
            raise ValueError(f'A deleted-own-file fail needs no native grade, no sealed file, the cited delete event and a '
                             f'normal end: {cell}')
        if verdict == 'fail' and not deleted and row['native'] not in ('red', 'crash'):
            raise ValueError(f'A fail needs a red or crash native grade: {cell}')
        if verdict == 'timeout' and not row['limit'].strip():
            raise ValueError(f'A timeout must name its limit: {cell}')

    if verdict == 'hold':
        kind, _, detail = row['cause'].partition(':')
        if kind not in HOLD_CAUSES or not detail.strip():
            raise ValueError(f'Hold without a named cause from {HOLD_CAUSES}: {cell}')
        if row['code_origin'] == 'model' and row['native'] in ('red', 'crash') and not (
                kind == 'sandbox-denial' and CITED_EVENT.search(detail) and row['resolution'].startswith('rerun:')):
            raise ValueError(f'Hold on model-written code that is {row["native"]}: that is a fail: {cell}')
    if verdict == 'interrupted':
        kind, _, detail = row['cause'].partition(':')
        if kind not in INTERRUPTION_CAUSES or not detail.strip():
            raise ValueError(f'Interruption without a named cause from {INTERRUPTION_CAUSES}: {cell}')
    if verdict in ('hold', 'interrupted'):
        res = row['resolution']
        if not (res == 'rerun-queued' or (res.startswith('rerun:') and res[6:].strip())
                or (res.startswith('resolved:') and res[9:].strip())):
            raise ValueError(f'{verdict.capitalize()} neither rerun nor resolved: {cell}')
    elif row['resolution'] or (row['cause'] and not (verdict == 'fail' and row['cause'].partition(':')[0] == DELETED_OWN_FILE)):
        raise ValueError(f'Cause or resolution on a {verdict}: {cell}')
    if bool(row['replaces']) != bool(row['breach']) or (row['breach'] and not BREACH.fullmatch(row['breach'])):
        raise ValueError(f'A replacement must cite the protocol breach (breach:<section> <what>): {cell}')


def scored_attempts(attempts):
    """Validate every attempt and return the one standing scored attempt per cell."""
    by_id = {}
    for row in attempts:
        check_attempt(row)
        if row['attempt_id'] in by_id:
            raise ValueError(f'Duplicate attempt ID: {row["attempt_id"]}')
        by_id[row['attempt_id']] = row
    replaced = set()
    for row in attempts:
        cell = row['tier'], row['card'], row['model']
        targets = [row['replaces']] if row['replaces'] else []
        if row['resolution'].startswith('rerun:'):
            targets.append(row['resolution'][6:])
        for target in targets:
            other = by_id.get(target)
            if other is None or (other['tier'], other['card'], other['model']) != cell:
                raise ValueError(f'Rerun reference to an unknown attempt of this cell: {cell}')
        if row['replaces']:
            if by_id[row['replaces']]['verdict'] not in ('pass', 'fail', 'timeout'):
                raise ValueError(f'Only a scored attempt is replaced on a breach: {cell}')
            replaced.add(row['replaces'])
    standing = {}
    for row in attempts:
        if row['verdict'] in ('pass', 'fail', 'timeout') and row['attempt_id'] not in replaced:
            cell = row['tier'], row['card'], row['model']
            if cell in standing:
                raise ValueError(f'Two scored attempts on one cell; a rerun must cite a breach: {cell}')
            standing[cell] = row
    return standing, by_id


def git_reader(root, commit):
    def read(path):
        done = subprocess.run(['git', '-C', str(root), 'show', f'{commit}:{path}'],
                              capture_output=True, text=True)
        if done.returncode:
            raise ValueError(f'Cannot read {path} at the protocol epoch {commit[:12]}: '
                             f'{done.stderr.strip()} (CI needs the full history)')
        return done.stdout
    return read


def epoch_published(read):
    """(cells, withdrawals) as published at the epoch."""
    rows = list(csv.DictReader(read('docs/RESULTS.csv').splitlines()))
    cells = {(r['Tier'], r['Card'], m): v for r in rows for m, v in r.items()
             if m not in ('Tier', 'Language', 'Card') and v}
    withdrawn = {(r['tier'], r['card'], r['model'], r['exact_pin'])
                 for r in csv.DictReader(read('docs/history/withdrawn-grades.csv').splitlines())}
    return cells, withdrawn


def verify_protocol(root, live, pins, attributions, read_epoch=None, read_at=None):
    """live: (tier, card, model) -> outcome; pins: (tier, card) -> exact pin;
    attributions: (tier, card, model) -> accepted attribution row."""
    attempts = read_csv(root / 'scoring/attempts.csv', ATTEMPT_FIELDS)
    standing, by_id = scored_attempts(attempts)
    verify_lanes(root, by_id, read_at or (lambda commit, path: git_reader(root, commit)(path)))

    grandfather = read_csv(root / 'scoring/protocol-grandfathered.csv', GRANDFATHER_FIELDS)
    old_cells, old_withdrawals = {}, set()
    for row in grandfather:
        if row['commit'] != EPOCH:
            raise ValueError(f'Grandfather row from another commit: {row["card"]} / {row["model"]}')
        key = row['tier'], row['card'], row['model']
        if row['kind'] == 'cell' and key not in old_cells:
            old_cells[key] = row
        elif row['kind'] == 'withdrawal' and (*key, row['exact_pin']) not in old_withdrawals:
            old_withdrawals.add((*key, row['exact_pin']))
        else:
            raise ValueError(f'Invalid or duplicate grandfather row: {key}')
    if grandfather:
        epoch_cells, epoch_withdrawn = epoch_published(read_epoch or git_reader(root, EPOCH))
        for key, row in old_cells.items():
            if epoch_cells.get(key) != row['outcome']:
                raise ValueError(f'Grandfathered cell was not published at the epoch: {key}')
        if not old_withdrawals <= epoch_withdrawn:
            raise ValueError(f'Grandfathered withdrawal was not recorded at the epoch: '
                             f'{sorted(old_withdrawals - epoch_withdrawn)[:3]}')

    regrades = {}
    for r in read_csv(root / 'scoring/regrades.csv', REGRADE_FIELDS):
        key = r['tier'], r['card'], r['model']
        if (key in regrades or key not in old_cells or r['exact_pin'] != old_cells[key]['exact_pin']
                or r['original_outcome'] != old_cells[key]['outcome'] or r['new_outcome'] not in ('pass', 'fail')
                or not all(HEX.fullmatch(r[f]) for f in ('referee_sha256', 'original_grade_sha256', 'regrade_grade_sha256', 'native_sha256'))
                or not all(r[f].strip() for f in ('original_host', 'defect', 'grading_host', 'ruling'))):
            raise ValueError(f'Regrade without its grandfathered cell, named original grade, host, defect and hashes: {key}')
        attributed = attributions.get(key)
        if (attributed is None or json.loads(attributed['source_sha256'] or '{}') != file_hashes(r['source_sha256'], 'source_sha256', key)
                or attributed['grade_sha256'] != r['regrade_grade_sha256'] or attributed['outcome'] != r['new_outcome']):
            raise ValueError(f'Regrade bytes or grade differ from the published attribution: {key}')
        regrades[key] = r
    for key, row in old_cells.items():
        expected = regrades[key]['new_outcome'] if key in regrades else row['outcome']
        if live.get(key) != expected or pins.get(key[:2]) != row['exact_pin']:
            raise ValueError(f'Grandfathered cell changed since the epoch; remove its row and '
                             f'publish it through attempts.csv: {key}')

    for key, outcome in live.items():
        if key in old_cells:
            continue
        row = standing.get(key)
        if row is None:
            raise ValueError(f'Published cell without a protocol attempt: {key}')
        verdict = row['verdict']
        if verdict == 'timeout':
            if not tier_limit_fail(key[0], key[2], row['limit']):
                raise ValueError(f'A timeout is not a fail outside the tier-placement limits: {key}')
            verdict = 'fail'
        if verdict != outcome or row['exact_pin'] != pins.get(key[:2]):
            raise ValueError(f'Published grade differs from its protocol attempt: {key}')
        attributed = attributions.get(key)
        if attributed is not None and row['verdict'] != 'timeout':
            source = json.loads(attributed['source_sha256'] or '{}')
            if isinstance(source, dict) and source != json.loads(row['sealed_sha256']):
                raise ValueError(f'Attributed source differs from the sealed bytes: {key}')

    origin_cells = None
    for row in read_csv_loose(root / 'docs/history/withdrawn-grades.csv'):
        key = row['tier'], row['card'], row['model']
        if (*key, row['exact_pin']) in old_withdrawals:
            continue
        if BREACH_CITED.search(row.get('superseding_ruling') or ''):
            if origin_cells is None:
                reader = read_at or (lambda commit, path: git_reader(root, commit)(path))
                origin_cells = {(r['tier'], r['card'], r['model'], r['exact_pin'])
                                for r in csv.DictReader(reader(GRANDFATHER_ORIGIN,
                                                               'scoring/protocol-grandfathered.csv').splitlines())
                                if r['kind'] == 'cell'}
            if (*key, row['exact_pin']) in origin_cells:
                continue  # a pre-protocol original withdrawn for a cited breach
        reasons = [a for a in by_id.values() if (a['tier'], a['card'], a['model']) == key and
                   a['exact_pin'] == row['exact_pin'] and
                   (a['verdict'] in ('hold', 'interrupted') or a['attempt_id'] in
                    {b['replaces'] for b in by_id.values()})]
        if not reasons:
            raise ValueError(f'Withdrawal without a recorded hold, interruption or breach: {key}')


def read_csv_loose(path):
    if not path.exists():
        return []
    with path.open(newline='', encoding='utf-8') as stream:
        return list(csv.DictReader(stream))
