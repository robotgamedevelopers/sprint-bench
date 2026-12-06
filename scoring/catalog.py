"""Physical difficulty tiers, qualified surplus and incoming candidates."""
from __future__ import annotations

from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TIERS = ("flash", "pro", "heavy", "frontier", "beyond")
READY = TIERS[0]  # the default benchmark
EXTRA, INCOMING = "extra", "incoming"
DIRS = {name: name for name in (*TIERS, EXTRA, INCOMING)}
LANGUAGES = frozenset("c cpp csharp gdscript go goose java js kotlin lobster lua moo odin python rust scala starlark zig".split())
SIX_PLACES = frozenset("js starlark cpp gdscript java lua go rust moo odin".split())
LANGUAGE_ORDER = sorted(SIX_PLACES) + sorted(LANGUAGES - SIX_PLACES)
TARGET = 100
# Ten six-card seats per tier rotate through all eighteen languages.
TIER_LIMITS = {}
for index, tier in enumerate(TIERS):
    six = {LANGUAGE_ORDER[(index * 10 + offset) % len(LANGUAGE_ORDER)] for offset in range(10)}
    TIER_LIMITS[tier] = {lang: 6 if lang in six else 5 for lang in LANGUAGES}
READY_LIMITS = TIER_LIMITS[READY]
RELEASE_100_LIMITS = READY_LIMITS


def check_capacity(languages, tier=READY) -> None:
    counts = Counter(languages)
    unknown = sorted(counts.keys() - LANGUAGES)
    if unknown:
        raise ValueError(f"unknown {tier} language: " + ", ".join(unknown))
    if sum(counts.values()) > TARGET:
        raise ValueError(f"more than {TARGET} {tier} cards")
    for lang, count in counts.items():
        limit = TIER_LIMITS[tier][lang]
        if count > limit:
            raise ValueError(f"{count} {tier} cards in {lang}; maximum {limit}")


def roots(root: Path = ROOT) -> dict[str, Path]:
    result = {name: root / folder for name, folder in DIRS.items()}
    if not result[READY].exists() and (root / "cards").is_dir():
        result[READY] = root / "cards"
    return result


def of(path: Path, root: Path = ROOT) -> tuple[str, Path]:
    resolved = path.resolve()
    for name, base in roots(root).items():
        if resolved.is_relative_to(base.resolve()):
            return name, base
    raise ValueError(f"{path}: outside the card catalogs")


def card_files(name: str, root: Path = ROOT) -> list[Path]:
    base = roots(root)[name]
    if not base.is_dir():
        return []
    return sorted(p for p in base.rglob("*.md")
                  if not any(part.endswith(".base") for part in p.relative_to(base).parts))


def card_name(path: Path, root: Path = ROOT) -> str:
    return path.relative_to(of(path, root)[1]).with_suffix("").as_posix()


def find(name: str, root: Path = ROOT) -> Path | None:
    name = name.removesuffix(".md")
    # A version 0.1.0 card may now live in any difficulty tier.
    name = name.removeprefix("cards/")
    locations = roots(root)
    first, sep, suffix = name.partition("/")
    if first in DIRS and sep:
        path = locations[first] / (suffix + ".md")
        return path if path.is_file() else None
    for base in locations.values():
        path = base / (name + ".md")
        if path.is_file():
            return path
    return None


def legacy_cards(root: Path = ROOT) -> list[Path]:
    """Resolve every original v0.1.0 card against the current tree and compare its public pins."""
    import hashlib
    import json
    raw = (root / "panels/v0.1.0.json").read_bytes()
    if hashlib.sha256(raw).hexdigest() != "2b2a27975aeee370eb4fbaeae107a7b9d2c3534632c7ce82404f7148c3e1da55":
        raise ValueError("the v0.1.0 roster differs from the released manifest")
    saved = json.loads(raw)["cards"]
    current = {row["card"]: row for row in json.loads((root / "panel.json").read_bytes())["cards"]}
    paths = []
    for row in saved:
        now = current.get(row["card"])
        if now is None or dict(now, catalog=row["catalog"]) != row:
            raise ValueError("legacy v0.1.0 input changed: " + row["card"])
        path = find(row["card"], root)
        if path is None:
            raise ValueError("missing v0.1.0 input: " + row["card"])
        paths.append(path)
    return paths
