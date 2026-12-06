# canary: sprint-corpus-d2594fee-6e25-4c13-9569-ef1ac5c4bd13
# The gate driver: calls the functions in 140.py with each case and prints the raw
# result; tests/check.py judges. Do not edit.
import json
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
_out = sys.stdout
sys.stdout = sys.stderr


def _norm(t, v):
    if t == "int":
        if isinstance(v, bool) or not isinstance(v, int):
            raise TypeError("want int, have %r" % (v,))
        return v
    if t == "float":
        if isinstance(v, bool) or not isinstance(v, (int, float)) or not math.isfinite(v):
            raise TypeError("want a finite float, have %r" % (v,))
        return float(v)
    if t == "bool":
        if not isinstance(v, bool):
            raise TypeError("want bool, have %r" % (v,))
        return v
    if t == "string":
        if not isinstance(v, str):
            raise TypeError("want str, have %r" % (v,))
        return v
    k = t[0]
    if k == "optional":
        return None if v is None else _norm(t[1], v)
    if k == "map":
        if not isinstance(v, dict) or not all(isinstance(x, str) for x in v):
            raise TypeError("want dict[str, ...], have %r" % (v,))
        return {x: _norm(t[1], y) for x, y in v.items()}
    if k == "tuple":
        if not isinstance(v, (tuple, list)) or len(v) != len(t) - 1:
            raise TypeError("want a %d-tuple, have %r" % (len(t) - 1, v))
        return [_norm(e, y) for e, y in zip(t[1:], v)]
    if not isinstance(v, (list, tuple, set, frozenset)):
        raise TypeError("want a sequence, have %r" % (v,))
    return [_norm(t[1], y) for y in v]


def _t(j):
    return j if isinstance(j, str) else tuple([j[0]] + [_t(x) for x in j[1:]])


RETURNS = {k: _t(v) for k, v in json.loads('{"fix_spaces": "string"}').items()}
CASES = json.loads('[["p000", "fix_spaces", ["Example"]], ["p001", "fix_spaces", ["Mudasir Hanif "]], ["p002", "fix_spaces", ["Yellow Yellow  Dirty  Fellow"]], ["p003", "fix_spaces", ["Exa   mple"]], ["p004", "fix_spaces", ["   Exa 1 2 2 mple"]], ["p005", "fix_spaces", [""]], ["p006", "fix_spaces", ["2"]], ["p007", "fix_spaces", ["1"]], ["p008", "fix_spaces", ["E"]], ["p009", "fix_spaces", ["R"]], ["p010", "fix_spaces", ["s"]], ["p011", "fix_spaces", ["3"]], ["p012", "fix_spaces", ["h"]], ["p013", "fix_spaces", ["T"]], ["p014", "fix_spaces", ["n"]], ["p015", "fix_spaces", [" "]], ["p016", "fix_spaces", ["m"]], ["p017", "fix_spaces", ["e"]], ["p018", "fix_spaces", ["a"]], ["p019", "fix_spaces", ["in"]], ["p020", "fix_spaces", ["   "]], ["p021", "fix_spaces", ["gs"]], ["p022", "fix_spaces", ["  "]], ["p023", "fix_spaces", ["11"]], ["p024", "fix_spaces", ["wo"]], ["p025", "fix_spaces", ["hh"]], ["p026", "fix_spaces", ["hs"]], ["p027", "fix_spaces", ["-E"]], ["p028", "fix_spaces", ["ss"]]]')

try:
    M = __import__('140')
except BaseException as e:
    for cid, fn, args in CASES:
        _out.write("@@case %s %s\n" % (cid, json.dumps({"x": "import failed: %r" % (e,)})))
    sys.exit(0)

for cid, fn, args in CASES:
    try:
        v = getattr(M, fn)(*args)
        res = {"v": _norm(RETURNS[fn], v)}
    except ValueError:
        res = {"e": 1}
    except BaseException as e:
        res = {"x": "%s: %s" % (type(e).__name__, e)}
    _out.write("@@case %s %s\n" % (cid, json.dumps(res, ensure_ascii=False)))
    _out.flush()
