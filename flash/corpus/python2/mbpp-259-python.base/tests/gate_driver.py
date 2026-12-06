# canary: sprint-corpus-025ee951-3769-45ea-9410-89ba2c57c17f
# The gate driver: calls the functions in 259.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"maximize_elements": ["list", ["tuple", "int", "int"]]}').items()}
CASES = json.loads('[["p000", "maximize_elements", [[[1, 3], [4, 5], [2, 9], [1, 10]], [[6, 7], [3, 9], [1, 1], [7, 3]]]], ["p001", "maximize_elements", [[[2, 4], [5, 6], [3, 10], [2, 11]], [[7, 8], [4, 10], [2, 2], [8, 4]]]], ["p002", "maximize_elements", [[[3, 5], [6, 7], [4, 11], [3, 12]], [[8, 9], [5, 11], [3, 3], [9, 5]]]], ["p003", "maximize_elements", [[[5, 6], [5, 6]], [[5, 6], [5, 6]]]], ["p004", "maximize_elements", [[[1, 2], [7, 8]], [[1, 2], [7, 8]]]], ["p005", "maximize_elements", [[[5, 6], [7, 8]], [[5, 6], [7, 8]]]], ["p006", "maximize_elements", [[[5, 6], [7, 5]], [[5, 6], [7, 5]]]], ["p007", "maximize_elements", [[[5, 3], [7, 8]], [[5, 3], [7, 8]]]], ["p008", "maximize_elements", [[[1, 2], [1, 2]], [[1, 2], [1, 2]]]], ["p009", "maximize_elements", [[[4, 6], [4, 6]], [[1, 2], [4, 6]]]], ["p010", "maximize_elements", [[[1, 2], [5, 6], [7, 8]], [[1, 2], [5, 6], [7, 8]]]], ["p011", "maximize_elements", [[[5, 6], [7, 8], [7, 8]], [[5, 6], [7, 8], [5, 6]]]], ["p012", "maximize_elements", [[[5, 6], [7, 8], [5, 6]], [[5, 6], [7, 8], [5, 6]]]], ["p013", "maximize_elements", [[[5, 6], [7, 8], [7, 8]], [[5, 3], [7, 8], [5, 6]]]], ["p014", "maximize_elements", [[[7, 8], [5, 6], [7, 8]], [[7, 8], [5, 6], [7, 8]]]], ["p015", "maximize_elements", [[[5, 6], [7, 8], [5, 6]], [[5, 6], [7, 5], [5, 6]]]], ["p016", "maximize_elements", [[[1, 2], [4, 6], [7, 8]], [[1, 2], [4, 6], [7, 8]]]], ["p017", "maximize_elements", [[[5, 6], [7, 8], [5, 6]], [[3, 6], [7, 8], [5, 6]]]], ["p018", "maximize_elements", [[[1, 2], [4, 6], [7, 8]], [[1, 2], [4, 6], [4, 6]]]], ["p019", "maximize_elements", [[[5, 6], [7, 5], [5, 6]], [[5, 6], [7, 5], [5, 6]]]], ["p020", "maximize_elements", [[[3, 5], [3, 4], [5, 6]], [[3, 5], [3, 4], [5, 6]]]], ["p021", "maximize_elements", [[[5, 3], [7, 8], [5, 6]], [[5, 3], [7, 8], [5, 6]]]], ["p022", "maximize_elements", [[[1, 2], [4, 6], [4, 6]], [[1, 2], [4, 6], [4, 6]]]], ["p023", "maximize_elements", [[[5, 6], [7, 8], [7, 8]], [[5, 6], [7, 8], [7, 8]]]], ["p024", "maximize_elements", [[[6, 5], [2, 1], [2, 1]], [[6, 5], [2, 1], [2, 1]]]], ["p025", "maximize_elements", [[[6, 3], [7, 8], [5, 6]], [[5, 3], [7, 8], [5, 6]]]], ["p026", "maximize_elements", [[[1, 6], [7, 8], [5, 6]], [[3, 6], [7, 8], [5, 6]]]]]')

try:
    M = __import__('259')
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
