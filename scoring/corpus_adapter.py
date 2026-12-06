"""Corpus cards: cards exported by sprint-corpus's cardgen, scored by its vendored judge.

A corpus card is three things (docs/README.md, "Corpus cards"); <catalog> is cards/ (READY) or
incoming/ (a candidate):

  <catalog>/corpus/<language>/<card>.md       front matter + the export's BRIEF.md, byte for byte
  <catalog>/corpus/<language>/<card>.base/    the export's base tree (stub, public driver, tests/check.json,
                                          tests/check.py, NOTICE.md), pinned by base_files_sha256
  $SPRINT_BENCH_CORPUS_REFEREE/<card>/referee.json
                                          the referee spec (held-back cases, referee driver), private,
                                          pinned by cases_sha256; never in this repository

Scoring runs the vendored judge (scoring/corpus/check.py, sprint-corpus cardgen/runtime/check.py)
in this trusted parent, once on the base's public spec (the gate) and once on the private
referee spec. Expectations never enter the candidate's process: every build, run and toolchain
command the spec names is rewritten to run inside the candidate wall (candidate_wall.command,
offline, the same bubblewrap wall and toolchains as every other card), so the candidate only
ever sees a case's input. The tree each phase grades is the pinned base plus the card's owned
files from the submission, nothing else: a submission cannot change tests/ or the driver.

The judge's exit is read as: 0 and `RESULT pass n/n` green; 1 and `RESULT fail` red (with the
first failing case as the witness); 123 a hold; 124 a timeout, with the limit named. A timeout
is never a failure.
"""
from __future__ import annotations

import hashlib
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import candidate_wall
import catalog

ROOT = Path(__file__).resolve().parents[1]
JUDGE = ROOT / "scoring" / "corpus" / "check.py"
STORE = "SPRINT_BENCH_CORPUS_REFEREE"
CARD = re.compile(r"[a-z0-9]+(?:[-.][a-z0-9]+)*")
LANG = re.compile(r"[a-z][a-z0-9]*")
DIGEST = re.compile(r"[a-f0-9]{64}")
OWNED = re.compile(r"[A-Za-z0-9_][A-Za-z0-9_.-]*(?:/[A-Za-z0-9_][A-Za-z0-9_.-]*)*")
DONE_WHEN = "python3 tests/check.py"
GO_MODULE_MISSING = ("module lookup disabled by GOPROXY=off", "cannot find module providing package")
RESULT = re.compile(r"^RESULT (pass|fail|hold|timeout)\b(.*)$")


# Moo consumes one hex-encoded program argument. Some valid inputs exceed the OS
# exec argument limit. Materialize the same one-argument call inside the wall, as
# the pinned public judge does, while streaming each case into the wall on stdin.
MOO_VARARG_DRIVER = r"""
import os
from pathlib import Path
import sys
import tempfile

source = Path("main.moo").read_bytes()
hex_input = sys.stdin.buffer.read().hex().encode("ascii")
with tempfile.NamedTemporaryFile(suffix=".moo", delete=False) as script:
    script.write(b"local function run(...)\n" + source + b'\nend\nrun("' + hex_input + b'")\n')
os.execlp("moo", "moo", script.name)
"""

# The pinned Lobster adapter forks an output converter, then its parent becomes
# the native process. Keep the wall's main process alive until the converter
# closes stdout, including when the native process has already exited.
LOBSTER_OUTPUT_DRIVER = """
import shutil
import subprocess
import sys

with subprocess.Popen(sys.argv[1:], stdout=subprocess.PIPE) as program:
    shutil.copyfileobj(program.stdout, sys.stdout.buffer)
    sys.stdout.buffer.flush()
raise SystemExit(program.returncode)
"""


def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def owned(meta) -> list[str]:
    return [p.strip() for p in meta["owned"].split(",")]


def validate(meta) -> None:
    if not CARD.fullmatch(meta.get("slot", "")) or not LANG.fullmatch(meta.get("language", "")):
        raise ValueError("invalid corpus card identity")
    if not re.fullmatch(r"[a-f0-9]{40}", meta.get("base", "")):
        raise ValueError("invalid corpus BASE")
    if not all(DIGEST.fullmatch(meta.get(k, "")) for k in ("cases_sha256", "base_files_sha256")):
        raise ValueError("invalid corpus artifact digest")
    for rel in owned(meta):
        if not OWNED.fullmatch(rel) or ".." in rel.split("/") or rel.startswith("tests/"):
            raise ValueError("invalid corpus owned path")


def base_dir(meta) -> Path:
    return Path(meta.get("catalog_root") or catalog.roots(ROOT)[meta.get("catalog", catalog.READY)]) / "corpus" / meta["language"] / (meta["slot"] + ".base")


def tree_files(tree: Path) -> dict[str, bytes]:
    """Every regular file under tree by relative path; anything else is refused."""
    out = {}
    for path in sorted(tree.rglob("*")):
        rel = path.relative_to(tree).as_posix()
        if path.is_symlink() or not (path.is_dir() or path.is_file()):
            raise ValueError(f"corpus base holds a non-regular entry: {rel}")
        if path.is_file():
            out[rel] = path.read_bytes()
    return out


def files_sha256(files: dict[str, bytes]) -> str:
    """The base pin: SHA-256 over `<sha256>  <path>` lines in path order (sha256sum's form)."""
    return sha("".join(f"{sha(data)}  {rel}\n" for rel, data in sorted(files.items())).encode())


def export_base(meta, dest: Path) -> None:
    validate(meta)
    files = tree_files(base_dir(meta))
    if files_sha256(files) != meta["base_files_sha256"]:
        raise ValueError("corpus base digest mismatch")
    for rel in owned(meta) + ["tests/check.json", "NOTICE.md"]:
        if rel not in files:
            raise ValueError(f"corpus base lacks {rel}")
    dest.mkdir(mode=0o700)
    for rel, data in files.items():
        path = dest / rel
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(data)


def store() -> Path:
    if not os.environ.get(STORE):
        raise ValueError(f"missing corpus referee store (${STORE})")
    return Path(os.environ[STORE]).resolve(strict=True)


def referee_bytes(meta) -> bytes:
    root = store()
    versioned = root / "revisions" / meta["cases_sha256"] / meta["slot"] / "referee.json"
    path = versioned if versioned.is_file() else root / meta["slot"] / "referee.json"
    data = path.read_bytes()
    if sha(data) != meta["cases_sha256"]:
        raise ValueError("corpus referee digest mismatch")
    return data


def tools(spec) -> list[str]:
    return sorted({t["cmd"][0] for t in spec.get("toolchain", [])})


def preflight(meta) -> str:
    """Why this machine cannot score the card, or "" (a hold, never a red)."""
    try:
        spec = json.loads((base_dir(meta) / "tests" / "check.json").read_bytes())
    except (OSError, ValueError) as exc:
        return f"corpus base unreadable: {exc}"
    if not Path("/usr/bin/bwrap").is_file():
        return "toolchain: /usr/bin/bwrap is missing (Linux with bubblewrap scores submitted code)"
    for tool in tools(spec):
        if shutil.which(tool) is None:
            return f"toolchain: {tool} is not on PATH"
    try:
        referee_bytes(meta)
    except (OSError, ValueError) as exc:
        return f"corpus referee: {exc}"
    return ""


def walled(argv, tree: Path, spec_env: dict, wall_env: dict, identity, protected, *, announce_ready=True) -> list[str]:
    """argv as it runs inside the candidate wall, with the spec's environment set there."""
    inner = ["/usr/bin/env"] + [f"{k}={str(v).replace('{root}', '/work')}" for k, v in sorted(spec_env.items())]
    return candidate_wall.command(inner + list(argv), tree, wall_env, protected=protected,
                                  identity_paths=identity, announce_ready=announce_ready)


def judged_spec(spec: dict, tree: Path, wall_env: dict, identity, protected) -> dict:
    out = dict(spec)
    env = spec.get("env", {})
    out["build"] = [walled(cmd, tree, env, wall_env, identity, protected) for cmd in spec.get("build", [])]
    command = spec["run"]
    if spec.get("stdin_via") == "moo-vararg":
        if spec.get("language") != "moo" or command != ["moo", "main.moo", "-a"]:
            raise ValueError("unexpected command for Moo vararg transport")
        out.pop("stdin_via")
        command = ["/usr/bin/python3", "-I", "-B", "-c", MOO_VARARG_DRIVER]
    elif spec.get("language") == "lobster" and command == ["python3", "-IB", "tests/lobster_results.py"]:
        command = ["/usr/bin/python3", "-I", "-B", "-c", LOBSTER_OUTPUT_DRIVER, *command]
    out["run"] = walled(command, tree, env, wall_env, identity, protected)
    out["toolchain"] = [dict(t, cmd=walled(t["cmd"], tree, env, wall_env, identity, protected, announce_ready=False))
                        for t in spec.get("toolchain", [])]
    out["env"] = {}
    if spec.get("interactor_run"):
        raise ValueError("interactive corpus cards are not supported yet")
    return out


def red_witness(lines: list[str]) -> tuple[str, str]:
    """(referee_case, red kind) from the judge's own lines."""
    if any(line.startswith("BUILD FAILED") for line in lines):
        return "build: build failed", "build-error"
    for line in lines:
        m = re.match(r"^FAIL ([^\s:]+): (.*)$", line)
        if m:
            why = m.group(2)
            if why.startswith(("crashed", "exited with status")):
                return f"{m.group(1)}: exited nonzero", "case-exit"
            if why.startswith(("no result", "unreadable result", "malformed", "reported more than once")):
                return f"{m.group(1)}: invalid response", "malformed-reply"
            return f"{m.group(1)}: mismatch", "mismatch"
        if line.startswith("FAIL: the driver exited"):
            return "run: exited nonzero", "case-exit"
    return "", "unknown"


def judge(code, output: str, cases: int) -> dict:
    """One phase's outcome from the judge's exit status and its last RESULT line."""
    lines = output.splitlines()
    results = [RESULT.match(line) for line in lines]
    last = next((m for m in reversed(results) if m), None)
    kind = last.group(1) if last else ""
    out = {"outcome": "hold", "cause": "", "case": "", "red_kind": None}
    if code == 124 and kind == "timeout":
        out.update(outcome="timeout", cause="timeout:" + last.group(2))
    elif code == 0 and kind == "pass" and last.group(2).strip() == f"{cases}/{cases}":
        out["outcome"] = "green"
    elif code == 1 and kind == "fail":
        case, red = red_witness(lines)
        out.update(outcome="red", case=case, red_kind=red, cause="RESULT fail" + last.group(2))
    elif code == 123 and kind == "hold":
        out["cause"] = "hold:" + last.group(2)
    else:
        out["cause"] = f"judge ended without a matching RESULT (exit {code})"
    if out["outcome"] in ("green", "red"):
        from toolchains import infra_signature
        # a card's own host or driver that needs a Go module the wall's cache lacks: the machine, not
        # the submission (corpus briefs allow the standard library only)
        infra = infra_signature(output) or next((s for s in GO_MODULE_MISSING if s in output), "")
        if infra or "bwrap: " in output:
            out.update(outcome="hold", case="", red_kind=None,
                       cause="infrastructure: " + (infra or "bubblewrap could not start the wall"))
    return out


def run_phase(name, base: Path, submission: Path, meta, spec_bytes: bytes, timeout, tmp: Path, protected) -> dict:
    from run_card import copy_submission, toolchain_env
    tree = tmp / name
    copy_submission(base, tree)
    for rel in owned(meta):
        src = submission / rel
        if src.is_symlink() or not src.is_file():
            raise ValueError(f"submission lacks its owned file {rel}")
        (tree / rel).write_bytes(src.read_bytes())
    spec = json.loads(spec_bytes)
    passwd, group = candidate_wall.identity()
    identity = (tmp / (name + ".passwd"), tmp / (name + ".group"))
    identity[0].write_text(passwd)
    identity[1].write_text(group)
    path = tmp / (name + "-spec.json")
    path.write_text(json.dumps(judged_spec(spec, tree, toolchain_env(), identity, protected)))
    argv = [sys.executable, "-I", "-B", str(JUDGE), "--root", str(tree), "--spec", str(path)]
    checkers = store() / "checkers" if name == "referee" else None
    if checkers is not None and checkers.is_dir():
        argv += ["--checker-root", str(checkers)]
    try:
        done = subprocess.run(argv, cwd=tmp, env={"PATH": "/usr/bin:/bin", "LANG": "C.UTF-8"},
                              capture_output=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"outcome": "timeout", "cause": f"the {name} exceeded its time limit of {timeout}s",
                "case": "", "red_kind": None, "exit": None, "output": ""}
    text = (done.stdout + done.stderr).decode("utf-8", "replace")
    result = judge(done.returncode, done.stdout.decode("utf-8", "replace"), len(spec["cases"]))
    return dict(result, exit=done.returncode, output=text)


def score(meta, candidate: Path, gate_timeout, referee_timeout) -> dict:
    from run_card import combine, copy_submission
    out = dict(gate_exit=None, gate="hold", gate_cause="", referee="hold", referee_case="", referee_cause="",
               referee_red_kind=None, referee_diagnostic="", verdict="hold", cause="", fail_kind=None,
               gate_output="", referee_output="", cases=0, case_list_sha256="", hook_cases=[])
    try:
        validate(meta)
        hidden = referee_bytes(meta)
        cases = json.loads(hidden)["cases"]
        out["cases"] = len(cases)
        out["case_list_sha256"] = sha(json.dumps([c["id"] for c in cases]).encode())
        with tempfile.TemporaryDirectory(prefix="corpus-grade-") as td:
            tmp = Path(td)
            base = tmp / "base"
            export_base(meta, base)
            submission = tmp / "submission"
            copy_submission(candidate, submission)
            protected = (store(), base, submission, candidate.resolve())
            gate = run_phase("gate", base, submission, meta, (base / "tests" / "check.json").read_bytes(),
                             gate_timeout, tmp, protected)
            ref = run_phase("referee", base, submission, meta, hidden, referee_timeout, tmp, protected)
        out.update(gate={"green": "pass", "red": "fail"}.get(gate["outcome"], gate["outcome"]),
                   gate_exit=gate["exit"], gate_cause=gate["cause"] if gate["outcome"] != "green" else "",
                   gate_output=gate["output"], referee=ref["outcome"], referee_case=ref["case"],
                   referee_cause=ref["cause"], referee_red_kind=ref["red_kind"],
                   referee_output=ref["output"])
        if ref["outcome"] != "green":
            out["referee_diagnostic"] = ref["output"][-6000:]
        out["verdict"] = combine(out["gate"], out["referee"])
        if out["verdict"] == "fail":
            if out["referee"] == "red":
                out["fail_kind"] = out["referee_red_kind"]
            else:
                out["fail_kind"] = "build-error" if gate["red_kind"] == "build-error" else "gate-test-failure"
        if out["verdict"] != "pass":
            side = {"green": "pass", "red": "fail"}.get(out["referee"], out["referee"])
            if out["gate"] == out["verdict"] and out["gate_cause"]:
                out["cause"] = "gate: " + out["gate_cause"]
            elif side == out["verdict"]:
                out["cause"] = "referee: " + (out["referee_case"] or out["referee_cause"])
            else:
                out["cause"] = out["gate_cause"] or out["referee_cause"] or "the scoring did not complete"
    except (ValueError, KeyError, TypeError, OSError, UnicodeError, candidate_wall.WallError) as exc:
        out["cause"] = out["referee_cause"] = str(exc)
    return out
