# canary: sprint-corpus-bb6bb856-ccae-4714-954e-f6e7c49c721a
# The gate driver: calls the functions in 614.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"cummulative_sum": "int"}').items()}
CASES = json.loads('[["p000", "cummulative_sum", [[[1, 3], [5, 6, 7], [2, 6]]]], ["p001", "cummulative_sum", [[[2, 4], [6, 7, 8], [3, 7]]]], ["p002", "cummulative_sum", [[[3, 5], [7, 8, 9], [4, 8]]]], ["p003", "cummulative_sum", [[]]], ["p004", "cummulative_sum", [[[10, -5]]]], ["p005", "cummulative_sum", [[[1, 2, 3]]]], ["p006", "cummulative_sum", [[[180, -2]]]], ["p007", "cummulative_sum", [[[180, 7, -2]]]], ["p008", "cummulative_sum", [[[3, 5, -2, -4, 6]]]], ["p009", "cummulative_sum", [[[10, -5], [7, -2]]]], ["p010", "cummulative_sum", [[[3, 5, -2, -4, 6, -4]]]], ["p011", "cummulative_sum", [[[10, -4], [7, -2, 7]]]], ["p012", "cummulative_sum", [[[7, 9, 9], [1, 2, 3, 1]]]], ["p013", "cummulative_sum", [[[4, 5, 6], [7, 8, 9, 9]]]], ["p014", "cummulative_sum", [[[180, -2], [180, -2]]]], ["p015", "cummulative_sum", [[[0, 0, 0, 0], [0, 0, 0, 0, 0]]]], ["p016", "cummulative_sum", [[[7, 9, 9, 9, 9], [7, 8, 9, 9]]]], ["p017", "cummulative_sum", [[[10, -5], [7, -2], [7, -2]]]], ["p018", "cummulative_sum", [[[10, -4], [10], [7, -2, 7]]]], ["p019", "cummulative_sum", [[[1, 2, 3, 4, 5, 6, 7, 8, 9, 10]]]], ["p020", "cummulative_sum", [[[3, 5, -2, -4, 6], [-1, 2, -3]]]], ["p021", "cummulative_sum", [[[1, 2, 3, 3, 5, 6, 7, 8, 9, 10]]]], ["p022", "cummulative_sum", [[[10, -5], [-3, -8, 2], [7, -2]]]], ["p023", "cummulative_sum", [[[1, 2, 3], [4, 5, 6], [7, 8, 9]]]], ["p024", "cummulative_sum", [[[-1, 7, 8, -2], [-1, 7, 8, -2]]]], ["p025", "cummulative_sum", [[[10, -5], [7, 140], [10, -5]]]], ["p026", "cummulative_sum", [[[10, -4], [], [7, -2, 7], [10]]]]]')

try:
    M = __import__('614')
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
