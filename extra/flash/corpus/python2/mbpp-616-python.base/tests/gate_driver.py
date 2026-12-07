# canary: sprint-corpus-8ca4a014-70be-48db-9220-18943cbc5586
# The gate driver: calls the functions in 616.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"tuple_modulo": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "tuple_modulo", [[10, 4, 5, 6], [5, 6, 7, 5]]], ["p001", "tuple_modulo", [[11, 5, 6, 7], [6, 7, 8, 6]]], ["p002", "tuple_modulo", [[12, 6, 7, 8], [7, 8, 9, 7]]], ["p003", "tuple_modulo", [[], []]], ["p004", "tuple_modulo", [[11], [10]]], ["p005", "tuple_modulo", [[0, 0, 0], [1, 1, 1]]], ["p006", "tuple_modulo", [[0, 0, 0], [1, 4, 1]]], ["p007", "tuple_modulo", [[1, 0, 1], [1, 1, 1]]], ["p008", "tuple_modulo", [[1, 4, 1], [1, 4, 1]]], ["p009", "tuple_modulo", [[1, 4, 1], [1, 5, 30]]], ["p010", "tuple_modulo", [[1, 3, 1], [1, 5, 30]]], ["p011", "tuple_modulo", [[2, 11, 5], [2, 11, 5]]], ["p012", "tuple_modulo", [[1, 5, 30], [1, 5, 30]]], ["p013", "tuple_modulo", [[1, 5, 30], [1, 6, 30]]], ["p014", "tuple_modulo", [[0, 0, 0, 0], [1, 4, 2, 1]]], ["p015", "tuple_modulo", [[2, 3, 4, 5], [2, 3, 4, 5]]], ["p016", "tuple_modulo", [[2, 5, 8, 11], [2, 3, 4, 5]]], ["p017", "tuple_modulo", [[2, 8, 11, 5], [2, 3, 4, 5]]], ["p018", "tuple_modulo", [[0, 1, 0, 0], [1, 1, 20, 1]]], ["p019", "tuple_modulo", [[2, 3, 4, 5], [2, 5, 8, 11]]], ["p020", "tuple_modulo", [[2, 3, 4, 24], [2, 3, 4, 5]]], ["p021", "tuple_modulo", [[10, 30, 40], [10, 40, 10]]], ["p022", "tuple_modulo", [[2, 5, 8, 11], [2, 5, 8, 11]]], ["p023", "tuple_modulo", [[2, 5, 8, 20], [2, 5, 8, 11]]], ["p024", "tuple_modulo", [[8, 5, 8, 11], [2, 5, 8, 11]]], ["p025", "tuple_modulo", [[9, 5, 8, 11], [2, 5, 8, 11]]], ["p026", "tuple_modulo", [[10, 40, 10], [10, 30, 40]]]]')

try:
    M = __import__('616')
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
