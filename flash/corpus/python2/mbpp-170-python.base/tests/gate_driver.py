# canary: sprint-corpus-d7db08d9-3ac5-4d47-96eb-3d89a3089111
# The gate driver: calls the functions in 170.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"sum_range_list": "int"}').items()}
CASES = json.loads('[["p000", "sum_range_list", [[2, 1, 5, 6, 8, 3, 4, 9, 10, 11, 8, 12], 8, 10]], ["p001", "sum_range_list", [[2, 1, 5, 6, 8, 3, 4, 9, 10, 11, 8, 12], 5, 7]], ["p002", "sum_range_list", [[2, 1, 5, 6, 8, 3, 4, 9, 10, 11, 8, 12], 7, 10]], ["p003", "sum_range_list", [[0, 1, 2, 3, 5, 8, 13, 21, 34], 3, 1]], ["p004", "sum_range_list", [[-8, -1, 4, 6, 9, 12, 15, 18], 2, 2]], ["p005", "sum_range_list", [[0, 1, 2, 3, 5, 8, 13, 21, 34], 3, 0]], ["p006", "sum_range_list", [[-3, -8, 5, 6, 12, 15, 18, 9], 2, 7]], ["p007", "sum_range_list", [[0, -6, 2, 3, 5, 8, 13, 21, 34], 3, 1]], ["p008", "sum_range_list", [[-3, -1, 4, 6, 9, 12, 15, 18], 2, 5]], ["p009", "sum_range_list", [[0, 1, 1, 2, 3, 5, 8, 13, 21, 34], 3, 1]], ["p010", "sum_range_list", [[-8, -1, 4, 6, 12, 15, 19, 12], 2, 6]], ["p011", "sum_range_list", [[-2, -1, 0, 1, 2, 3, 5, 6, 7, 8], 3, 7]], ["p012", "sum_range_list", [[-3, -8, -1, 6, 9, 12, 15, 18], 7, 7]], ["p013", "sum_range_list", [[1, 3, 5, 7, 13, 15, 17, -5, 19], 4, 3]], ["p014", "sum_range_list", [[-2, -1, 0, 1, 2, 3, 5, 6, 7, 8], 2, 7]], ["p015", "sum_range_list", [[0, 1, 1, 2, 3, 5, 8, 13, 21, 34], 1, 9]], ["p016", "sum_range_list", [[-3, -8, -1, 4, 6, 9, 12, 15, 18], 2, 3]], ["p017", "sum_range_list", [[-8, -1, 4, 6, 9, -2, 12, 15, 18], 2, 2]], ["p018", "sum_range_list", [[-8, -1, 4, 6, 30, 9, 12, 15, 18], 2, 2]], ["p019", "sum_range_list", [[-3, -8, -1, 4, 6, 9, 12, 15, 18], 6, 2]], ["p020", "sum_range_list", [[-3, -8, 5, 6, 6, 12, 15, 18, 9], 2, 7]], ["p021", "sum_range_list", [[-3, 20, -1, 4, 6, 9, 12, 15, 18], 6, 2]], ["p022", "sum_range_list", [[-2, -1, 0, 1, 2, 3, 4, 5, 6, 7, 8], 3, 7]], ["p023", "sum_range_list", [[-3, -8, -1, 4, 6, 9, 12, 15, 18], 2, 6]], ["p024", "sum_range_list", [[-3, -8, -1, 4, 6, 9, 12, 15, 18], 2, 7]], ["p025", "sum_range_list", [[-3, -8, -1, 4, 6, 9, 12, 15, 18], 2, 5]], ["p026", "sum_range_list", [[-3, -8, -1, 4, 6, 9, 12, 15, 18], 2, 2]]]')

try:
    M = __import__('170')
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
