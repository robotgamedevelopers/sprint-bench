"""Publish one readable Markdown file per card at the top of each offered tier."""
from pathlib import Path
import os
import re


def public_relative(card: Path, tier_root: Path) -> Path:
    parts = card.relative_to(tier_root).parts
    if parts[0] == "corpus" or len(parts) == 1:
        return Path(card.name)
    language = re.sub(r"\d+$", "", card.parent.name)
    prefix = parts[1] + "-" if parts[0] == "port" else ""
    return Path(f"{prefix}{card.stem}-{language}.md")


def render(card: Path, public_path: Path) -> bytes:
    _, brief = card.read_text(encoding="utf-8").split("\n---\n", 1)
    # The solver gets the full pinned brief. Put its task first for readers.
    lines = brief.splitlines(keepends=True)
    start = 0
    while start < len(lines) and (
        not lines[start].strip() or re.match(r"^(?:tier|[A-Z][A-Z-]*): ", lines[start])
    ):
        start += 1
    target = os.path.relpath(card, public_path.parent)
    links = [f"[Full card]({target})"]
    if card.with_suffix(".base").is_dir():
        links.append(f"[Starter files]({target[:-3]}.base/)")
    return ("".join(lines[start:]).rstrip() + "\n\n" + " · ".join(links) + "\n").encode()


def sync(root: Path, write: bool = False) -> None:
    import catalog

    for tier in catalog.BROWSE_TIERS:
        package_root = root / "extra" / tier
        if not package_root.is_dir():
            continue
        folder = root / tier
        expected = {}
        for source in catalog.card_files(tier, root):
            path = folder / public_relative(source, package_root)
            if path in expected:
                raise ValueError(f"two {tier} cards have the filename {path.name}")
            expected[path] = source
        if write:
            folder.mkdir(exist_ok=True)
        for path, source in expected.items():
            data = render(source, path)
            if path.is_file() and not path.is_symlink() and path.read_bytes() == data:
                continue
            if not write or path.is_symlink():
                raise ValueError(f"missing or outdated browse card: {path}")
            path.write_bytes(data)
        for path in folder.iterdir():
            if path in expected:
                continue
            if write and path.is_file() and not path.is_symlink() and path.suffix == ".md":
                # Only remove an old generated view, never an unrelated file.
                if b"[Full card](../extra/" + tier.encode() + b"/" in path.read_bytes():
                    path.unlink()
                    continue
            raise ValueError(f"unexpected entry in the public card list: {path}")
