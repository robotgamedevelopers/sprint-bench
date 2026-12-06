# canary: sprint-corpus-68b350a7-cc5a-4293-93f8-04b12f4be740
# The gate driver: calls the functions in 292.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"find": "int"}').items()}
CASES = json.loads('[["p000", "find", [10, 3]], ["p001", "find", [4, 2]], ["p002", "find", [20, 5]], ["p003", "find", [0, 5]], ["p004", "find", [0, 1]], ["p005", "find", [1, 1]], ["p006", "find", [0, 2]], ["p007", "find", [5, 1]], ["p008", "find", [6, 1]], ["p009", "find", [2, 1]], ["p010", "find", [5, 5]], ["p011", "find", [2, 2]], ["p012", "find", [6, 6]], ["p013", "find", [2, 5]], ["p014", "find", [1, 6]], ["p015", "find", [2, 4]], ["p016", "find", [6, 5]], ["p017", "find", [6, 2]], ["p018", "find", [7, 7]], ["p019", "find", [5, 6]], ["p020", "find", [7, 4]], ["p021", "find", [1, 2]], ["p022", "find", [1, 7]], ["p023", "find", [0, 4]], ["p024", "find", [7, 6]], ["p025", "find", [3, 3]], ["p026", "find", [7, 5]]]')

try:
    M = __import__('292')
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
