# canary: sprint-corpus-df7cd8ae-1834-454e-9536-53ca6f1c037c
# The gate driver: calls the functions in 623.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"nth_nums": ["list", "int"]}').items()}
CASES = json.loads('[["p000", "nth_nums", [[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 2]], ["p001", "nth_nums", [[10, 20, 30], 3]], ["p002", "nth_nums", [[12, 15], 5]], ["p003", "nth_nums", [[], 3]], ["p004", "nth_nums", [[], 2]], ["p005", "nth_nums", [[-50, 0, 50, 100], 0]], ["p006", "nth_nums", [[5, 0, 50, 100], 1]], ["p007", "nth_nums", [[-50, 0, 50, 0], 1]], ["p008", "nth_nums", [[-10, -5, 0, 5, 10], 0]], ["p009", "nth_nums", [[-10, 0, 5, 9, 5], 1]], ["p010", "nth_nums", [[-100, -50, 0, 50, 1], 0]], ["p011", "nth_nums", [[-49, 0, 50, 100], 1]], ["p012", "nth_nums", [[-10, -5, 0, 5, 10], 1]], ["p013", "nth_nums", [[-100, -50, 0, 50, 100], 0]], ["p014", "nth_nums", [[-100, -49, 0, 50, 100], 0]], ["p015", "nth_nums", [[-10, -5, 0, 5, 10, 5], 0]], ["p016", "nth_nums", [[5, 0, 50, 99, 100], 1]], ["p017", "nth_nums", [[-2, 0, 2, -4, 6], 4]], ["p018", "nth_nums", [[-100, -50, 0, 100, 100], 0]], ["p019", "nth_nums", [[50, -100, -49, 50, 100], 0]], ["p020", "nth_nums", [[-10, -5, 0, 5, 10], 2]], ["p021", "nth_nums", [[-10, -5, 0, 6, 10], 2]], ["p022", "nth_nums", [[-50, 0, 50, 100, 0], 1]], ["p023", "nth_nums", [[-100, -50, 0, 50, 1, 49], 0]], ["p024", "nth_nums", [[-10, -5, 0, 5, 10, 5], 1]], ["p025", "nth_nums", [[-2, 0, 2, -4, 6], 5]], ["p026", "nth_nums", [[-100, -50, 0, 10, 50, 100], 0]]]')

try:
    M = __import__('623')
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
