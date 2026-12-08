# SPDX-License-Identifier: AGPL-3.0-or-later
# canary: sprint-corpus-af3d9fb9-346a-4bfb-8a05-966745b156a1
"""The card check: build the driver, run it, compare its outputs with the expected ones.

    python3 tests/check.py                 the public gate (DONE-WHEN), run from the card's root
    python3 check.py --root DIR --spec F   the referee: the same, with a private spec file

The spec (tests/check.json for the gate) names the toolchain, the build and run commands, the
interface and the cases with their expected results. The driver prints one line per case,

    @@case <id> {"v": <value>}   the call returned <value>
    @@case <id> {"e": 1}         the call reported an error (the language's convention)
    @@case <id> {"x": "<why>"}   the call crashed or raised something else

and this script judges those lines; nothing the code under test prints decides a verdict.
The last line is the verdict:

    RESULT pass <n>/<n>     exit 0
    RESULT fail <k>/<n>     exit 1 (a case wrong or missing, or the build failed)
    RESULT hold <why>       exit 123 (the toolchain is missing or too old)
    RESULT timeout <what>   exit 124 (a time limit ran out: never a failure)

Standard library only; Python 3.11 or newer.
"""
import argparse
import hashlib
from pathlib import Path
import tempfile
import json
import os
import re
import subprocess
import sys


# ---- compare (the same rules as cardgen/record.py) -------------------------------------------

def parse_type(s):
    s = s.strip()
    if s in ("int", "float", "bool", "string"):
        return s
    if s.startswith("list<") and s.endswith(">"):
        return ("list", parse_type(s[5:-1]))
    if s.startswith("map<string,") and s.endswith(">"):
        return ("map", parse_type(s[11:-1]))
    if s.startswith("optional<") and s.endswith(">"):
        return ("optional", parse_type(s[9:-1]))
    if s.startswith("set<") and s.endswith(">"):
        return ("set", parse_type(s[4:-1]))
    if s.startswith("tuple<") and s.endswith(">"):
        parts, depth, cur = [], 0, ""
        for ch in s[6:-1]:
            if ch == "," and depth == 0:
                parts.append(cur)
                cur = ""
                continue
            depth += (ch == "<") - (ch == ">")
            cur += ch
        parts.append(cur)
        return ("tuple",) + tuple(parse_type(x) for x in parts)
    raise ValueError("not a type: " + s)


def _eq(t, want, have, tol):
    if t == "float":
        if isinstance(have, bool) or not isinstance(have, (int, float)):
            return False
        return abs(have - want) <= tol or abs(have - want) <= tol * abs(want)
    if t == "int":
        return isinstance(have, int) and not isinstance(have, bool) and have == want
    if t in ("bool", "string"):
        return type(have) is type(want) and have == want
    if t[0] == "optional":
        return have is None if want is None else (have is not None and _eq(t[1], want, have, tol))
    if t[0] == "tuple":
        return isinstance(have, list) and len(have) == len(want) == len(t) - 1 and all(
            _eq(et, w, h, tol) for et, w, h in zip(t[1:], want, have))
    if t[0] == "set":
        return _as_set(t[1], want, have, tol)
    if t[0] == "list":
        return isinstance(have, list) and len(have) == len(want) and all(
            _eq(t[1], w, h, tol) for w, h in zip(want, have))
    return isinstance(have, dict) and set(have) == set(want) and all(
        _eq(t[1], want[k], have[k], tol) for k in want)


def _as_set(et, want, have, tol):
    """have equals want as sets: same size, no repeats, every element matched once."""
    if not isinstance(have, list) or len(have) != len(want):
        return False
    rest = list(have)
    for w in want:
        for i, h in enumerate(rest):
            if _eq(et, w, h, tol):
                del rest[i]
                break
        else:
            return False
    return True


def values_equal(fn, want, have):
    t = parse_type(fn["returns"])
    tol = fn.get("tolerance", 1e-6)
    if fn.get("compare", "exact") == "set" and isinstance(t, tuple) and t[0] in ("list", "set"):
        return _as_set(t[1], want, have, tol)
    if fn.get("compare", "exact") == "unordered" and isinstance(t, tuple) and t[0] == "list":
        if not isinstance(have, list) or len(have) != len(want):
            return False
        rest = list(have)
        for w in want:
            for i, h in enumerate(rest):
                if _eq(t[1], w, h, tol):
                    del rest[i]
                    break
            else:
                return False
        return True
    return _eq(t, want, have, tol)


def canon_stdout(s):
    s = s.replace("\r\n", "\n").replace("\r", "\n")
    return "\n".join(l.rstrip(" \t") for l in s.split("\n")).strip()


def stdout_equal(iface, want, have):
    mode = iface.get("compare", "tokens")
    if iface.get("case_insensitive"):
        want, have = want.casefold(), have.casefold()
    if mode == "exact":
        return want == have
    if mode == "lines":
        return canon_stdout(want) == canon_stdout(have)
    a, b = want.split(), have.split()
    if mode == "tokens":
        return a == b
    if mode == "tokens_casefold":
        return [x.casefold() for x in a] == [x.casefold() for x in b]
    tol = iface.get("tolerance", 1e-6)
    if len(a) != len(b):
        return False
    for x, y in zip(a, b):
        try:
            fx, fy = float(x), float(y)
        except ValueError:
            if x != y:
                return False
            continue
        kind = iface.get("tolerance_kind", "either")
        ok_abs = abs(fx - fy) <= tol
        ok_rel = abs(fx - fy) <= tol * abs(fx)
        if not {"abs": ok_abs, "rel": ok_rel}.get(kind, ok_abs or ok_rel):
            return False
    return True


# ---- running ---------------------------------------------------------------------------------

def say(line):
    sys.stdout.write(line + "\n")
    sys.stdout.flush()


def version_tuple(s):
    return tuple(int(x) for x in re.findall(r"\d+", s)[:3])


VERSION = r"(\d+\.\d+(?:\.\d+)?)"


def probe_version(text, pattern=None):
    """The toolchain's version in a probe's output, found anywhere in it: the adapter's own pattern
    when it matches, else the first number like 1.2 or 1.2.3 (for gcc, `cc (Ubuntu 15.2.0-16ubuntu1)
    15.2.0` gives 15.2.0 either way). None when there is none."""
    for pat in ([pattern] if pattern else []) + [VERSION]:
        m = re.search(pat, text)
        if m:
            return m.group(1)
    return None


def toolchain_ok(root, tools, env):
    """None when every tool runs and prints a version (new enough, when the probe has a min),
    else why the card is held. A probe is {"cmd": argv, "pattern": regex, "min": version}."""
    for t in tools:
        try:
            out = subprocess.run(t["cmd"], cwd=root, env=env, capture_output=True, text=True, timeout=60)
        except FileNotFoundError:
            return f"{t['cmd'][0]} not found"
        except subprocess.TimeoutExpired:
            return f"{t['cmd'][0]}: version probe timed out"
        text = out.stdout + out.stderr
        v = probe_version(text, t.get("pattern"))
        if out.returncode != 0 or v is None:
            return f"{' '.join(t['cmd'])}: no version ({text.strip()[:200]})"
        if "min" in t and version_tuple(v) < version_tuple(t["min"]):
            return f"{t['cmd'][0]} {v} is older than {t['min']}"
    return None


def no_dup_keys(pairs):
    seen = {}
    for k, v in pairs:
        if k in seen:
            raise ValueError("duplicate key " + k)
        seen[k] = v
    return seen


def resolve_ref(ref):
    """A pinned external file ({path, sha256, size}) under $SPRINT_CORPUS_DATASETS; None if absent or
    not the pinned bytes (the caller holds)."""
    import hashlib
    base = os.environ.get("SPRINT_CORPUS_DATASETS", "")
    path = os.path.join(base, ref["path"])
    if not base or not os.path.isfile(path):
        return None
    with open(path, "rb") as f:
        data = f.read()
    if len(data) != ref.get("size", len(data)) or hashlib.sha256(data).hexdigest() != ref["sha256"]:
        return None
    return data


def run_interactive(spec, root, env, argv, data, want, per_case, tmp):
    """Kattis protocol: interactor <input> <answer> <feedback_dir>, its stdout piped to the
    candidate's stdin and the candidate's stdout to its stdin. 42 right, 43 wrong, else a hold."""
    import tempfile
    d = tempfile.mkdtemp(dir=tmp)
    inp, ans, fb = os.path.join(d, "in"), os.path.join(d, "ans"), os.path.join(d, "feedback")
    os.makedirs(fb)
    with open(inp, "wb") as f:
        f.write(data)
    with open(ans, "w") as f:
        f.write(want.get("stdout", ""))
    r1, w1 = os.pipe()  # interactor -> candidate
    r2, w2 = os.pipe()  # candidate -> interactor
    inter = subprocess.Popen(spec["interactor_run"] + [inp, ans, fb], cwd=root, env=env, stdin=r2, stdout=w1,
                             stderr=subprocess.DEVNULL)
    cand = subprocess.Popen(argv, cwd=root, env=env, stdin=r1, stdout=w2, stderr=subprocess.PIPE)
    for fd in (r1, w1, r2, w2):
        os.close(fd)
    try:
        _, err = cand.communicate(timeout=per_case)
        code = inter.wait(timeout=per_case)
    except subprocess.TimeoutExpired:
        cand.kill()
        inter.kill()
        cand.wait()
        inter.wait()
        return "timeout", ""
    if code == 42 and cand.returncode == 0:
        return "ok", ""
    if code == 43 or (code == 42 and cand.returncode != 0):
        return "fail", f"interactor {code}, program exit {cand.returncode}: {err.decode('utf-8', 'replace')[-200:]!r}"
    return "hold", f"interactor exited {code}"


def run_stdio(spec, root, env, scale):
    """stdio: one process per case, the case's input on stdin, its stdout judged here (or, with an
    interactor, judged by the interactor)."""
    import hashlib
    import tempfile
    iface = spec["interface"]
    limits = iface.get("limits") or {}
    # the source's time limit, times the language's factor, never under 10 s: a slow machine is not
    # a wrong answer, and an overrun is reported as a timeout, never a failure
    per_case = max(10.0, limits.get("time_ms", 2000) / 1000.0 * spec.get("time_factor", 1.0) * 5) * scale
    passed, timed, n = 0, [], len(spec["cases"])
    tmp = tempfile.mkdtemp(prefix="check-")
    for c in spec["cases"]:
        cid, want = c["id"], dict(c["expected"])
        if "stdin_ref" in c:
            data = resolve_ref(c["stdin_ref"])
            if data is None:
                say(f"RESULT hold {cid}: pinned input {c['stdin_ref']['path']} missing or not its sha256 "
                    "(set SPRINT_CORPUS_DATASETS)")
                return 123
        else:
            data = c["stdin"].encode("utf-8")
        if "stdout_ref" in want:
            raw = resolve_ref(want.pop("stdout_ref"))
            if raw is None:
                say(f"RESULT hold {cid}: pinned answer missing or not its sha256 (set SPRINT_CORPUS_DATASETS)")
                return 123
            want["stdout"] = raw.decode("utf-8", "replace")
        argv = list(spec["run"])
        if spec.get("interactor_run"):
            verdict, why = run_interactive(spec, root, env, argv, data, want, per_case, tmp)
            if verdict == "ok":
                passed += 1
                say(f"ok {cid}")
            elif verdict == "timeout":
                timed.append(cid)
                say(f"TIMEOUT {cid}: no exit within {per_case:.0f}s")
            elif verdict == "fail":
                say(f"FAIL {cid}: {why}")
            else:
                say(f"RESULT hold {cid}: {why}")
                return 123
            continue
        if spec.get("stdin_via") == "hex-arg":
            argv.append(data.hex())
            data = b""
        try:
            if spec.get("stdin_via") == "moo-vararg":
                # The interpreter accepts varargs and cannot read stdin. Preserve exactly one
                # lower-case hex argument without relying on the platform's exec argument limit.
                with tempfile.TemporaryDirectory(prefix="moo-stdio-") as directory:
                    script = Path(directory) / "main.moo"
                    program = (Path(root) / "main.moo").read_bytes()
                    script.write_bytes(b"local function run(...)\n" + program
                                       + b'\nend\nrun("' + data.hex().encode("ascii") + b'")\n')
                    p = subprocess.run(["moo", str(script)], cwd=root, env=env, input=b"",
                                       capture_output=True, timeout=per_case)
            else:
                p = subprocess.run(argv, cwd=root, env=env, input=data, capture_output=True, timeout=per_case)
        except subprocess.TimeoutExpired:
            timed.append(cid)
            say(f"TIMEOUT {cid}: no exit within {per_case:.0f}s")
            continue
        except FileNotFoundError:
            say("RESULT hold %s not found" % argv[0])
            return 123
        have = p.stdout.decode("utf-8", "replace")
        if p.returncode != 0:
            say(f"FAIL {cid}: exited with status {p.returncode}: {p.stderr.decode('utf-8', 'replace')[-300:]!r}")
            continue
        if "stdout" in want:
            ok = stdout_equal(iface, want["stdout"], have)
        else:
            ok = hashlib.sha256((want.get("salt", "") + canon_stdout(have)).encode()).hexdigest() == want["stdout_sha256"]
        if ok:
            passed += 1
            say(f"ok {cid}")
        else:
            shown = want.get("stdout", "(hashed)")
            say(f"FAIL {cid}: want {shown[:200]!r} have {have[:200]!r}")
    if passed == n and n > 0:
        say(f"RESULT pass {n}/{n}")
        return 0
    if passed + len(timed) == n and timed:
        say(f"RESULT timeout run of {len(timed)} case(s) (limit {per_case:.0f}s each): {' '.join(timed[:10])}")
        return 124
    say(f"RESULT fail {passed}/{n}")
    return 1


def installed_checker(root, declaration):
    path = Path(declaration["path"])
    if declaration["language"] != "python" or path.suffix != ".py":
        raise ValueError("unsupported function checker language")
    if path.parts[:2] != ("private", "checkers") or ".." in path.parts:
        raise ValueError("checker path must be under private/checkers")
    base = Path(root).resolve()
    source = (base / Path(*path.parts[2:])).resolve()
    if not source.is_relative_to(base):
        raise ValueError("checker outside trusted directory")
    return source.read_bytes()


def load_checkers(spec, root):
    programs = {}
    for fn in spec["interface"].get("functions", []):
        declaration = fn.get("checker")
        if declaration is None:
            continue
        pin = spec.get("function_checkers", {}).get(fn["name"], {})
        if root is not None:
            source = installed_checker(root, declaration)
        elif declaration.get("export_safe") is True and "source" in pin:
            source = pin["source"].encode("utf-8")
        else:
            raise ValueError(f"{fn['name']}: standalone checker unavailable; install trusted judge")
        if hashlib.sha256(source).hexdigest() != pin.get("sha256"):
            raise ValueError(f"{fn['name']}: function checker pin mismatch")
        programs[fn["name"]] = source
    return programs


def member_identity(kind, value):
    """A hashable identity respecting the member's declared ordered or unordered shape."""
    if isinstance(kind, str) or value is None:
        return value
    tag = kind[0]
    if tag == "optional":
        return member_identity(kind[1], value)
    if tag == "map":
        return frozenset((key, member_identity(kind[1], item)) for key, item in value.items())
    if tag == "tuple":
        return tuple(member_identity(t, item) for t, item in zip(kind[1:], value))
    members = (member_identity(kind[1], item) for item in value)
    return frozenset(members) if tag == "set" else tuple(members)


def checker_value_valid(kind, value):
    if kind == "int":
        return type(value) is int and -(1 << 63) <= value < (1 << 63)
    if kind == "float":
        return type(value) in (int, float) and abs(value) <= sys.float_info.max
    if kind == "string":
        return isinstance(value, str)
    if kind == "bool":
        return type(value) is bool
    if kind[0] == "optional":
        return value is None or checker_value_valid(kind[1], value)
    if kind[0] == "map":
        return isinstance(value, dict) and all(checker_value_valid(kind[1], v) for v in value.values())
    if not isinstance(value, list):
        return False
    if kind[0] == "tuple":
        return len(kind) - 1 == len(value) and all(checker_value_valid(t, v) for t, v in zip(kind[1:], value))
    if not all(checker_value_valid(kind[1], v) for v in value):
        return False
    return kind[0] != "set" or len({member_identity(kind[1], item) for item in value}) == len(value)


def python_result(kind, wire):
    """Verify the native container tag before exposing a JSON value to any comparison."""
    if isinstance(kind, str):
        if not checker_value_valid(kind, wire):
            raise ValueError("wrong scalar type")
        return float(wire) if kind == "float" else wire
    tag = kind[0]
    if tag == "optional":
        return None if wire is None else python_result(kind[1], wire)
    if not isinstance(wire, dict) or set(wire) != {tag}:
        raise ValueError("wrong container type")
    items = wire[tag]
    if tag == "map":
        if not isinstance(items, dict) or not all(isinstance(key, str) for key in items):
            raise ValueError("invalid map")
        return {key: python_result(kind[1], item) for key, item in items.items()}
    if not isinstance(items, list):
        raise ValueError("invalid items")
    if tag == "tuple":
        if len(items) != len(kind) - 1:
            raise ValueError("wrong tuple length")
        return [python_result(member, item) for member, item in zip(kind[1:], items)]
    values = [python_result(kind[1], item) for item in items]
    if tag == "set" and len({member_identity(kind[1], item) for item in values}) != len(values):
        raise ValueError("duplicate set element")
    return values


def judge_function(source, case, actual, limit):
    with tempfile.TemporaryDirectory(prefix="function-judge-") as directory:
        work = Path(directory)
        (work / "checker.py").write_bytes(source)
        for name, value in (("args", case["args"]), ("expected", case["expected"]), ("actual", actual)):
            (work / (name + ".json")).write_text(json.dumps(value, allow_nan=False), encoding="utf-8")
        try:
            result = subprocess.run([sys.executable, "-I", "-B", "checker.py", "args.json",
                                     "expected.json", "actual.json"], cwd=work, timeout=limit,
                                    stdin=subprocess.DEVNULL, stdout=subprocess.DEVNULL,
                                    stderr=subprocess.DEVNULL)
        except subprocess.TimeoutExpired:
            say(f"RESULT timeout checker for {case['id']} (limit {limit:g}s)")
            return 124
        except OSError as error:
            say(f"RESULT hold checker for {case['id']} could not start: {error}")
            return 123
        if result.returncode not in (0, 1):
            say(f"RESULT hold checker for {case['id']} exited {result.returncode}")
            return 123
        return result.returncode


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--root", default=".")
    ap.add_argument("--spec", default="tests/check.json")
    ap.add_argument("--checker-root", help="installed trusted private/checkers directory")
    ap.add_argument("--timeout", type=float, default=None, help="scale every time limit by this factor")
    a = ap.parse_args()
    root = os.path.abspath(a.root)
    spec_path = a.spec if os.path.isabs(a.spec) else os.path.join(root, a.spec)
    with open(spec_path) as f:
        spec = json.load(f)
    scale = a.timeout or 1.0
    try:
        checkers = load_checkers(spec, a.checker_root)
    except (ValueError, OSError, KeyError) as error:
        say(f"RESULT hold {error}")
        return 123
    env = dict(os.environ)
    env.update({k: v.replace("{root}", root) for k, v in spec.get("env", {}).items()})
    why = toolchain_ok(root, spec.get("toolchain", []), env)
    if why:
        say("RESULT hold " + why)
        return 123
    if "files" in spec:  # the referee's driver, written into the candidate tree
        for rel, text in spec["files"].items():
            path = os.path.join(root, rel)
            os.makedirs(os.path.dirname(path), exist_ok=True)
            with open(path, "w") as f:
                f.write(text)
    for cmd in spec.get("build", []):
        try:
            b = subprocess.run(cmd, cwd=root, env=env, capture_output=True, text=True,
                               timeout=spec.get("build_timeout", 600) * scale)
        except subprocess.TimeoutExpired:
            say("RESULT timeout build (limit %ds)" % (spec.get("build_timeout", 600) * scale))
            return 124
        except FileNotFoundError:
            say("RESULT hold %s not found" % cmd[0])
            return 123
        if b.returncode != 0:
            sys.stdout.write((b.stdout + b.stderr)[-6000:])
            say("BUILD FAILED: " + " ".join(cmd))
            say("RESULT fail 0/%d" % len(spec["cases"]))
            return 1
    if spec["interface"]["kind"] == "stdio":
        return run_stdio(spec, root, env, scale)
    limit = spec.get("run_timeout", 120) * scale
    try:
        r = subprocess.run(spec["run"], cwd=root, env=env, capture_output=True, timeout=limit,
                           stdin=subprocess.DEVNULL)
    except subprocess.TimeoutExpired:
        say("RESULT timeout run (limit %ds)" % limit)
        return 124
    got = {}
    dup = set()
    for line in r.stdout.split(b"\n"):
        if not line.startswith(b"@@case "):
            continue
        parts = line.split(b" ", 2)
        if len(parts) != 3:
            continue
        if parts[1] in got:
            dup.add(parts[1])
        got[parts[1]] = parts[2]
    iface = spec["interface"]
    fns = {f["name"]: f for f in iface.get("functions", [])}
    passed = 0
    for c in spec["cases"]:
        cid, want = c["id"], c["expected"]
        case_id = cid.encode("utf-8")
        line = got.get(case_id)
        if case_id in dup:
            say(f"FAIL {cid}: reported more than once")
            continue
        if line is None:
            say(f"FAIL {cid}: no result (the driver stopped before it)")
            continue
        try:
            decoded = line.decode("utf-8")
            have = json.loads(decoded, object_pairs_hook=no_dup_keys)
            # JSON escapes can introduce an unpaired surrogate even in ASCII output.
            if "\\u" in decoded:
                json.dumps(have, ensure_ascii=False).encode("utf-8")
        except ValueError as e:
            say(f"FAIL {cid}: unreadable result {line[:200]!r} ({e})")
            continue
        if not isinstance(have, dict) or len(have) != 1 or not have.keys() <= {"v", "e", "x"}:
            say(f"FAIL {cid}: malformed function result")
            continue
        if "x" in have:
            say(f"FAIL {cid}: crashed: {str(have['x'])[:300]}")
            continue
        if spec.get("result_encoding") == "python-containers-v1" and "v" in have:
            try:
                have["v"] = python_result(parse_type(fns[c["fn"]]["returns"]), have["v"])
            except (ValueError, RecursionError):
                say(f"FAIL {cid}: value outside declared return type")
                continue
        fn = fns[c["fn"]]
        if "v" in have and (c["fn"] in checkers or "set<" in fn["returns"]):
            if not checker_value_valid(parse_type(fn["returns"]), have["v"]):
                say(f"FAIL {cid}: value outside declared return type")
                continue
        if c["fn"] in checkers:
            if "e" in have and (not fn.get("errors") or type(have["e"]) is not int or have["e"] != 1):
                say(f"FAIL {cid}: malformed error result")
                continue
            actual = {"value": have["v"]} if "v" in have else {"error": ""}
            try:
                code = judge_function(checkers[c["fn"]], c, actual, limit)
            except ValueError:
                say(f"FAIL {cid}: result is not a JSON value")
                continue
            if code in (123, 124):
                return code
            ok = code == 0
        elif "error" in want:
            ok = "e" in have
        elif "value_sha256" in want:
            # a hashed expectation (docs/problem-record.md): compared exactly, in canonical form
            import hashlib
            canon = json.dumps(have.get("v"), sort_keys=True, separators=(",", ":"), ensure_ascii=False)
            ok = "v" in have and hashlib.sha256((want.get("salt", "") + canon).encode()).hexdigest() == want["value_sha256"]
        else:
            ok = "v" in have and values_equal(fns[c["fn"]], want["value"], have["v"])
        if ok:
            passed += 1
            say(f"ok {cid}")
        else:
            w = json.dumps(want, ensure_ascii=False)
            h = json.dumps(have, ensure_ascii=False)
            say(f"FAIL {cid}: {c.get('fn', '')}{json.dumps(c.get('args', c.get('stdin')), ensure_ascii=False)[:300]} want {w[:300]} have {h[:300]}")
    n = len(spec["cases"])
    if r.returncode != 0 and passed == n:
        err = r.stderr.decode("utf-8", "replace")[-2000:]
        sys.stdout.write(err)
        say(f"FAIL: the driver exited with status {r.returncode}")
        passed -= 1
    if passed == n and n > 0:
        say(f"RESULT pass {n}/{n}")
        return 0
    say(f"RESULT fail {max(passed, 0)}/{n}")
    return 1


if __name__ == "__main__":
    sys.exit(main())
