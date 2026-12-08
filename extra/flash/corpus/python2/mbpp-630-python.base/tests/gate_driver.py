# canary: sprint-corpus-535b58af-7488-4376-9aca-d87c6f9e1a10
# The gate driver: calls the functions in 630.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"get_coordinates": ["list", ["list", "int"]]}').items()}
CASES = json.loads('[["p000", "get_coordinates", [[3, 4]]], ["p001", "get_coordinates", [[4, 5]]], ["p002", "get_coordinates", [[5, 6]]], ["p003", "get_coordinates", [[0, 0]]], ["p004", "get_coordinates", [[1, 1, 1]]], ["p005", "get_coordinates", [[1, 2, 3]]], ["p006", "get_coordinates", [[0, 0, 0]]], ["p007", "get_coordinates", [[-5, 0, 5]]], ["p008", "get_coordinates", [[-3, 0, 0]]], ["p009", "get_coordinates", [[-3, -2, 5]]], ["p010", "get_coordinates", [[-1, -1, -1]]], ["p011", "get_coordinates", [[-3, -2, -1]]], ["p012", "get_coordinates", [[10, 20, 30]]], ["p013", "get_coordinates", [[1, 2, 3, 4]]], ["p014", "get_coordinates", [[2, 2, 2, 2]]], ["p015", "get_coordinates", [[3, 5, 2, 4]]], ["p016", "get_coordinates", [[2, 3, 4, 5]]], ["p017", "get_coordinates", [[3, 5, 6, 4]]], ["p018", "get_coordinates", [[0, 0, 1, 1]]], ["p019", "get_coordinates", [[1, 6, 0, 0]]], ["p020", "get_coordinates", [[0, 1, 0, 0]]], ["p021", "get_coordinates", [[0, 6, 0, 0]]], ["p022", "get_coordinates", [[20, 2, 3, 4]]], ["p023", "get_coordinates", [[-1, 4, 1, 0]]], ["p024", "get_coordinates", [[0, 0, 0, 0]]], ["p025", "get_coordinates", [[0, 1, 0, -1]]], ["p026", "get_coordinates", [[-3, 0, 0, 0]]]]')

try:
    M = __import__('630')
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
