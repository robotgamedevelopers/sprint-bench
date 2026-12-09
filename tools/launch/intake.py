#!/usr/bin/env python3
"""Grader intake for launch.py attempts (docs/PROTOCOL.md): one script every grader uses.

  python3 tools/launch/intake.py manifest <attempts-root> <manifest.json> [--model ID ...]
      An immutable batch manifest of the attempts under <attempts-root> (<Tier>/<model-id>/<pin>/receipt.json, as
      launch.py writes them): per cell tier, card, model, requested_model, effort, exact_pin, attempt dir, state,
      receipt_sha256, sealed_sha256. Refuses to overwrite; prints the manifest's sha256.

  python3 tools/launch/intake.py inputs <manifest.json> <manifest-sha256> <dest> [--model ID ...]
      Verifies each listed attempt and writes <dest>/<requested_model>/<exact_pin>/answer.json for the grader:
      exact_pin, files (the sealed bytes as text), model_label, requested_model, effort, returned_model, receipt
      path and sha256. Lists, never grades, the rest: timed out or interrupted (named, not fails), refused.

A cell is a grader input only if: every owned file is sealed (the receipt's owned set, or the packet's with --packets); its receipt hashes to the manifest's receipt_sha256; preflight is "pass" with
toolchain versions recorded; state is "finished"; seal_check is "match" and every sealed file on disk hashes to
sealed_sha256 == source_sha256; the receipt names harness, requested_model and effort. The returned model comes
from <attempt>/run/provider-responses.jsonl when the harness reported one, else "unavailable": the explicit launch
model and effort are the attribution either way (PROTOCOL.md section 2). A returned model that differs from the
requested one is refused.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import sys
from pathlib import Path

sha = lambda b: hashlib.sha256(b).hexdigest()


def receipts(root: Path):
    for p in sorted(root.glob('*/*/*/receipt.json')):
        yield p


def manifest(root: Path, out: Path, models) -> str:
    if out.exists():
        raise SystemExit(f'refuse: {out} exists (manifests are immutable)')
    cells = []
    for p in receipts(root):
        raw = p.read_bytes(); r = json.loads(raw)
        if models and r.get('requested_model') not in models:
            continue
        if 'state' not in r:
            continue  # still running: not in this batch
        cells.append(dict(tier=r['tier'], card=r['card'], model=r['model'], requested_model=r['requested_model'],
                          effort=r['effort'], exact_pin=r['exact_pin'], attempt=str(p.parent), state=r['state'],
                          preflight=r.get('preflight'), receipt_sha256=sha(raw), sealed_sha256=r.get('sealed_sha256')))
    body = json.dumps({'root': str(root), 'cells': cells}, indent=1, sort_keys=True).encode() + b'\n'
    out.write_bytes(body); out.chmod(0o444)
    return sha(body)


PACKETS = None  # a sprint-bench checkout (--packets) to read the owned set of receipts that predate receipt['owned']


def owned_from_packet(r) -> list:
    import re
    (pkg,) = list((PACKETS / 'extra' / r['tier'].lower()).rglob(r['card'] + '.md'))
    m = re.search(r'^owned: (.+)$', pkg.read_text(encoding='utf-8'), re.M)
    return [p for p in re.split(r'[,\s]+', m.group(1)) if p] if m else []


def returned_model(attempt: Path) -> str:
    p = attempt / 'run' / 'provider-responses.jsonl'
    seen = set()
    if p.is_file():
        for line in p.read_text().splitlines():
            if line.strip():
                m = json.loads(line).get('model')
                if m:
                    seen.add(m)
    if len(seen) > 1:
        raise ValueError(f'more than one returned model: {sorted(seen)}')
    return seen.pop() if seen else 'unavailable'


def check(cell) -> dict:
    """The verified grader input for one manifest cell, or raise ValueError with the reason."""
    attempt = Path(cell['attempt'])
    raw = (attempt / 'receipt.json').read_bytes()
    if sha(raw) != cell['receipt_sha256']:
        raise ValueError('receipt changed since the manifest')
    r = json.loads(raw)
    for k in ('harness', 'requested_model', 'effort'):
        if not r.get(k):
            raise ValueError(f'receipt lacks {k}')
    if r.get('preflight') != 'pass' or not r.get('toolchains'):
        raise ValueError('pre-flight did not pass or no toolchain versions recorded')
    if r.get('state') != 'finished':
        raise ValueError(f"not a finished attempt: {r.get('state')} {r.get('cause') or ''}".strip())
    if r.get('seal_check') != 'match' or r.get('sealed_sha256') != r.get('source_sha256'):
        raise ValueError('seal check missing or sealed bytes differ from the solver files')
    owned = r.get('owned') or (owned_from_packet(r) if PACKETS else None)
    if not r['sealed_sha256']:
        raise ValueError('no owned file sealed (empty owned set)')
    if owned is not None and set(r['sealed_sha256']) != set(owned):
        raise ValueError(f"sealed files {sorted(r['sealed_sha256'])} differ from the owned set {sorted(owned)}")
    files = {}
    for name, h in r['sealed_sha256'].items():
        b = (attempt / 'sealed' / name).read_bytes()
        if sha(b) != h:
            raise ValueError(f'sealed file {name} differs from its receipt hash')
        files[name] = b.decode('utf-8')
    got = returned_model(attempt)
    if got not in ('unavailable', r['requested_model']):
        raise ValueError(f"returned model {got} differs from the requested {r['requested_model']}")
    return dict(exact_pin=r['exact_pin'], files=files, model_label=r['model'], requested_model=r['requested_model'],
                effort=r['effort'], returned_model=got, tier=r['tier'], card=r['card'], attempt_id=r.get('attempt_id'),
                receipt=str(attempt / 'receipt.json'), receipt_sha256=cell['receipt_sha256'])


def inputs(man: Path, man_sha: str, dest: Path, models) -> dict:
    raw = man.read_bytes()
    if sha(raw) != man_sha:
        raise SystemExit('refuse: the manifest does not hash to the given sha256')
    report = {'input': [], 'not_input': []}
    for cell in json.loads(raw)['cells']:
        if models and cell['requested_model'] not in models:
            continue
        try:
            a = check(cell)
        except (ValueError, OSError, UnicodeDecodeError) as exc:
            report['not_input'].append([cell['tier'], cell['requested_model'], cell['card'], str(exc)]); continue
        d = dest / a['requested_model'] / a['exact_pin']
        if d.exists():
            raise SystemExit(f'refuse: {d} exists')
        d.mkdir(parents=True)
        (d / 'answer.json').write_text(json.dumps(a, indent=1, ensure_ascii=False) + '\n', encoding='utf-8')
        report['input'].append([a['tier'], a['requested_model'], a['card'], a['returned_model']])
    return report


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    sub = ap.add_subparsers(dest='cmd', required=True)
    m = sub.add_parser('manifest'); m.add_argument('root', type=Path); m.add_argument('out', type=Path)
    m.add_argument('--model', action='append', default=[])
    i = sub.add_parser('inputs'); i.add_argument('manifest', type=Path); i.add_argument('sha256')
    i.add_argument('dest', type=Path); i.add_argument('--model', action='append', default=[])
    i.add_argument('--packets', type=Path, help='sprint-bench checkout: owned sets for receipts without one')
    a = ap.parse_args(argv)
    if a.cmd == 'manifest':
        print(manifest(a.root, a.out, a.model))
    else:
        global PACKETS
        PACKETS = a.packets
        rep = inputs(a.manifest, a.sha256, a.dest, a.model)
        for row in rep['input']:
            print('INPUT', *row)
        for row in rep['not_input']:
            print('NOT INPUT', *row)
    return 0


if __name__ == '__main__':
    sys.exit(main())
