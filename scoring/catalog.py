"""The card catalogs: cards/ (READY, the launch set), extra/ and incoming/.

cards/ holds only top-bar cards (machine proof, gauntlet all-red, three independent blind reads,
a first-attempt blind Flash pass and a native replay), at most CAP per language: the launch set.
extra/ holds top-bar cards beyond their language's cap. incoming/ holds every other card: unproven
candidates, not ready to use. All three share one layout, and the routing file (scoring/route.py)
decides which card is where. A card's name is its path inside its catalog (go2/ranged-integers,
port/fixed/zig/atan2, corpus/python2/humaneval-108); the catalog is part of its identity in
panel.json and in every result. ./bench scores cards/ alone; --extra scores extra/ alone and
--incoming incoming/ alone: never mixed, and only cards/ is a headline score.
"""
from __future__ import annotations

from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READY, EXTRA, INCOMING = "ready", "extra", "incoming"
DIRS = {READY: "cards", EXTRA: "extra", INCOMING: "incoming"}
CAP = 6  # READY cards per language in cards/ for the launch set (18 languages x 6)


def roots(root: Path = ROOT) -> dict[str, Path]:
    return {name: root / d for name, d in DIRS.items()}


def of(path: Path, root: Path = ROOT) -> tuple[str, Path]:
    """(catalog, catalog root) of a card file; ValueError outside every catalog."""
    resolved = path.resolve()
    for name, base in roots(root).items():
        if resolved.is_relative_to(base.resolve()):
            return name, base
    raise ValueError(f"{path}: not in cards/, extra/ or incoming/")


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
    """The card file named `name` (with or without .md, optionally prefixed by its catalog's directory)."""
    name = name.removesuffix(".md")
    for catalog, d in DIRS.items():
        if name.startswith(d + "/"):
            path = roots(root)[catalog] / (name[len(d) + 1:] + ".md")
            return path if path.is_file() else None
    for base in roots(root).values():
        if (base / (name + ".md")).is_file():
            return base / (name + ".md")
    return None
