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
"""
from __future__ import annotations

import csv
import json
import re
import subprocess

# The main commit at which this protocol was adopted. Every grandfather row names it.
EPOCH = '3ce5ee1ec55cb58421726c797e90974e3b2ac492'

HOLD_CAUSES = ('missing-toolchain', 'our-kill', 'sandbox-denial', 'missing-referee')
INTERRUPTION_CAUSES = ('usage-limit', 'driver-restart')
VERDICTS = ('pass', 'fail', 'timeout', 'hold', 'interrupted')
NATIVE = ('green', 'red', 'crash', 'none')
ORIGINS = ('model', 'starter', 'none')
ATTEMPT_FIELDS = ('tier', 'card', 'model', 'exact_pin', 'attempt_id', 'harness', 'requested_model',
                  'effort', 'toolchains', 'preflight', 'source_sha256', 'sealed_sha256', 'verdict',
                  'limit', 'native', 'code_origin', 'cause', 'resolution', 'replaces', 'breach',
                  'receipt_sha256')
GRANDFATHER_FIELDS = ('kind', 'tier', 'card', 'model', 'exact_pin', 'outcome', 'commit')
HEX = re.compile(r'[a-f0-9]{64}')
BREACH = re.compile(r'breach:[1-6]\s+\S.*')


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
    try:
        tools = json.loads(row['toolchains'] or 'null')
    except ValueError:
        tools = None
    if not isinstance(tools, dict) or not tools or not all(
            isinstance(k, str) and k.strip() and isinstance(v, str) and v.strip() for k, v in tools.items()):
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
        if verdict == 'fail' and row['native'] not in ('red', 'crash'):
            raise ValueError(f'A fail needs a red or crash native grade: {cell}')
        if verdict == 'timeout' and not row['limit'].strip():
            raise ValueError(f'A timeout must name its limit: {cell}')

    if verdict == 'hold':
        kind, _, detail = row['cause'].partition(':')
        if kind not in HOLD_CAUSES or not detail.strip():
            raise ValueError(f'Hold without a named cause from {HOLD_CAUSES}: {cell}')
        if row['code_origin'] == 'model' and row['native'] in ('red', 'crash'):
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
    elif row['cause'] or row['resolution']:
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


def verify_protocol(root, live, pins, attributions, read_epoch=None):
    """live: (tier, card, model) -> outcome; pins: (tier, card) -> exact pin;
    attributions: (tier, card, model) -> accepted attribution row."""
    attempts = read_csv(root / 'scoring/attempts.csv', ATTEMPT_FIELDS)
    standing, by_id = scored_attempts(attempts)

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

    for key, row in old_cells.items():
        if live.get(key) != row['outcome'] or pins.get(key[:2]) != row['exact_pin']:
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

    for row in read_csv_loose(root / 'docs/history/withdrawn-grades.csv'):
        key = row['tier'], row['card'], row['model']
        if (*key, row['exact_pin']) in old_withdrawals:
            continue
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
