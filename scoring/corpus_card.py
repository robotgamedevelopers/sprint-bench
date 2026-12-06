#!/usr/bin/env python3
"""Turn sprint-corpus public exports into sprint-bench corpus cards.

  python3 scoring/corpus_card.py import --exports DIR --manifest public-exports.json \\
      --referee-store PRIVATE_DIR [card ...]

An export is what the corpus factory publishes per card: DIR/<card>/BRIEF.md and DIR/<card>/base/
(the card's base tree), and one manifest row {card, base, brief_sha256, owned}, plus port_of
("<problem_key>@<language>#<revision>" of the installed card it ports) for a port: a card whose
brief says TAGS kind=port, or whose row carries port_of, is refused without a valid one. The referee half
stays private: PRIVATE_DIR/<card>/referee.json is read only to pin its SHA-256 in the card
(cases_sha256); it is never copied here. Scoring reads it from $SPRINT_BENCH_CORPUS_REFEREE.

Each card is checked before it is written, and refused with the reason otherwise:
the brief's SHA-256 is the manifest's; the base tree commits (cardgen's fixed author and date) to
the manifest's BASE; the owned files are in the base and are the brief's PATHS; DONE-WHEN is the
corpus gate; the base carries NOTICE.md and its licence line; the referee spec is for the same
card (canary) and needs nothing this scorer does not run (an interactor, a pinned dataset file).

Import is all or nothing: every export is checked, then the whole catalog with every proposed card
in place (scoring/identity.py: one problem, one card per language, in any folder; ports name an
installed source card and revision), and only then is anything written. A refused import leaves
every file as it was. Each card gets its identity sidecar <card>.identity.json: the export's own
(identity.json beside BRIEF.md, or the row's "identity") when it supplies one, else the identity its
upstream id implies. It writes incoming/corpus/<language>/<card>.md (front matter, then BRIEF.md byte for byte) and
incoming/corpus/<language>/<card>.base/: a new card is an unproven candidate until the routing file
moves it (scoring/route.py). Run `python3 scoring/panel.py write <version>` after.
"""
from __future__ import annotations

import argparse
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import catalog as catalogs  # noqa: E402
import corpus_adapter as C  # noqa: E402
import identity  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
GIT_ENV = {"GIT_AUTHOR_NAME": "sprint-corpus", "GIT_AUTHOR_EMAIL": "cards@sprint-corpus.invalid",
           "GIT_COMMITTER_NAME": "sprint-corpus", "GIT_COMMITTER_EMAIL": "cards@sprint-corpus.invalid",
           "GIT_AUTHOR_DATE": "2026-12-05T00:00:00Z", "GIT_COMMITTER_DATE": "2026-12-05T00:00:00Z",
           "GIT_CONFIG_GLOBAL": "/dev/null", "GIT_CONFIG_SYSTEM": "/dev/null", "PATH": "/usr/bin:/bin:/usr/local/bin"}


def base_commits(tree: Path, card: str, lang: str) -> set[str]:
    """The commit cardgen makes of this tree (cards.py git_commit), under each message it uses."""
    with tempfile.TemporaryDirectory() as td:
        work = Path(td) / "t"
        shutil.copytree(tree, work)
        git = lambda *a: subprocess.run(["git", "-C", str(work), *a], env=GIT_ENV, check=True,
                                        capture_output=True, text=True).stdout.strip()
        git("init", "-q", "-b", "main")
        git("add", "-A", "-f", ".")
        t = git("write-tree")
        return {git("commit-tree", t, "-m", f"{name}: base") for name in {card, f"{card}-{lang}"}}


def field(text: str, name: str) -> str:
    m = re.search(rf"^{name}: (.+)$", text, re.M)
    if not m:
        raise ValueError(f"brief has no {name} line")
    return m.group(1).strip()


def build(row: dict, exports: Path, private: Path, revision: int, catalog: str = "incoming",
          root: Path = ROOT) -> dict:
    """Check one export and return what would be written; writes nothing."""
    card = row["card"]
    src = exports / card
    brief = (src / "BRIEF.md").read_bytes()
    if C.sha(brief) != row["brief_sha256"]:
        raise ValueError("BRIEF.md is not the manifest's brief")
    text = brief.decode("utf-8")
    base = src / "base"
    files = C.tree_files(base)
    spec = json.loads(files["tests/check.json"])
    corpus_lang = spec["language"]
    commits = base_commits(base, card, corpus_lang)
    if row["base"] not in commits:
        raise ValueError(f"base tree commits to {sorted(commits)}, not the manifest's BASE {row['base']}")
    owned = ", ".join(row["owned"])
    if field(text, "PATHS") != owned or any(p not in files for p in row["owned"]):
        raise ValueError("owned files differ from the brief's PATHS or are not in the base")
    if field(text, "DONE-WHEN") != C.DONE_WHEN:
        raise ValueError("DONE-WHEN is not the corpus gate")
    tags = dict(t.split("=", 1) for t in field(text, "TAGS").split() if "=" in t)
    lang = tags.get("lang", "")
    notice = files.get("NOTICE.md", b"").decode("utf-8")
    licence = re.search(r"^Licence: (.+)$", notice, re.M)
    if not licence:
        raise ValueError("the base has no NOTICE.md with a Licence line")
    referee = (private / card / "referee.json").read_bytes()
    ref = json.loads(referee)
    if ref.get("canary") != spec.get("canary") or ref.get("language") != corpus_lang:
        raise ValueError("the referee spec belongs to another card")
    if ref.get("interactor_run") or any("stdin_ref" in c or "stdout_ref" in c.get("expected", {})
                                        for c in ref["cases"] + spec["cases"]):
        raise ValueError("needs an interactor or a pinned dataset file, which this scorer does not run yet")
    if "projecteuler" in notice.lower() and any("stdout" in c.get("expected", {}) or "value" in c.get("expected", {})
                                                 for c in ref["cases"] + spec["cases"]):
        raise ValueError("a Project Euler answer in plain text: only hashed answers may be published")
    catalog_root = catalogs.roots(root)[catalog]
    md = catalog_root / "corpus" / lang / (card + ".md")
    meta = {"family": "corpus", "slot": card, "language": lang, "corpus_language": corpus_lang,
            "revision": str(revision), "base": row["base"], "base_files_sha256": C.files_sha256(files),
            "cases_sha256": C.sha(referee), "owned": owned, "licence": licence.group(1).strip(),
            "notice": (md.with_suffix(".base") / "NOTICE.md").relative_to(root).as_posix()}
    C.validate(meta)
    name = f"corpus/{lang}/{card}"
    implied = identity.derive_from(meta, text, name)
    # the export's own identity when it supplies one (identity.json beside BRIEF.md, or the row's
    # "identity"), else the one its upstream id implies; a row's port_of is applied to either
    ident = dict(implied)
    sidecar_path = src / "identity.json"
    supplied = []
    if "identity" in row:
        supplied.append(row["identity"])
    if sidecar_path.is_file():
        supplied.append(json.loads(sidecar_path.read_text(encoding="utf-8")))
    if supplied:
        if not all(identity.valid(item) for item in supplied):
            raise ValueError("malformed supplied identity")
        if len(supplied) == 2 and supplied[0] != supplied[1]:
            raise ValueError("manifest and export identities disagree")
        ident = dict(supplied[0])
    if "port_of" in row:
        ident["port_of"] = row["port_of"]
    # a port (TAGS kind=port, or a row with port_of) must name the card and revision it ports
    if (tags.get("kind") == "port" or "port_of" in row) and not ident.get("port_of"):
        raise ValueError("a port without port_of (<problem_key>@<language>#<revision> of its source card)")
    return {"md": md, "bytes": ("---\n" + "".join(f"{k}: {v}\n" for k, v in meta.items()) + "---\n").encode() + brief,
            "base": base, "ident": ident,
            "entry": identity.Entry(md, ident, implied, f"{catalog}/{name}")}


def write(proposal: dict) -> None:
    md = proposal["md"]
    md.parent.mkdir(parents=True, exist_ok=True)
    out = md.with_name(md.stem + ".base")
    if out.exists():
        shutil.rmtree(out)
    shutil.copytree(proposal["base"], out)
    md.write_bytes(proposal["bytes"])
    identity.sidecar(md).write_text(json.dumps(proposal["ident"], indent=1) + "\n", encoding="utf-8")


def import_all(rows, exports: Path, private: Path, revision: int = 1, catalog: str = "incoming",
               root: Path = ROOT) -> tuple[list[dict], list[str]]:
    """All or nothing: every export is checked, then the whole catalog with every proposed card in
    place is checked for identity problems, and only when nothing is refused is anything written."""
    proposals, refused = [], []
    for row in rows:
        try:
            proposals.append(build(row, exports, private, revision, catalog, root))
        except (OSError, ValueError, KeyError, TypeError, subprocess.CalledProcessError) as exc:
            refused.append(f"{row.get('card')}\t{exc}")
    if not refused:
        for kind, paths, message in identity.problems(root, [p["entry"] for p in proposals]):
            refused.append(f"{kind}\t{message}")
    if refused:
        return [], refused
    for proposal in proposals:
        write(proposal)
    return proposals, []


def main(argv) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("verb", choices=["import"])
    ap.add_argument("--exports", type=Path, required=True)
    ap.add_argument("--manifest", type=Path, required=True)
    ap.add_argument("--referee-store", type=Path, required=True)
    ap.add_argument("--revision", type=int, default=1)
    ap.add_argument("--catalog", choices=["incoming"], default="incoming",
                    help="new cards land in incoming/; scoring/route.py moves them by the routing file")
    ap.add_argument("cards", nargs="*")
    a = ap.parse_args(argv)
    rows = json.loads(a.manifest.read_text())
    if a.cards:
        rows = [r for r in rows if r["card"] in set(a.cards)]
    written, refused = import_all(rows, a.exports, a.referee_store, a.revision, a.catalog)
    for line in refused:
        print("refused\t" + line)
    if refused:
        print("nothing written", file=sys.stderr)
        return 1
    for proposal in written:
        print(f"card\t{proposal['md'].relative_to(ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
