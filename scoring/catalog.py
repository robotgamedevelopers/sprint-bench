"""The card catalogs: cards/ (READY, the launch set), extra/ and incoming/.

cards/ holds only top-bar cards (machine proof, gauntlet all-red, three independent blind reads,
a first-attempt blind Flash pass and a native replay). The 256-card target reserves 14 places per
language, plus four shared places. Each language can use at most one shared place.
extra/ holds top-bar cards beyond their language's cap. incoming/ holds every other card: unproven
candidates, not ready to use. All three share one layout, and the routing file (scoring/route.py)
decides which card is where. A card's name is its path inside its catalog (go2/ranged-integers,
port/fixed/zig/atan2, corpus/python2/humaneval-108); the catalog is part of its identity in
panel.json and in every result. ./bench scores cards/ alone; --extra scores extra/ alone and
--incoming incoming/ alone: never mixed, and only cards/ is a headline score.
"""
from __future__ import annotations

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
READY, EXTRA, INCOMING = "ready", "extra", "incoming"
DIRS = {READY: "cards", EXTRA: "extra", INCOMING: "incoming"}
LANGUAGES = frozenset("""
    c cpp csharp gdscript go goose java js kotlin lobster lua moo odin python rust scala starlark zig
""".split())
BASELINE = 14
FLEX_PLACES = 4
TARGET = BASELINE * len(LANGUAGES) + FLEX_PLACES


def check_capacity(languages) -> None:
    """Validate READY placement, including partially filled catalogs."""
    counts = Counter(languages)
    unknown = sorted(counts.keys() - LANGUAGES)
    if unknown:
        raise ValueError("unknown READY language: " + ", ".join(unknown))
    if sum(counts.values()) > TARGET:
        raise ValueError(f"more than {TARGET} READY cards")
    for language, count in counts.items():
        if count > BASELINE + 1:
            raise ValueError(f"{count} READY cards in {language}; maximum {BASELINE + 1}")
    if sum(n > BASELINE for n in counts.values()) > FLEX_PLACES:
        raise ValueError(f"more than {FLEX_PLACES} languages use a flexible READY place")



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
