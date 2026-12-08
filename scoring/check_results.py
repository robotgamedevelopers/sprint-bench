"""Verify the published summary against every selected card in RESULTS.csv."""
import csv
import json
from collections import Counter
from pathlib import Path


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
    with rulings.open(newline='') as stream:
        for row in csv.DictReader(stream):
            actual = by_card[row['tier'], row['card']][row['model']]
            if actual != row['outcome']:
                raise ValueError(f"First-attempt ruling differs for {row['card']} / {row['model']}")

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
