# canary: sprint-corpus-bb05c002-22ff-4ab7-96fa-7c6be75a1ee8
# The gate driver: calls the functions in 73.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"smallest_change": "int"}').items()}
CASES = json.loads('[["p000", "smallest_change", [[1, 2, 3, 5, 4, 7, 9, 6]]], ["p001", "smallest_change", [[1, 2, 3, 4, 3, 2, 2]]], ["p002", "smallest_change", [[1, 4, 2]]], ["p003", "smallest_change", [[1, 4, 4, 2]]], ["p004", "smallest_change", [[1, 2, 3, 2, 1]]], ["p005", "smallest_change", [[3, 1, 1, 3]]], ["p006", "smallest_change", [[1]]], ["p007", "smallest_change", [[0, 1]]], ["p008", "smallest_change", [[]]], ["p009", "smallest_change", [[1, 2]]], ["p010", "smallest_change", [[1, 2, 1]]], ["p011", "smallest_change", [[1, 4, 1]]], ["p012", "smallest_change", [[1, 2, 2, 1]]], ["p013", "smallest_change", [[1, 1, 1, 1]]], ["p014", "smallest_change", [[1, 1, 2, 1]]], ["p015", "smallest_change", [[1, 2, 3, 4]]], ["p016", "smallest_change", [[1, 2, 1, 1]]], ["p017", "smallest_change", [[1, 2, 3, 4, 5]]], ["p018", "smallest_change", [[5, 4, 3, 2, 1]]], ["p019", "smallest_change", [[1, 2, 2, 1, 2]]], ["p020", "smallest_change", [[1, 2, 2, 2, 1]]], ["p021", "smallest_change", [[1, 1, 3, 4, 5]]], ["p022", "smallest_change", [[5, 4, 2, 1, 1]]], ["p023", "smallest_change", [[5, 5, 3, 2, 1]]], ["p024", "smallest_change", [[4, 2, 1, 1, 3]]], ["p025", "smallest_change", [[1, 2, 2, 1, 1]]], ["p026", "smallest_change", [[1, 2, 3, 4, 4]]], ["p027", "smallest_change", [[1, 1, 2, 3, 4]]], ["p028", "smallest_change", [[5, 5, 3, 2, 0]]], ["p029", "smallest_change", [[2, 2, 2, 2, 2]]], ["p030", "smallest_change", [[1, 1, 2, 2, 1, 1]]], ["p031", "smallest_change", [[1, 2, 2, 2, 1, 2]]]]')

try:
    M = __import__('73')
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
