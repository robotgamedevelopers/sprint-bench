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
PORT_OF = re.compile(r"[a-z][a-z0-9-]*:[A-Za-z0-9][A-Za-z0-9._/-]*@[a-z0-9]+#\d+")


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
    return derive_from(meta, body, catalog.card_name(card, root))


def derive_from(meta: dict, body: str, name: str) -> dict:
    """derive() for a card that is not written yet: its front matter, its body and its catalog name."""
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


class Entry:
    """One card for the identity check: its physical path (folder included), its sidecar identity
    (None when unreadable) and the identity its own content implies."""

    def __init__(self, path: Path, ident: dict | None, implied: dict | None, label: str, note: str = ""):
        self.path, self.ident, self.implied, self.label, self.note = path, ident, implied, label, note


def installed(root: Path = ROOT) -> list[Entry]:
    out = []
    for card in all_cards(root):
        label = catalog.DIRS[catalog.of(card, root)[0]] + "/" + catalog.card_name(card, root)
        try:
            ident = json.loads(sidecar(card).read_text(encoding="utf-8"))
        except (OSError, ValueError) as exc:
            out.append(Entry(card, None, None, label, f"no readable identity sidecar ({exc.__class__.__name__})"))
            continue
        try:
            implied = derive(card, root)
        except (OSError, ValueError, KeyError, AttributeError) as exc:
            out.append(Entry(card, ident, None, label, f"cannot read its explicit ids ({exc})"))
            continue
        out.append(Entry(card, ident, implied, label))
    return out


def valid(ident) -> bool:
    return (isinstance(ident, dict) and set(ident) == FIELDS and ident["identity"] == SCHEMA
            and isinstance(ident["problem_key"], str) and KEY.fullmatch(ident["problem_key"]) is not None
            and type(ident["revision"]) is int and isinstance(ident["language"], str)
            and isinstance(ident["aliases"], list) and all(isinstance(a, str) and KEY.fullmatch(a) for a in ident["aliases"])
            and isinstance(ident["source_ids"], list)
            and (ident["port_of"] is None or (isinstance(ident["port_of"], str) and PORT_OF.fullmatch(ident["port_of"]) is not None)))


def port_problem(port_of: str, ident: dict, entries: list[Entry]) -> str:
    """"" when port_of ("<problem_key>@<language>#<revision>") names a card of the same problem in
    another language, installed at exactly that revision, else why not."""
    key, _, rest = port_of.rpartition("@")
    lang, _, revision = rest.partition("#")
    if key not in [ident["problem_key"], *ident["aliases"]]:
        return f"port_of names {key}, but this card is {ident['problem_key']}"
    if lang == ident["language"]:
        return "port_of names this card's own language"
    for e in entries:
        if e.ident and valid(e.ident) and e.ident["language"] == lang and key in [e.ident["problem_key"], *e.ident["aliases"]]:
            if e.ident["revision"] == int(revision):
                return ""
            return f"port_of names {lang} r{revision}, but {e.label} is r{e.ident['revision']}"
    return f"port_of names {port_of}, which is not an installed card"


def problems(root: Path = ROOT, proposed: list[Entry] = ()) -> list[tuple[str, tuple[Path, ...], str]]:
    """Every identity problem as (kind, the physical paths involved, message), for the installed
    catalog with the proposed entries put in place (a proposed entry replaces an installed card at
    the same path). Kinds: sidecar, language-revision, upstream, crosswalk, port, duplicate."""
    walk = crosswalk(root)
    taking = {e.path.resolve() for e in proposed}
    entries = [e for e in installed(root) if e.path.resolve() not in taking] + list(proposed)
    found = []
    seen: dict[tuple[str, str], Entry] = {}
    for e in entries:
        here = (e.path,)
        if e.note:
            found.append(("sidecar", here, f"{e.label}: {e.note}"))
            continue
        ident, implied = e.ident, e.implied
        if not valid(ident):
            found.append(("sidecar", here, f"{e.label}: malformed identity sidecar"))
            continue
        if ident["language"] != implied["language"] or ident["revision"] != implied["revision"]:
            found.append(("language-revision", here, f"{e.label}: sidecar says {ident['language']} r{ident['revision']}, "
                          f"the card is {implied['language']} r{implied['revision']}"))
        keys = [ident["problem_key"], *ident["aliases"]]
        upstream = [implied["problem_key"], *implied["aliases"]]
        if not implied["problem_key"].startswith("unresolved:") and implied["problem_key"] not in keys:
            found.append(("upstream", here, f"{e.label}: sidecar keys {keys} conflict with its upstream id {implied['problem_key']}"))
        for k in keys:
            if walk.get(k, ident["problem_key"]) != ident["problem_key"]:
                found.append(("crosswalk", here, f"{e.label}: {k} is {walk[k]} in the crosswalk, not {ident['problem_key']}"))
        if ident["port_of"] is not None:
            why = port_problem(ident["port_of"], ident, entries)
            if why:
                found.append(("port", here, f"{e.label}: {why}"))
        resolved = e.path.resolve()
        for k in dict.fromkeys(keys + [u for u in upstream if not u.startswith("unresolved:")]
                               + [walk[k] for k in keys if k in walk]):
            slot = (k, ident["language"])
            first = seen.setdefault(slot, e)
            if first is not e and first.path.resolve() != resolved:
                found.append(("duplicate", (first.path, e.path),
                              f"duplicate: {first.label} and {e.label} are both {k} in {ident['language']}"))
    return found


def main(argv) -> int:
    if argv == ["backfill"]:
        n = 0
        for card in all_cards():
            path = sidecar(card)
            if not path.exists():  # never rewrites a sidecar
                path.write_text(json.dumps(derive(card), indent=1) + "\n", encoding="utf-8")
                n += 1
        print(f"wrote {n} identity sidecars")
        unresolved = [c for c in all_cards() if json.loads(sidecar(c).read_text())["problem_key"].startswith("unresolved:")]
        for c in unresolved:
            print("unresolved\t" + catalog.card_name(c))
        return 0
    if argv == ["check"]:
        found = problems()
        for _, _, line in found:
            print(line)
        print(f"{len(all_cards())} cards, {len(found)} identity problem(s)")
        return 1 if found else 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
