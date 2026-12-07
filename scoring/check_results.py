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
    with (docs / 'RESULTS.csv').open(newline='', encoding='utf-8') as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames
        if fields[:3] != ['Tier', 'Language', 'Card'] or len(fields) != len(set(fields)):
            raise ValueError('Invalid CSV header')
        models = {aliases.get(c, c) for c in fields[3:]}
        for row in reader:
            tier = row['Tier']
            key = tier, row['Language'], row['Card']
            if tier not in tiers or key in cards or None in row:
                raise ValueError(f'Invalid CSV card {key}')
            cards.add(key)
            totals[tier] += 1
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

    seen = set()
    tier = None
    for line in (docs / 'RESULTS.md').read_text().splitlines():
        if line.startswith('## '):
            tier = line[3:].strip()
        if not line.startswith('| ') or line == '| Model | Successful | Failed | Not Attempted |':
            continue
        model, *values = (cell.strip() for cell in line.strip('|').split('|'))
        display_names = {'Luna': 'Luna 6.0', 'Terra': 'Terra 6.1', 'Spark': 'Muse Spark 1.3'}
        if model in display_names:
            raise ValueError(f'Missing model version in {tier} / {model}')
        model = {label: name for name, label in display_names.items()}.get(model, model)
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
