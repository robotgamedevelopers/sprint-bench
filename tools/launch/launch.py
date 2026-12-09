#!/usr/bin/env python3
"""The one launcher for sprint-bench attempts (docs/PROTOCOL.md). Every lane uses it.

  python3 tools/launch/launch.py --packet extra/flash/corpus/go2/<slot>.md --tier Flash \\
      --model 'Terra 6.1' --requested-model gpt-6.1-terra --effort medium \\
      --harness command --harness-command 'codex exec -m {model} -c effort={effort} ...' \\
      --harness-version-command 'codex --version' \\
      --wall 'nova-sandbox run --write {work} --netDeny --' --out runs/<attempt-id>

It refuses the cell (exit 3, nothing launched) unless every pre-flight check passes inside
the wall: the packet has tests/ and the checker, the toolchain runs and reports its version,
the gate runs on the starter, nothing outside the card is reachable, the SDK docs are there
when the language needs them, and the harness argv names the model and effort, starts cold
and allows checks. Then it runs the harness, seals the solver's files and writes
<out>/receipt.json, from which a scorer fills a scoring/attempts.csv row after grading.
"""
from __future__ import annotations

import argparse
import datetime
import hashlib
import json
import os
import shutil
import sys
import uuid
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from preflight import (ROOT, Packet, Refused, Wall, check_isolated, check_packet,  # noqa: E402
                       check_runs_in_wall, check_sdk_docs, check_temp_writable, prepare_work, seal,
                       toolchain_versions)
from adapters import ADAPTERS  # noqa: E402

# Languages whose packets lean on docs a model may not know; the lane supplies them.
SDK_DOCS_REQUIRED = ('goose2', 'lobster2', 'moo2')
TIERS = ('Flash', 'Pro', 'Heavy', 'Frontier')


def now():
    return datetime.datetime.now(datetime.timezone.utc).isoformat()


def preflight(packet, out, args, adapter, launch, wall_for=Wall):
    """Run every check in a scratch copy of the packet; return the receipt's pre-flight part."""
    scratch = out / 'preflight'
    prepare_work(packet, scratch, args.sdk_docs)
    wall = wall_for(args.wall, scratch)
    check_packet(packet, scratch)
    check_sdk_docs(packet, scratch, SDK_DOCS_REQUIRED)
    check_temp_writable(wall)
    versions = toolchain_versions(packet, wall)
    starter = check_runs_in_wall(packet, wall)
    check_isolated(wall, [ROOT / 'extra', ROOT / 'cards', *args.forbid])
    argv = adapter.argv(launch)
    adapter.check(argv, launch)
    shutil.rmtree(scratch)
    return {'toolchains': versions, 'starter_gate': starter, 'argv': argv,
            'harness_version': adapter.version()}


def main(argv=None, wall_for=Wall):
    p = argparse.ArgumentParser(description=__doc__.split('\n')[0])
    p.add_argument('--packet', type=Path, required=True, help='the card package <slot>.md under extra/')
    p.add_argument('--tier', choices=TIERS, required=True)
    p.add_argument('--model', required=True, help='published model name, as in tier-models.json')
    p.add_argument('--requested-model', required=True, help='the model ID handed to the harness')
    p.add_argument('--effort', required=True)
    p.add_argument('--harness', choices=sorted(ADAPTERS), required=True)
    p.add_argument('--harness-command', default='')
    p.add_argument('--harness-version-command', default='')
    p.add_argument('--wall', required=True, help='sandbox command prefix; {work} is the work directory')
    p.add_argument('--out', type=Path, required=True, help='a new directory for this attempt')
    p.add_argument('--sdk-docs', type=Path)
    p.add_argument('--forbid', type=Path, action='append', default=[],
                   help='a path that must not be reachable inside the wall (solutions archive, other runs)')
    p.add_argument('--limit', type=int, default=0, help='seconds; 0 is no limit (the default)')
    p.add_argument('--attempt-id', default='')
    args = p.parse_args(argv)

    os.environ.pop('SSH_AUTH_SOCK', None)  # no agent forwarding into any solver
    rosters = json.loads((ROOT / 'scoring/tier-models.json').read_text())
    out = args.out.resolve()
    receipt = {'attempt_id': args.attempt_id or uuid.uuid4().hex, 'tier': args.tier, 'model': args.model,
               'requested_model': args.requested_model, 'effort': args.effort, 'harness': args.harness,
               'launcher': 'tools/launch/launch.py', 'limit': f'{args.limit}s' if args.limit else ''}
    created = False
    try:
        if args.model not in rosters[args.tier]:
            raise Refused(f'attribution: {args.model} is not on the {args.tier} roster')
        if out.exists():
            raise Refused(f'{out} already exists: one directory per attempt')
        out.mkdir(parents=True)
        created = True
        packet = Packet.load(args.packet, args.tier)
        work = out / 'work'
        launch = {'model': args.requested_model, 'effort': args.effort,
                  'prompt': str(work / 'CARD.md'), 'work': str(work)}
        adapter = ADAPTERS[args.harness](vars(args))
        receipt.update(card=packet.slot, exact_pin=packet.exact_pin, language=packet.language,
                       **preflight(packet, out, args, adapter, launch, wall_for))
        receipt['preflight'] = 'pass'
    except Refused as exc:
        if created:
            shutil.rmtree(out)  # a refused cell leaves no attempt behind
        print(json.dumps({'refused': str(exc), **receipt}))
        return 3

    prepare_work(packet, work, args.sdk_docs)
    receipt['started_utc'] = now()
    (out / 'receipt.json').write_text(json.dumps(receipt, indent=1, sort_keys=True))
    rc, output = wall_for(args.wall, work).run(receipt['argv'], timeout=args.limit or None)
    receipt['finished_utc'] = now()
    receipt['rc'] = rc
    (out / 'harness.log').write_text(output or '')
    cut = adapter.interruption(rc, output or '')
    receipt['state'] = ('interrupted' if cut else 'timed-out' if rc is None else 'finished')
    if cut:
        receipt['cause'] = cut
    receipt['owned'] = list(packet.owned)
    receipt.update(seal(work, packet.owned, out / 'sealed'))
    missing = sorted(set(packet.owned) - set(receipt['sealed_sha256']))
    if missing or not receipt['sealed_sha256']:
        # Never a sealed attempt without every owned file: the grader decides from the events (a solver that
        # deleted its own file and ended on its own is a fail; a harness that lost it is ours).
        receipt['seal_check'] = f'refused: owned files missing from the solver tree: {missing or list(packet.owned)}'
        receipt['missing_owned'] = missing or list(packet.owned)
    body = json.dumps(receipt, indent=1, sort_keys=True)
    (out / 'receipt.json').write_text(body)
    print(json.dumps({'receipt': str(out / 'receipt.json'),
                      'receipt_sha256': hashlib.sha256(body.encode()).hexdigest(), 'state': receipt['state']}))
    return 0


if __name__ == '__main__':
    sys.exit(main())
