"""Tie every published score on a revised card to the currently offered package."""
import csv
from hashlib import sha256
import json
import re


def package_info(root, tier, card):
    browse = root / "cards" / tier.lower() / (card + ".md")
    link = re.search(r"\[Full card\]\(([^)]+)\)", browse.read_text())
    if not link:
        raise ValueError(f"Missing package link for {tier} / {card}")
    package = (browse.parent / link[1]).resolve()
    package.relative_to((root / "extra" / tier.lower()).resolve())
    return source_info(package, card)


def package_identity(package):
    _, front, brief = package.read_bytes().split(b"---\n", 2)
    meta = dict(line.split(": ", 1) for line in front.decode().splitlines() if ": " in line)
    ident = json.loads(package.with_suffix(".identity.json").read_bytes())
    if int(meta["revision"]) != ident["revision"]:
        raise ValueError(f"Conflicting revision for {package}")
    values = [ident["language"], ident["problem_key"], meta["base"],
              sha256(brief).hexdigest(), meta["cases_sha256"]]
    pin = sha256(json.dumps(values, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()
    return meta, pin


def source_info(package, card):
    meta, pin = package_identity(package)
    if meta["slot"] != card:
        raise ValueError(f"Conflicting identity for {card}")
    starter = package.with_suffix(".base")
    files_hash = sha256()
    for path in sorted(starter.rglob("*"), key=lambda p: p.relative_to(starter).as_posix()):
        relative = path.relative_to(starter).as_posix()
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError(f"Unexpected entry in starter: {relative}")
        if path.is_file():
            files_hash.update(f"{sha256(path.read_bytes()).hexdigest()}  {relative}\n".encode())
    if files_hash.hexdigest() != meta["base_files_sha256"]:
        raise ValueError(f"Starter files differ from pinned package: {card}")
    return {"revision":int(meta["revision"]), "exact_pin":pin, "base_files_sha256":files_hash.hexdigest()}


def grade_digest(grades):
    data = json.dumps(sorted(grades.items()), ensure_ascii=False, separators=(",", ":")).encode()
    return sha256(data).hexdigest()


def read_rows(path):
    with path.open(newline="",encoding="utf-8") as stream:
        return list(csv.DictReader(stream))


def verify(root, scores):
    archive = read_rows(root / "docs/history/card-revisions.csv")
    current = {}
    starter_hash = {}
    old = {}
    for row in read_rows(root / "scoring/score-revisions.csv"):
        key = (row["tier"], row["card"])
        active_key = (row.get("current_tier") or key[0], key[1])
        previous = int(row["previous_revision"]), row["previous_pin"]
        active = int(row["revision"]), row["exact_pin"]
        if (active[0] != previous[0]+1 or active[1] == previous[1] or
            not all(re.fullmatch(r"[a-f0-9]{64}", p) for p in (active[1],previous[1]))):
            raise ValueError(f"Invalid revision transition for {key}")
        if active_key in current and current[active_key] != previous:
            raise ValueError(f"Nonconsecutive revision history for {key}")
        if not re.fullmatch(r"[a-f0-9]{40}", row["previous_scoreboard_commit"]):
            raise ValueError(f"Invalid historical scoreboard commit for {key}")
        old[(*key,*previous)] = row["previous_scoreboard_commit"], row["previous_grades_sha256"]
        current[active_key] = active
        starter_hash[active_key] = row["base_files_sha256"]
    seen = set()
    archived_evidence = {}
    snapshots = {key:{} for key in old}
    for row in archive:
        key = row["tier"], row["card"], int(row["revision"]), row["exact_pin"]
        cell = (*key,row["model"])
        if key not in old or cell in seen or row["outcome"] not in {"pass", "fail"}:
            raise ValueError(f"Invalid historical result: {cell}")
        if row["scoreboard_commit"]:
            if row["scoreboard_commit"] != old[key][0]:
                raise ValueError(f"Invalid historical scoreboard source: {cell}")
            snapshots[key][row["model"]] = row["outcome"]
        elif not re.fullmatch(r"[a-f0-9]{64}", row["evidence_sha256"]):
            raise ValueError(f"Missing historical first-attempt receipt: {cell}")
        seen.add(cell)
        archived_evidence[row["tier"], row["card"], row["exact_pin"], row["model"]] = (
            row["outcome"], row["evidence_sha256"]
        )
    historical_rulings = root / "docs/history/first-attempt-rulings.csv"
    previous_rulings = set()
    for row in read_rows(historical_rulings):
        key = row["tier"], row["card"], row["exact_pin"], row["model"]
        if (key in previous_rulings or not re.fullmatch(r"[a-f0-9]{64}", row["evidence_sha256"]) or
            archived_evidence.get(key) != (row["outcome"], row["evidence_sha256"])):
            raise ValueError(f"Historical ruling differs from its archived score and evidence: {key}")
        previous_rulings.add(key)
    for key, rows in snapshots.items():
        if grade_digest(rows) != old[key][1]:
            raise ValueError(f"Historical scores differ from the archived snapshot: {key}")
    for key,active in current.items():
        if key in scores:
            pub = package_info(root,*key)
        else:
            tier, card = key
            packages = list((root / "extra" / tier.lower()).rglob(card + ".md"))
            if len(packages) != 1 or (root / "cards" / tier.lower() / (card + ".md")).exists():
                raise ValueError(f"Expected one inactive extra for {key}")
            pub = source_info(packages[0], card)
        if (pub["revision"],pub["exact_pin"]) != active or pub["base_files_sha256"] != starter_hash[key]:
            raise ValueError(f"Public card differs from active score revision: {key}")
    witnesses = {}
    for row in read_rows(root / "scoring/first-attempt-rulings.csv"):
        key = row["tier"], row["card"]
        if key not in current: continue
        cell = (*key,row["model"])
        if (row["model"] not in scores[key] or row["outcome"] not in {"pass", "fail"} or
            row["exact_pin"] != current[key][1] or cell in witnesses or
            not re.fullmatch(r"[a-f0-9]{64}",row["evidence_sha256"])):
            raise ValueError(f"Wrong or duplicate first-attempt evidence on revised card: {cell}")
        witnesses[cell] = row["outcome"]
    for key in current.keys() & scores.keys():
        for model,mark in scores[key].items():
            if mark != witnesses.get((*key,model),""):
                raise ValueError(f"Current score needs matching first-attempt evidence: {(*key,model)}")
    verify_extra_history(root, current, scores)


def verify_extra_history(root, current, scores):
    """Grades kept for a card that left the active roster stay on its exact current pin."""
    path = root / "docs/history/extra-grades.csv"
    if not path.exists():
        return
    inactive = {card: pin for (tier, card), pin in current.items() if (tier, card) not in scores}
    published = {}
    for row in read_rows(path):
        cell = row["tier"], row["card"], row["model"]
        if (inactive.get(row["card"]) != (int(row["revision"]), row["exact_pin"]) or
                cell in published or row["outcome"] not in {"pass", "fail"} or
                not re.fullmatch(r"[a-f0-9]{64}", row["evidence_sha256"]) or
                not re.fullmatch(r"([a-f0-9]{40})?", row["scoreboard_commit"]) or
                not row["reason"].strip()):
            raise ValueError(f"Invalid extra grade history: {cell}")
        if row["scoreboard_commit"]:
            published[cell] = row["exact_pin"], row["outcome"]
    attributed = set()
    for row in read_rows(root / "docs/history/extra-attributions.csv"):
        cell = row["tier"], row["card"], row["model"]
        if cell in attributed or published.get(cell) != (row["exact_pin"], row["outcome"]):
            raise ValueError(f"Extra attribution differs from its published grade: {cell}")
        attributed.add(cell)
    if attributed != published.keys():
        raise ValueError(f"Published extra grades missing attribution: {sorted(published.keys() - attributed)[:5]}")
