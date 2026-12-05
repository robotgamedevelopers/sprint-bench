"""The two card catalogs: cards/ (READY) and incoming/ (unproven candidates).

cards/ holds only top-bar cards: machine proof, gauntlet all-red, three independent blind reads,
a first-attempt blind Flash pass and a native replay, as Stella's admission ledger records them.
incoming/ holds every other card, in the same layout. A card's name is its path inside its
catalog (go2/ranged-integers, port/fixed/zig/atan2, corpus/python2/humaneval-108), and the
catalog is part of its identity in panel.json and in every result. ./bench scores cards/ alone
unless --incoming is given, and then incoming/ alone: the two are never mixed into one score.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READY, INCOMING = "ready", "incoming"


def roots(root: Path = ROOT) -> dict[str, Path]:
    return {READY: root / "cards", INCOMING: root / "incoming"}


def of(path: Path, root: Path = ROOT) -> tuple[str, Path]:
    """(catalog, catalog root) of a card file; ValueError outside both."""
    resolved = path.resolve()
    for name, base in roots(root).items():
        if resolved.is_relative_to(base.resolve()):
            return name, base
    raise ValueError(f"{path}: not in cards/ or incoming/")


def card_files(name: str, root: Path = ROOT) -> list[Path]:
    """Every card file of one catalog; a corpus card's base tree (<card>.base/) is not a card."""
    base = roots(root)[name]
    if not base.is_dir():
        return []
    return sorted(p for p in base.rglob("*.md")
                  if not any(part.endswith(".base") for part in p.relative_to(base).parts))


def card_name(path: Path, root: Path = ROOT) -> str:
    return path.relative_to(of(path, root)[1]).with_suffix("").as_posix()


def find(name: str, root: Path = ROOT) -> Path | None:
    """The card file named `name` (with or without .md, optionally prefixed cards/ or incoming/)."""
    name = name.removesuffix(".md")
    for prefix, catalog in (("cards/", READY), ("incoming/", INCOMING)):
        if name.startswith(prefix):
            path = roots(root)[catalog] / (name[len(prefix):] + ".md")
            return path if path.is_file() else None
    for base in roots(root).values():
        if (base / (name + ".md")).is_file():
            return base / (name + ".md")
    return None
