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
RELEASE_100_LIMITS = {lang: 6 if lang in SIX_PLACES else 5 for lang in LANGUAGES}
TARGET = 1000
READY_LIMITS = {lang: count + 50 for lang, count in RELEASE_100_LIMITS.items()}
PRO_56 = frozenset("c cpp csharp gdscript goose kotlin lobster python scala zig".split())
PRO_LIMITS = {lang: 56 if lang in PRO_56 else 55 for lang in LANGUAGES}
TIER_LIMITS = {tier: dict.fromkeys(LANGUAGES, 0) for tier in TIERS}
TIER_LIMITS.update(flash=READY_LIMITS, pro=PRO_LIMITS)


def check_capacity(languages, tier=READY) -> None:
    counts = Counter(languages)
    unknown = sorted(counts.keys() - LANGUAGES)
    if unknown:
        raise ValueError(f"unknown {tier} language: " + ", ".join(unknown))
    capacity = sum(TIER_LIMITS[tier].values())
    if sum(counts.values()) > capacity:
        raise ValueError(f"more than {capacity} {tier} cards")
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
    for filename in ("v0.1.0", "five-tier-500"):
        archive = root / "panels" / (filename + "-inputs")
        if resolved.is_relative_to(archive.resolve()):
            return filename, archive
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


def legacy_cards(root: Path = ROOT, size: int = 100) -> list[Path]:
    """Resolve a published schedule against the current tree, checking every public and case pin."""
    import hashlib
    import json
    manifests = {
        100: ("v0.1.0.json", "2b2a27975aeee370eb4fbaeae107a7b9d2c3534632c7ce82404f7148c3e1da55"),
        500: ("five-tier-500.json", "2c3a88ebf1572d290ebac608b63ffd46544e7203c402299a07714afe6be7fc70"),
    }
    filename, digest = manifests[size]
    raw = (root / "panels" / filename).read_bytes()
    if hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"historical roster differs from {filename}")
    saved = json.loads(raw)["cards"]
    if size == 500:
        saved = [row for row in saved if row["catalog"] in TIERS]
    if len(saved) != size:
        raise ValueError(f"expected {size} historical cards in {filename}")
    current = {row["card"]: row for row in json.loads((root / "panel.json").read_bytes())["cards"]}
    paths = []
    archive = root / "panels" / (Path(filename).stem + "-inputs")
    archived_rows = None
    for row in saved:
        now = current.get(row["card"])
        if now is not None and dict(now, catalog=row["catalog"]) == row:
            path = find(row["card"], root)
        else:
            # A revised card can retain its name while changing its held-back checks.
            # The immutable historical manifest must still match the archived revision.
            if archived_rows is None:
                from panel import catalog_rows
                archived_rows = {r["card"]: r for r in catalog_rows(archive)}
            old = archived_rows.get(row["card"])
            if old is None or dict(old, catalog=row["catalog"]) != row:
                raise ValueError("historical input changed: " + row["card"])
            path = archive / (row["card"] + ".md")
        if path is None:
            raise ValueError("missing historical card: " + row["card"])
        paths.append(path)
    return paths
