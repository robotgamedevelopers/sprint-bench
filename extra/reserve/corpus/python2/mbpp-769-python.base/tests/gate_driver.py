# canary: sprint-corpus-5476326f-5982-4412-9122-19842634428e
# The gate driver: calls the functions in 769.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"diff": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "diff", [[10, 15, 20, 25, 30, 35, 40], [25, 40, 35]]], ["p001", "diff", [[1, 2, 3, 4, 5], [6, 7, 1]]], ["p002", "diff", [[1, 2, 3], [6, 7, 1]]], ["p003", "diff", [[], []]], ["p004", "diff", [[], [1, 2, 3]]], ["p005", "diff", [[1, 2, 3], []]], ["p006", "diff", [[6, 4, 5], [6, 4, 5]]], ["p007", "diff", [[1, 3, 4], [1, 3, 4]]], ["p008", "diff", [[1, 2, 3, 2], []]], ["p009", "diff", [[10, 3, 4], [10, 3, 4]]], ["p010", "diff", [[6, 4, 25], [6, 4, 25]]], ["p011", "diff", [[1, 3, 4, 4], [1, 3, 4, 4]]], ["p012", "diff", [[3, 3, 3, 3], [3, 3, 3, 3]]], ["p013", "diff", [[1, 2, 3, 3], [1, 2, 3, 3]]], ["p014", "diff", [[2, 3, 5, 5], [2, 3, 5, 5]]], ["p015", "diff", [[45, 3, 4, 5], [45, 3, 4, 5]]], ["p016", "diff", [[1, 2, 3, 4], [5, 4, 3, 2, 1]]], ["p017", "diff", [[1, 2, 3], [5, 4, 3, 2, 1]]], ["p018", "diff", [[1, 2, 3, 4], [8, 4, 3, 2, 1]]], ["p019", "diff", [[1, 2, 3, 4, 5], [5, 4, 3, 2, 1]]], ["p020", "diff", [[1, 2, 3, 4, 5], [1, 2, 3, 4, 5]]], ["p021", "diff", [[3, 3, 3, 3, 3], [3, 3, 3, 3, 3]]], ["p022", "diff", [[1, 2, 2, 3, 6], [1, 2, 2, 3, 6]]], ["p023", "diff", [[1, 3, 4, 1, 5], [1, 3, 4, 1, 5]]], ["p024", "diff", [[1, 2, 2, 3, 2], [1, 2, 2, 3, 2]]], ["p025", "diff", [[-72, 2, 3, 4], [-72, 2, 3, 4]]], ["p026", "diff", [[1, 2, 2, 6, 6], [1, 2, 2, 6, 6]]]]')

try:
    M = __import__('769')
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
