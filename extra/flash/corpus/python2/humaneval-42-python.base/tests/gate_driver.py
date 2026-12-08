# canary: sprint-corpus-5fbe5ccc-44c0-431e-9e6d-56f7f1e5512e
# The gate driver: calls the functions in 42.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"incr_list": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "incr_list", [[]]], ["p001", "incr_list", [[3, 2, 1]]], ["p002", "incr_list", [[5, 2, 5, 2, 3, 3, 9, 0, 123]]], ["p003", "incr_list", [[7]]], ["p004", "incr_list", [[0]]], ["p005", "incr_list", [[-5]]], ["p006", "incr_list", [[7, 7]]], ["p007", "incr_list", [[7, 6]]], ["p008", "incr_list", [[8, 7]]], ["p009", "incr_list", [[3, 7]]], ["p010", "incr_list", [[6, 6]]], ["p011", "incr_list", [[0, 6]]], ["p012", "incr_list", [[-2, -1]]], ["p013", "incr_list", [[7, 6, 6]]], ["p014", "incr_list", [[7, 8, 7]]], ["p015", "incr_list", [[9999, 7]]], ["p016", "incr_list", [[0, 0, 0, 0]]], ["p017", "incr_list", [[2, 2, 2, 2]]], ["p018", "incr_list", [[1, 0, 0, 0]]], ["p019", "incr_list", [[1, 1, 0, 0]]], ["p020", "incr_list", [[7, 6, 6, 7]]], ["p021", "incr_list", [[6, 6, 7, 7]]], ["p022", "incr_list", [[80000, 7]]], ["p023", "incr_list", [[7, 7, 7, 7]]], ["p024", "incr_list", [[-10, 0, 10]]], ["p025", "incr_list", [[2, -1, 500]]], ["p026", "incr_list", [[-1, -5, -5]]]]')

try:
    M = __import__('42')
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
