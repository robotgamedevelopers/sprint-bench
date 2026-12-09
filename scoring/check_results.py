"""Verify the published summary against every selected card in RESULTS.csv."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

from protocol import verify_protocol
from revised_scores import package_identity


def package_pins(root, tiers):
    # The public slot can differ from both the browse filename and the package filename.
    pins = {}
    for tier in tiers:
        for identity in (root / 'extra' / tier.lower()).rglob('*.identity.json'):
            package = identity.with_suffix('').with_suffix('.md')
            meta, pin = package_identity(package)
            key = tier, meta['slot']
            if key in pins:
                raise ValueError(f'Duplicate public package slot: {key}')
            pins[key] = pin
    return pins


def verify_attributions(root, scores):
    live = {(tier, card, model): outcome for (tier, card), marks in scores.items()
            for model, outcome in marks.items() if outcome}
    pins = package_pins(root, {tier for tier, _, _ in live})

    accepted = set()
    with (root / 'scoring/accepted-model-attributions.csv').open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        required = {'tier', 'card', 'model', 'exact_pin', 'outcome', 'job', 'source_sha256',
                    'submission_sha256', 'runtime_evidence_sha256', 'proof_index_sha256',
                    'native_sha256', 'grade_sha256'}
        if not required.issubset(reader.fieldnames or ()):
            raise ValueError('Invalid model attribution header')
        for row in reader:
            cell = row['tier'], row['card'], row['model']
            if cell in accepted or cell not in live or row['outcome'] != live[cell]:
                raise ValueError(f'Duplicate or unmatched model attribution: {cell}')
            if row['exact_pin'] != pins.get(cell[:2]):
                raise ValueError(f'Model attribution differs from current package: {cell}')
            sources = json.loads(row['source_sha256'])
            if isinstance(sources, str):
                source_hashes = [sources]
            elif isinstance(sources, dict):
                source_hashes = list(sources.values())
            else:
                raise ValueError(f'Invalid attributed source list: {cell}')
            if row['outcome'] == 'pass' and not source_hashes:
                raise ValueError(f'Missing attributed source list: {cell}')
            hashes = [row['runtime_evidence_sha256'], row['proof_index_sha256'],
                      row['grade_sha256'], *source_hashes]
            # A solver deadline can have a terminal grade and no submitted program.
            hashes.extend(row[k] for k in ('submission_sha256', 'native_sha256') if row[k])
            if (not row['job'].strip() or
                    any(not isinstance(h, str) or not re.fullmatch(r'[a-f0-9]{64}', h) for h in hashes)):
                raise ValueError(f'Invalid attribution proof reference: {cell}')
            accepted.add(cell)
    # Glenn confirmed model attribution for these archived Pro-roster runs.
    confirmed = {'Grok', 'DeepSeek v4.1 Flash', 'DeepSeek v4.0 Pro',
                 'Haiku 5.5', 'Sonnet 5.5', 'MiniMax M4'}
    confirmed_by_tier = {
        # Explicit-launch Pro attributions (Glenn, live 2026-12-09), each with a first-attempt ruling.
        'Pro': confirmed | {'Luna 6.0', 'Sol 6.2', 'Terra 6.1'},
        'Flash': {'DeepSeek v4.1 Flash', 'Grok', 'Haiku 5.5', 'Sonnet 5.5', 'Luna 6.0', 'Terra 6.1'},
        'Heavy': {'Grok', 'MiniMax M4', 'DeepSeek v4.0 Pro', 'DeepSeek v4.1 Flash', 'Haiku 5.5',
                  'Sonnet 5.5', 'Opus 5.5', 'Fable 5.2', 'Luna 6.0', 'Terra 6.1', 'Sol 6.2', 'Astra 6.2'},
    }
    # A withdrawn (pin, model) can return only through an accepted attribution, never the archive.
    withdrawn = set()
    withdrawals = root / 'docs/history/withdrawn-grades.csv'
    if withdrawals.exists():
        with withdrawals.open(newline='', encoding='utf-8') as stream:
            withdrawn = {(row['exact_pin'], row['model']) for row in csv.DictReader(stream)}
    archive = root / 'docs/history/model-attribution.csv'
    if archive.exists():
        with archive.open(newline='') as stream:
            for row in csv.DictReader(stream):
                for tier, models in confirmed_by_tier.items():
                    cell = (tier, row['card'], row['model'])
                    if (row["model"] in models and cell in live and row['exact_pin'] == pins.get(cell[:2])
                            and row['previous_outcome'] == live[cell]):
                        if (row['exact_pin'], row['model']) in withdrawn:
                            if cell not in accepted:
                                raise ValueError(f'Withdrawn grade republished from the archive: {cell}')
                            continue
                        accepted.add(cell)
    if live.keys() != accepted:
        raise ValueError(f'Published grades missing model attribution: {sorted(live.keys() - accepted)[:5]}')


def verify_summary_order(text):
    """Glenn's rule: each tier table is sorted by successful cards, most first, then by model name."""
    tier, rows = None, {}
    for line in text.splitlines():
        if line.startswith('## '):
            tier = line[3:].strip()
        elif (tier and line.startswith('| ') and line != '| Model | Successful | Failed | Not Attempted |'
              and not line.startswith('|---')):
            model, solves, *_ = (cell.strip() for cell in line.strip('|').split('|'))
            rows.setdefault(tier, []).append((-int(solves), model.lower(), model))
    for tier, ranked in rows.items():
        if ranked != sorted(ranked):
            expected = [model for *_, model in sorted(ranked)]
            raise ValueError(f'{tier} summary is not sorted by successful cards, then model name: '
                             f'expected {expected}')


def verify(docs):
    tiers = ('Flash', 'Pro', 'Heavy', 'Frontier')
    aliases = {'M4': 'MiniMax M4'}
    rosters = json.loads((docs.parent / 'scoring/tier-models.json').read_text())
    if set(rosters) != set(tiers) or any(
        not names or len(names) != len(set(names)) for names in rosters.values()
    ):
        raise ValueError('Invalid tier model roster')
    counts = Counter()
    totals = Counter()
    cards = set()
    published = {}
    with (docs / 'RESULTS.csv').open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        if fields[:3] != ['Tier', 'Language', 'Card'] or len(fields) != len(set(fields)):
            raise ValueError('Invalid CSV header')
        if {'Luna', 'Terra', 'Spark'}.intersection(fields):
            raise ValueError('Unversioned model in CSV header')
        models = {aliases.get(c, c) for c in fields[3:]}
        expected_models = set().union(*rosters.values())
        if set(fields[3:]) != expected_models:
            raise ValueError('CSV columns differ from the model rosters')
        for row in reader:
            tier = row['Tier']
            key = tier, row['Language'], row['Card']
            if tier not in tiers or key in cards or None in row:
                raise ValueError(f'Invalid CSV card {key}')
            cards.add(key)
            totals[tier] += 1
            published[key] = {m: row[m] for m in rosters[tier]}
            graded = set()
            for column in fields[3:]:
                model = aliases.get(column, column)
                mark = row[column]
                if mark == '':
                    continue
                if tier in rosters and model not in rosters[tier]:
                    raise ValueError(f'Ineligible grade for {tier} / {model}')
                if mark not in ('pass', 'fail') or model in graded:
                    raise ValueError(f'Invalid grade for {key} / {model}')
                counts[tier, model, mark] += 1
                graded.add(model)

    detail = {}
    for line in (docs / 'RESULTS-CARDS.md').read_text().splitlines():
        title = line.lstrip('# ')
        if line.startswith('#') and title in rosters:
            tier = title
        elif line.startswith('| '):
            cells = [c.strip().replace('<br>', ' ') for c in line.strip('|').split('|')]
            if cells[:2] == ['Language', 'Card']:
                columns = cells[2:]
                if len(columns) != len(set(columns)) or set(columns) != set(rosters[tier]):
                    raise ValueError(f'{tier} per-card headers differ from roster')
            elif cells[0] != '---':
                key = (tier, *cells[:2])
                if key in detail or len(cells) != 2 + len(columns):
                    raise ValueError(f'Invalid per-card row {key}')
                detail[key] = dict(zip(columns, ({'✅': 'pass', '❌': 'fail', '': ''}[v] for v in cells[2:])))
    if detail != published:
        raise ValueError('Per-card Markdown and CSV scores differ')

    rulings = docs.parent / 'scoring/first-attempt-rulings.csv'
    by_card = {(tier, card): marks for (tier, _, card), marks in published.items()}
    from revised_scores import verify as verify_revised
    verify_revised(docs.parent, by_card)
    verify_attributions(docs.parent, by_card)
    live = {(tier, card, model): outcome for (tier, card), marks in by_card.items()
            for model, outcome in marks.items() if outcome}
    with (docs.parent / 'scoring/accepted-model-attributions.csv').open(newline='', encoding='utf-8') as stream:
        attributed = {(r['tier'], r['card'], r['model']): r for r in csv.DictReader(stream)}
    verify_protocol(docs.parent, live, package_pins(docs.parent, {t for t, _, _ in live}), attributed)
    with rulings.open(newline='') as stream:
        for row in csv.DictReader(stream):
            actual = by_card[row['tier'], row['card']][row['model']]
            if actual != row['outcome']:
                raise ValueError(f"First-attempt ruling differs for {row['card']} / {row['model']}")

    verify_summary_order((docs / 'RESULTS.md').read_text())
    seen = set()
    tier = None
    for line in (docs / 'RESULTS.md').read_text().splitlines():
        if line.startswith('## '):
            tier = line[3:].strip()
        if not line.startswith('| ') or line == '| Model | Successful | Failed | Not Attempted |':
            continue
        model, *values = (cell.strip() for cell in line.strip('|').split('|'))
        key = tier, model
        actual = tuple(map(int, values))
        solves = counts[tier, model, 'pass']
        fails = counts[tier, model, 'fail']
        expected = solves, fails, totals[tier] - solves - fails
        if key in seen or actual != expected or sum(actual) != totals[tier]:
            raise ValueError(f'{tier} / {model}: found {actual}, expected {expected}')
        seen.add(key)
    if seen != {(tier, model) for tier in tiers for model in rosters.get(tier, models)}:
        raise ValueError('Summary model rows differ from the CSV roster')


if __name__ == '__main__':
    verify(Path(__file__).resolve().parents[1] / 'docs')
