# canary: sprint-corpus-c0244211-dddc-4f4c-9a04-b869d35f7e67
# The gate driver: calls the functions in 115.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"max_fill": "int"}').items()}
CASES = json.loads('[["p000", "max_fill", [[[0, 0, 1, 0], [0, 1, 0, 0], [1, 1, 1, 1]], 1]], ["p001", "max_fill", [[[0, 0, 1, 1], [0, 0, 0, 0], [1, 1, 1, 1], [0, 1, 1, 1]], 2]], ["p002", "max_fill", [[[0, 0, 0], [0, 0, 0]], 5]], ["p003", "max_fill", [[[1, 1, 1, 1], [1, 1, 1, 1]], 2]], ["p004", "max_fill", [[[1, 1, 1, 1], [1, 1, 1, 1]], 9]], ["p005", "max_fill", [[[1]], 1]], ["p006", "max_fill", [[[1]], 5]], ["p007", "max_fill", [[[0]], 1]], ["p008", "max_fill", [[[1]], 10]], ["p009", "max_fill", [[[1, 0]], 6]], ["p010", "max_fill", [[[1, 1, 1]], 2]], ["p011", "max_fill", [[[0, 0, 0]], 2]], ["p012", "max_fill", [[[1, 1, 1]], 4]], ["p013", "max_fill", [[[0, 0, 0]], 7]], ["p014", "max_fill", [[[0, 0, 0]], 3]], ["p015", "max_fill", [[[0, 0, 0]], 6]], ["p016", "max_fill", [[[1, 1, 1]], 7]], ["p017", "max_fill", [[[1, 1, 1]], 1]], ["p018", "max_fill", [[[1, 1, 1]], 6]], ["p019", "max_fill", [[[1, 1, 0]], 2]], ["p020", "max_fill", [[[0, 0, 0, 0]], 1]], ["p021", "max_fill", [[[0, 0, 0, 0]], 3]], ["p022", "max_fill", [[[0, 0, 0, 0]], 4]], ["p023", "max_fill", [[[0, 0, 0, 0]], 5]], ["p024", "max_fill", [[[1, 1, 1, 1]], 7]], ["p025", "max_fill", [[[1, 0, 0, 0]], 1]], ["p026", "max_fill", [[[0, 0, 0, 0]], 6]], ["p027", "max_fill", [[[1, 1, 1, 1]], 6]], ["p028", "max_fill", [[[0, 0, 0, 1]], 1]]]')

try:
    M = __import__('115')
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
