#!/usr/bin/env python3
"""Put every card in the folder the routing file names: cards/, extra/ or incoming/.

  python3 scoring/route.py ROUTING.tsv [--check]     then: python3 scoring/panel.py write <version>
  python3 scoring/route.py --move CARD FOLDER        one card, by hand (cards, extra or incoming)

The routing file is Stella's (the launch routing): a TSV with a header and the columns card,
language, directory and brief_sha256 (others ignored). It is the single source of truth for READY:
every row's card goes to its directory (cards or extra), and every card in cards/ or extra/ that
the file does not name goes back to incoming/. A row's card is a catalog name
(port/fixed/moo2/sqrt, lobster2/table-scalars, a policy card's name) or a corpus card's bare id
(humaneval-108), found under corpus/<language>/ in any folder.

Refused before anything moves: any card identity problem (scoring/identity.py: two installed cards
of one problem in one language, in any folders, or a sidecar that contradicts the card's upstream
id). Each card's <card>.identity.json moves with it.

Refused, with nothing moved (unless --skip-missing, which reports those rows and routes the rest): a row whose card is in no folder, or whose brief there is not the
routed brief_sha256 (another revision); a repeated card or wrong routing language; or a READY
placement beyond the capacity declared in scoring/catalog.py.
Moves are `git mv`, so history follows; a corpus card's <card>.base/ moves with it. --check
reports what would move and exits 1 if anything would.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import subprocess
import sys
from collections import Counter
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalog  # noqa: E402
import identity  # noqa: E402

ROOT = catalog.ROOT
FOLDERS = {"cards": catalog.READY, "extra": catalog.EXTRA, "incoming": catalog.INCOMING}


def brief_sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()[4:].split(b"\n---\n", 1)[1]).hexdigest()


def locate(card: str, root: Path = ROOT) -> Path | None:
    """The card file for a routing row's card name, in whichever folder it is."""
    found = catalog.find(card, root)
    if found:
        return found
    hits = [p for base in catalog.roots(root).values() for p in sorted(base.glob(f"corpus/*/{card}.md"))]
    if len(hits) > 1:
        raise ValueError(f"{card}: more than one corpus card has this id")
    return hits[0] if hits else None


def balance_qualified(rows: list[dict], root: Path = ROOT) -> list[dict]:
    """Keep current assignments. Fit newly approved READY requests into their language quotas.

    The caller supplies the complete approved routing table, in admission priority order.
    Every proof and identity field remains attached to its input row. An explicit extra row
    stays extra. An omitted installed card indicates a stale or incomplete approval table.
    """
    installed = {p: where for where in (catalog.READY, catalog.EXTRA)
                 for p in catalog.card_files(where, root)}
    counts = Counter(identity.derive(p, root)["language"] for p, where in installed.items()
                     if where == catalog.READY)
    catalog.check_capacity(counts.elements())
    seen = set()
    routed = []
    renamed = {}
    for path in installed:
        pin = (identity.derive(path, root)["language"], brief_sha256(path))
        renamed.setdefault(pin, []).append(path)
    for row in rows:
        path = locate(row["card"], root)
        if path is None:
            # Historical owner rows sometimes carry the original factory id. Only an exact,
            # unambiguous pin on an already installed card can reconcile that older name.
            matches = renamed.get((identity.language_key(row["language"]), row["brief_sha256"]), [])
            if len(matches) == 1:
                path = matches[0]
                row = dict(row, card=catalog.card_name(path, root))
        if path is None or path in seen:
            raise ValueError(f"{row['card']}: missing or repeated qualified card")
        seen.add(path)
        language = identity.derive(path, root)["language"]
        directory = row["directory"]
        if directory not in ("cards", "extra"):
            raise ValueError(f"{row['card']}: expected a qualified cards or extra placement")
        if installed.get(path) == catalog.READY:
            if directory != "cards":
                raise ValueError(f"{row['card']}: balance would demote an installed READY card")
        elif directory == "cards":
            if counts[language] < catalog.READY_LIMITS[language]:
                counts[language] += 1
            else:
                directory = "extra"
        routed.append(dict(row, directory=directory))
    if installed.keys() - seen:
        raise ValueError("qualified routing table omits installed READY or extra cards")
    return routed


def plan(rows: list[dict], root: Path = ROOT, skipped: list | None = None) -> list[tuple[Path, str]]:
    """(card file, target catalog) for every card that must move; ValueError when the file is refused.
    With a skipped list, a row whose card is absent or at another brief is noted there instead."""
    wanted: dict[Path, str] = {}
    ready_languages = []
    for row in rows:
        target = FOLDERS.get(row["directory"])
        if target not in (catalog.READY, catalog.EXTRA):
            raise ValueError(f"{row['card']}: directory {row['directory']!r} is not cards or extra")
        path = locate(row["card"], root)
        problem = ("in no folder of this tree" if path is None else
                   "the brief here is not the routed one (another revision)"
                   if brief_sha256(path) != row["brief_sha256"] else "")
        if problem and skipped is not None:
            skipped.append(f"{row['card']}: {problem}; not routed")
            continue
        if problem:
            raise ValueError(f"{row['card']}: {problem}")
        if path.resolve() in wanted:
            raise ValueError(f"{row['card']}: repeated routing row")
        language = identity.derive(path, root)["language"]
        if identity.language_key(row["language"]) != language:
            raise ValueError(f"{row['card']}: routed language differs from installed {language}")
        wanted[path.resolve()] = target
        if target == catalog.READY:
            ready_languages.append(language)
    catalog.check_capacity(ready_languages)
    moves = []
    for where in (catalog.READY, catalog.EXTRA, catalog.INCOMING):
        for path in catalog.card_files(where, root):
            target = wanted.get(path.resolve(), catalog.INCOMING)
            if target != where:
                moves.append((path, target))
    for path, target in wanted.items():
        if catalog.of(path, root)[0] == target:
            continue
        if not any(p.resolve() == path for p, _ in moves):
            moves.append((path, target))
    return moves


def move(path: Path, target: str, root: Path = ROOT) -> Path:
    name = catalog.card_name(path, root)
    dest = catalog.roots(root)[target] / (name + ".md")
    if dest.exists():
        raise ValueError(f"{name}: already in {catalog.DIRS[target]}/")
    pairs = [(path, dest)]
    if identity.sidecar(path).exists():
        pairs.append((identity.sidecar(path), identity.sidecar(dest)))
    base = path.with_name(path.stem + ".base")
    if base.is_dir():
        pairs.append((base, dest.with_name(dest.stem + ".base")))
    for a, b in pairs:
        b.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["git", "-C", str(root), "mv", str(a), str(b)], check=True)
    text = dest.read_text(encoding="utf-8")
    front, body = text[4:].split("\n---\n", 1)
    for d in catalog.DIRS.values():  # a corpus card's notice: line names its folder
        front = front.replace(f"notice: {d}/", f"notice: {catalog.DIRS[target]}/")
    dest.write_text("---\n" + front + "\n---\n" + body, encoding="utf-8")
    return dest


def main(argv, root: Path = ROOT) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("routing", nargs="?", type=Path)
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--balance-qualified", action="store_true",
                    help="keep existing READY and route new approved rows over their language quota to extra")
    ap.add_argument("--move", nargs=2, metavar=("CARD", "FOLDER"))
    ap.add_argument("--skip-missing", action="store_true",
                    help="route the rest when a row's card is absent or at another revision (reported)")
    a = ap.parse_args(argv)
    if a.balance_qualified and (not a.routing or a.move or a.skip_missing):
        ap.error("--balance-qualified requires a complete routing table")
    # one problem, one card per language: refuse before anything moves (scoring/identity.py)
    clash = identity.problems(root)
    if clash:
        for _, _, line in clash:
            print("identity: " + line, file=sys.stderr)
        print("refused: card identity problems; nothing moved", file=sys.stderr)
        return 2
    try:
        if a.move:
            path = locate(a.move[0], root)
            if path is None or a.move[1] not in FOLDERS:
                raise ValueError("no such card or folder")
            print(f"{catalog.card_name(path, root)}\t{catalog.DIRS[catalog.of(path, root)[0]]} -> {a.move[1]}")
            if a.move[1] == "cards":
                ready = set(catalog.card_files(catalog.READY, root)) | {path}
                catalog.check_capacity(identity.derive(p, root)["language"] for p in ready)
            move(path, FOLDERS[a.move[1]], root)
            return 0
        with a.routing.open(newline="", encoding="utf-8") as f:
            rows = list(csv.DictReader(f, delimiter="\t"))
        if a.balance_qualified:
            rows = balance_qualified(rows, root)
        skipped = [] if a.skip_missing else None
        moves = plan(rows, root, skipped=skipped)
        for line in skipped or []:
            print("skipped\t" + line)
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(f"refused: {exc}", file=sys.stderr)
        return 2
    for path, target in moves:
        print(f"{catalog.card_name(path, root)}\t{catalog.DIRS[catalog.of(path, root)[0]]} -> {catalog.DIRS[target]}")
        if not a.check:
            move(path, target, root)
    if a.check:
        return 1 if moves else 0
    counts = Counter(catalog.of(p, root)[0] for w in catalog.DIRS for p in catalog.card_files(w, root))
    print(f"cards/ {counts[catalog.READY]}, extra/ {counts[catalog.EXTRA]}, incoming/ {counts[catalog.INCOMING]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
