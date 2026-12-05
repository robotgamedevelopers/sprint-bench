#!/usr/bin/env python3
"""Card identity: one problem, one card per language, across cards/, extra/ and incoming/.

  python3 scoring/identity.py check       exit 1 with one line per problem
  python3 scoring/identity.py backfill    write the sidecars that are missing (never rewrites one)

Beside every card file <card>.md is <card>.identity.json:

  {"identity": "card-identity/1", "problem_key": "humaneval:159", "language": "java",
   "revision": 1, "aliases": [], "port_of": null, "source_ids": ["humaneval/159"]}

The card's .md is never changed for this (legacy front matter is pinned by digest); its identity
lives only in the sidecar. Filenames and old IDs stay as they are.

problem_key comes from the card's own explicit upstream id wherever it has one:
  corpus cards   the brief's TAGS source=<source>/<id>: humaneval:159, mbpp:139, exercism:<slug>,
                 reliable:packet-header; a CodeContests id is a Codeforces problem
                 (codecontests/1131-a-sea-battle is codeforces:1131A, alias codecontests:1131-a-sea-battle)
  port cards     <library>:<unit> (port/fixed/zig/atan2 is fixed:atan2)
  policy cards   policy:<name without its language prefix>
  schema cards   schema:<slot>: the schema slot is the language-neutral problem, so go2/ranged-integers
                 and python2/ranged-integers are one problem in two languages
Where none can be derived the key is unresolved:<card>.

The check refuses, before anything moves: a card without a valid sidecar; a sidecar whose language
or revision is not the card's; a sidecar whose keys do not include the card's explicit upstream id,
or that the crosswalk (scoring/identity-crosswalk.tsv: alias, problem_key) maps to another problem;
and two installed cards with the same (problem_key or any alias, language), in any folders. Revision
is part of a card's identity, but only one revision of a (problem, language) is installed at a time.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalog  # noqa: E402

ROOT = catalog.ROOT
SCHEMA = "card-identity/1"
CROSSWALK = "scoring/identity-crosswalk.tsv"
FIELDS = {"identity", "problem_key", "language", "revision", "aliases", "port_of", "source_ids"}
KEY = re.compile(r"[a-z][a-z0-9-]*:[A-Za-z0-9][A-Za-z0-9._/-]*")


def sidecar(card: Path) -> Path:
    return card.with_name(card.stem + ".identity.json")


def language_key(lang: str) -> str:
    """The canonical language key: the bench folder name without its generation digit (go2 is go)."""
    return re.sub(r"\d+$", "", lang)


def front(card: Path) -> tuple[dict, str]:
    text = card.read_text(encoding="utf-8")
    head, body = text[4:].split("\n---\n", 1)
    return dict(line.split(": ", 1) for line in head.splitlines() if ": " in line), body


def source_key(source: str) -> tuple[str, list[str]]:
    """(problem_key, aliases) for an upstream record id such as humaneval/159."""
    src, _, name = source.partition("/")
    if src == "codecontests":
        m = re.fullmatch(r"(\d+)-([a-z]\d?)-.*", name)
        if m:
            return f"codeforces:{m.group(1)}{m.group(2).upper()}", [f"codecontests:{name}"]
    return f"{src}:{name}", []


def derive(card: Path, root: Path = ROOT) -> dict:
    """The identity a card's own content implies (its explicit upstream ids)."""
    meta, body = front(card)
    name = catalog.card_name(card, root)
    parts = name.split("/")
    aliases: list[str] = []
    sources: list[str] = []
    if meta.get("family") == "corpus":
        lang = meta["language"]
        tags = re.search(r"^TAGS: (.+)$", body, re.M)
        source = dict(t.split("=", 1) for t in tags.group(1).split() if "=" in t).get("source", "") if tags else ""
        if source:
            key, aliases = source_key(source)
            sources = [source]
        else:
            key = f"unresolved:{name}"
    elif "library" in meta:
        lang = parts[2]
        key = f"{meta['library']}:{meta['unit']}"
        sources = [f"port/{meta['library']}/{meta['unit']}"]
    elif meta.get("family") == "policy":
        lang = meta["language"]
        key = "policy:" + parts[0].removeprefix(lang + "-")
        sources = [parts[0]]
    elif len(parts) == 2 and meta.get("slot"):
        lang = parts[0]
        key = f"schema:{meta['slot']}"
        sources = [f"mas-bandwidth/schema@{meta.get('base', '')}"]
    else:
        lang = meta.get("language", parts[0])
        key = f"unresolved:{name}"
    return {"identity": SCHEMA, "problem_key": key, "language": language_key(lang),
            "revision": int(meta.get("revision", 1)), "aliases": aliases, "port_of": None, "source_ids": sources}


def crosswalk(root: Path = ROOT) -> dict[str, str]:
    path = root / CROSSWALK
    out = {}
    if path.is_file():
        for line in path.read_text(encoding="utf-8").splitlines():
            if line.strip() and not line.startswith("#"):
                alias, key = line.split("\t")[:2]
                out[alias.strip()] = key.strip()
    return out


def all_cards(root: Path = ROOT) -> list[Path]:
    return [p for where in catalog.DIRS for p in catalog.card_files(where, root)]


def problems(root: Path = ROOT, extra: list[tuple[Path, dict]] = ()) -> list[str]:
    """Every identity problem in the tree, plus any (card, identity) about to be installed."""
    walk = crosswalk(root)
    found = []
    seen: dict[tuple[str, str], str] = {}
    entries = []
    for card in all_cards(root):
        try:
            ident = json.loads(sidecar(card).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            found.append(f"{catalog.card_name(card, root)}: no readable identity sidecar ({exc.__class__.__name__})")
            continue
        entries.append((card, ident))
    entries += list(extra)
    for card, ident in entries:
        name = catalog.card_name(card, root) if card.is_relative_to(root) else card.stem
        if set(ident) != FIELDS or ident["identity"] != SCHEMA or not KEY.fullmatch(ident["problem_key"]) \
                or not isinstance(ident["revision"], int) or not all(KEY.fullmatch(a) for a in ident["aliases"]) \
                or not (ident["port_of"] is None or re.fullmatch(r"\S+@[a-z0-9]+#\d+", ident["port_of"])):
            found.append(f"{name}: malformed identity sidecar")
            continue
        try:
            implied = derive(card, root)
        except (OSError, ValueError, KeyError, AttributeError) as exc:
            found.append(f"{name}: cannot read its explicit ids ({exc})")
            continue
        if ident["language"] != implied["language"] or ident["revision"] != implied["revision"]:
            found.append(f"{name}: sidecar says {ident['language']} r{ident['revision']}, "
                         f"the card is {implied['language']} r{implied['revision']}")
        keys = [ident["problem_key"], *ident["aliases"]]
        upstream = [implied["problem_key"], *implied["aliases"]]
        if not implied["problem_key"].startswith("unresolved:") and not set(upstream) & set(keys):
            found.append(f"{name}: sidecar keys {keys} conflict with its upstream id {implied['problem_key']}")
        for k in keys:
            if walk.get(k, ident["problem_key"]) != ident["problem_key"]:
                found.append(f"{name}: {k} is {walk[k]} in the crosswalk, not {ident['problem_key']}")
        for k in dict.fromkeys(keys + [walk[k] for k in keys if k in walk]):
            slot = (k, ident["language"])
            if slot in seen and seen[slot] != name:
                found.append(f"duplicate: {seen[slot]} and {name} are both {k} in {ident['language']}")
            seen.setdefault(slot, name)
    return found


def main(argv) -> int:
    if argv == ["backfill"]:
        n = 0
        for card in all_cards():
            path = sidecar(card)
            if not path.exists():
                path.write_text(json.dumps(derive(card), indent=1) + "\n", encoding="utf-8")
                n += 1
        print(f"wrote {n} identity sidecars")
        unresolved = [c for c in all_cards() if json.loads(sidecar(c).read_text())["problem_key"].startswith("unresolved:")]
        for c in unresolved:
            print("unresolved\t" + catalog.card_name(c))
        return 0
    if argv == ["check"]:
        found = problems()
        for line in found:
            print(line)
        print(f"{len(all_cards())} cards, {len(found)} identity problem(s)")
        return 1 if found else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
