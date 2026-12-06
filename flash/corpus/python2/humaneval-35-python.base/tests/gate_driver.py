# canary: sprint-corpus-3b5bb307-53df-4534-9cab-6e279b63b218
# The gate driver: calls the functions in 35.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"max_element": "int"}').items()}
CASES = json.loads('[["p000", "max_element", [[1, 2, 3]]], ["p001", "max_element", [[5, 3, -5, 2, -3, 3, 9, 0, 124, 1, -10]]], ["p002", "max_element", [[99]]], ["p003", "max_element", [[0, 1]]], ["p004", "max_element", [[100]]], ["p005", "max_element", [[101]]], ["p006", "max_element", [[1, 1, 1]]], ["p007", "max_element", [[0, 1, 0]]], ["p008", "max_element", [[0, 0, 0, 0]]], ["p009", "max_element", [[1, 1, 1, 1]]], ["p010", "max_element", [[-2, -3, 0]]], ["p011", "max_element", [[2, 2, 2, 2]]], ["p012", "max_element", [[1, -1000]]], ["p013", "max_element", [[49, 100]]], ["p014", "max_element", [[100, 100]]], ["p015", "max_element", [[-1, -4, -5]]], ["p016", "max_element", [[2, 2, 2, 2, 2]]], ["p017", "max_element", [[-1000]]], ["p018", "max_element", [[3, 2, 2, 2, 5]]], ["p019", "max_element", [[-1001]]], ["p020", "max_element", [[8, 7, 6, 5, 4, 3]]], ["p021", "max_element", [[2, 2, 2, 1, 2, 2]]], ["p022", "max_element", [[8, 6, 6, 4, 6, 3]]], ["p023", "max_element", [[2, 2, 2, 2, 2, 2]]], ["p024", "max_element", [[2, 1, 3, 2, 2, 2]]], ["p025", "max_element", [[3, 2, 2, 2, 2, 2]]]]')

try:
    M = __import__('35')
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
