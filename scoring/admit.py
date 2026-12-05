#!/usr/bin/env python3
"""Move admitted cards from incoming/ to cards/ (READY), one admission record each.

  python3 scoring/admit.py ADMISSION.json... && python3 scoring/panel.py write <version>

An admission record is Stella's (the admission ledger): it names the card (bench_card, the name
inside a catalog, e.g. corpus/python2/humaneval-108), its BASE and its brief's SHA-256. Only the
public card moves; nothing private from the record is copied. The card must be in incoming/ with
exactly that BASE and brief, or it is refused. It is moved with `git mv`, so history follows,
and its front matter gains `admission: <SHA-256 of the record>`.
"""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def admit(record_path: Path) -> str:
    raw = record_path.read_bytes()
    rec = json.loads(raw)
    name = rec["bench_card"]
    if not re.fullmatch(r"[a-z0-9][a-z0-9./-]*", name) or ".." in name.split("/"):
        raise ValueError(f"invalid card name {name!r}")
    src = ROOT / "incoming" / (name + ".md")
    dst = ROOT / "cards" / (name + ".md")
    if dst.exists():
        raise ValueError(f"{name} is already READY")
    if not src.is_file():
        raise ValueError(f"{name} is not in incoming/")
    text = src.read_bytes()
    front, body = text[4:].split(b"\n---\n", 1)
    meta = dict(line.split(": ", 1) for line in front.decode().splitlines() if ": " in line)
    if meta.get("base") != rec["base"] or hashlib.sha256(body).hexdigest() != rec["brief_sha256"]:
        raise ValueError(f"{name}: the incoming card is not the admitted BASE and brief")
    moves = [(src, dst)]
    base = src.with_name(src.stem + ".base")
    if base.is_dir():
        moves.append((base, dst.with_name(dst.stem + ".base")))
    for a, b in moves:
        b.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "-C", str(ROOT), "mv", str(a), str(b)], check=True)
    lines = [line for line in front.decode().splitlines() if not line.startswith("admission: ")]
    lines = [line.replace("notice: incoming/", "notice: cards/", 1) for line in lines]
    lines.append("admission: " + hashlib.sha256(raw).hexdigest())
    dst.write_bytes(("---\n" + "\n".join(lines) + "\n---\n").encode() + body)
    return name


def main(argv) -> int:
    if not argv:
        print(__doc__, file=sys.stderr)
        return 2
    bad = 0
    for path in argv:
        try:
            print("ready\t" + admit(Path(path)))
        except (OSError, ValueError, KeyError, subprocess.CalledProcessError) as exc:
            bad += 1
            print(f"refused\t{path}\t{exc}")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
