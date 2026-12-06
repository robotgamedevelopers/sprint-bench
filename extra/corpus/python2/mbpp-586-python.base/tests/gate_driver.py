# canary: sprint-corpus-516e847f-2ca8-47f4-90e1-e6a898bde982
# The gate driver: calls the functions in 586.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"split_arr": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "split_arr", [[12, 10, 5, 6, 52, 36], 2]], ["p001", "split_arr", [[1, 2, 3, 4], 1]], ["p002", "split_arr", [[0, 1, 2, 3, 4, 5, 6, 7], 3]], ["p003", "split_arr", [[], 0]], ["p004", "split_arr", [[1, 2, 3, 1, 2, 3], 3]], ["p005", "split_arr", [[1, 2, 3, 1, 2, 8], 3]], ["p006", "split_arr", [[1, 2, 3, 1, 2, 3], 4]], ["p007", "split_arr", [[1, 2, 3, 1, 2, 3], 5]], ["p008", "split_arr", [[7, 1, 2, 3, 1, 2, 3], 3]], ["p009", "split_arr", [[1, 2, 4, 3, 1, 2, 3], 4]], ["p010", "split_arr", [[7, 1, 2, 3, 1, 2, 3], 6]], ["p011", "split_arr", [[7, 1, 2, 3, 1, 2, 3, 3], 1]], ["p012", "split_arr", [[4, 6, 10, 8, 6, 4, 2, 8], 4]], ["p013", "split_arr", [[6, 8, 0, 8, 8, 4, 2, 0, 2], 0]], ["p014", "split_arr", [[0, 0, 75, 4, 5, 3, 58, 8], 0]], ["p015", "split_arr", [[4, 6, 8, 0, 8, 6, 4, 2, 0], 3]], ["p016", "split_arr", [[6, 8, 0, 8, 6, 8, 4, 2, 0], 3]], ["p017", "split_arr", [[2, 4, 6, 8, 10, 8, 6, 4, 2], 7]], ["p018", "split_arr", [[4, 6, 8, 10, 8, 6, 4, 2, 8], 7]], ["p019", "split_arr", [[4, 6, 8, 10, 8, 6, 4, 2, 8], 4]], ["p020", "split_arr", [[2, 4, 6, 8, 10, 8, 6, 4, 2], 4]], ["p021", "split_arr", [[4, 6, 8, 10, 8, 6, 4, 2, 8], 8]], ["p022", "split_arr", [[2, 8, 6, 8, 10, 8, 6, 4, 2], 7]], ["p023", "split_arr", [[7, 1, 2, 3, 1, 2, 3, 10, 3], 1]], ["p024", "split_arr", [[7, 1, 2, 3, 1, 2, 3, 10, 3], 0]], ["p025", "split_arr", [[2, 8, 6, 8, 10, 6, 4, 2, 6], 8]], ["p026", "split_arr", [[2, 4, 6, 8, 0, 8, 6, 4, 2, 0], 3]]]')

try:
    M = __import__('586')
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
