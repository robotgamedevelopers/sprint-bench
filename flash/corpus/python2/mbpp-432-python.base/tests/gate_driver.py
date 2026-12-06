# canary: sprint-corpus-ac2cc18e-a4f8-48c6-9c76-b7955a9c4106
# The gate driver: calls the functions in 432.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"median_trapezium": "float"}').items()}
CASES = json.loads('[["p000", "median_trapezium", [15, 25, 35]], ["p001", "median_trapezium", [10, 20, 30]], ["p002", "median_trapezium", [6, 9, 4]], ["p003", "median_trapezium", [0, 0, 0]], ["p004", "median_trapezium", [-88, 0, 0]], ["p005", "median_trapezium", [-88, 0, -88]], ["p006", "median_trapezium", [1, 0, 1000000]], ["p007", "median_trapezium", [0, 999999, 1000000]], ["p008", "median_trapezium", [0, 1000000, 999998]], ["p009", "median_trapezium", [1000001, 0, 1000000]], ["p010", "median_trapezium", [1000000, 0, 1000000]], ["p011", "median_trapezium", [1000001, 1000000, 0]], ["p012", "median_trapezium", [0, 10000001, 1000000]], ["p013", "median_trapezium", [-88, 999999, 10000001]], ["p014", "median_trapezium", [10000000, 1000001, 1]], ["p015", "median_trapezium", [-88, 1000000, 1000000]], ["p016", "median_trapezium", [0, 10000002, 10000002]], ["p017", "median_trapezium", [9999999, 10000001, 0]], ["p018", "median_trapezium", [0, 10000001, 10000001]], ["p019", "median_trapezium", [999997, 999998, 999997]], ["p020", "median_trapezium", [1000001, 999997, 999998]], ["p021", "median_trapezium", [-88, 10000000, 1000000]], ["p022", "median_trapezium", [999999, 1000000, 1000000]], ["p023", "median_trapezium", [1000000, 999999, 1000000]], ["p024", "median_trapezium", [999997, 1000001, 1000001]], ["p025", "median_trapezium", [999997, 999998, 10000000]], ["p026", "median_trapezium", [999999, 1000000, 10000001]]]')

try:
    M = __import__('432')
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
