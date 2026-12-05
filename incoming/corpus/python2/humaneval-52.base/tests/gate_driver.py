# canary: sprint-corpus-5d51c237-37f2-4055-9e60-22e0e01d4036
# The gate driver: calls the functions in 52.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"below_threshold": "bool"}').items()}
CASES = json.loads('[["p000", "below_threshold", [[1, 2, 4, 10], 100]], ["p001", "below_threshold", [[1, 20, 4, 10], 5]], ["p002", "below_threshold", [[1, 20, 4, 10], 21]], ["p003", "below_threshold", [[1, 20, 4, 10], 22]], ["p004", "below_threshold", [[1, 8, 4, 10], 11]], ["p005", "below_threshold", [[1, 8, 4, 10], 10]], ["p006", "below_threshold", [[], 5]], ["p007", "below_threshold", [[], 0]], ["p008", "below_threshold", [[], 1]], ["p009", "below_threshold", [[], -1]], ["p010", "below_threshold", [[], -2]], ["p011", "below_threshold", [[4], 5]], ["p012", "below_threshold", [[], 999]], ["p013", "below_threshold", [[5], 5]], ["p014", "below_threshold", [[], 1000]], ["p015", "below_threshold", [[], 1001]], ["p016", "below_threshold", [[], 2000]], ["p017", "below_threshold", [[10], 5]], ["p018", "below_threshold", [[1, 3, 4], 4]], ["p019", "below_threshold", [[1, 5, 7], 10]], ["p020", "below_threshold", [[1, 3, 4], 2]], ["p021", "below_threshold", [[3, 5, 7], 11]], ["p022", "below_threshold", [[], 7000000]], ["p023", "below_threshold", [[5, 5, 5], 5]], ["p024", "below_threshold", [[0, 0, 0, 0], 1]], ["p025", "below_threshold", [[1, 3, 7, 5], 8]], ["p026", "below_threshold", [[-2, -4], -4]], ["p027", "below_threshold", [[1, 3, 7, 5], 9]], ["p028", "below_threshold", [[-2, -4], -5]], ["p029", "below_threshold", [[-3, -2, 4], 8]]]')

try:
    M = __import__('52')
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
