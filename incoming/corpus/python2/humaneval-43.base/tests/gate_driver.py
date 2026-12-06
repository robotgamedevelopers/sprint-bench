# canary: sprint-corpus-9499031b-bb24-4a2c-9ba3-0d93b2a0b55a
# The gate driver: calls the functions in 43.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"pairs_sum_to_zero": "bool"}').items()}
CASES = json.loads('[["p000", "pairs_sum_to_zero", [[1, 3, 5, 0]]], ["p001", "pairs_sum_to_zero", [[1, 3, -2, 1]]], ["p002", "pairs_sum_to_zero", [[1, 2, 3, 7]]], ["p003", "pairs_sum_to_zero", [[2, 4, -5, 3, 5, 7]]], ["p004", "pairs_sum_to_zero", [[1]]], ["p005", "pairs_sum_to_zero", [[-3, 9, -1, 3, 2, 30]]], ["p006", "pairs_sum_to_zero", [[-3, 9, -1, 3, 2, 31]]], ["p007", "pairs_sum_to_zero", [[-3, 9, -1, 4, 2, 30]]], ["p008", "pairs_sum_to_zero", [[-3, 9, -1, 4, 2, 31]]], ["p009", "pairs_sum_to_zero", [[]]], ["p010", "pairs_sum_to_zero", [[0]]], ["p011", "pairs_sum_to_zero", [[5]]], ["p012", "pairs_sum_to_zero", [[2]]], ["p013", "pairs_sum_to_zero", [[0, 0]]], ["p014", "pairs_sum_to_zero", [[-1]]], ["p015", "pairs_sum_to_zero", [[-2]]], ["p016", "pairs_sum_to_zero", [[-4]]], ["p017", "pairs_sum_to_zero", [[1, -1]]], ["p018", "pairs_sum_to_zero", [[0, 1]]], ["p019", "pairs_sum_to_zero", [[5, 5]]], ["p020", "pairs_sum_to_zero", [[0, 0, 0]]], ["p021", "pairs_sum_to_zero", [[-4, 5]]], ["p022", "pairs_sum_to_zero", [[2, -4]]], ["p023", "pairs_sum_to_zero", [[-1, 5]]], ["p024", "pairs_sum_to_zero", [[0, 1, -1]]], ["p025", "pairs_sum_to_zero", [[1, -1, 0]]], ["p026", "pairs_sum_to_zero", [[2, -4, 4]]], ["p027", "pairs_sum_to_zero", [[-2, -4]]], ["p028", "pairs_sum_to_zero", [[2, 3, 0]]], ["p029", "pairs_sum_to_zero", [[0, 0, -1]]], ["p030", "pairs_sum_to_zero", [[-1, 0, 1]]], ["p031", "pairs_sum_to_zero", [[-2, 2, -4]]], ["p032", "pairs_sum_to_zero", [[2, 3, 0, 0]]]]')

try:
    M = __import__('43')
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
