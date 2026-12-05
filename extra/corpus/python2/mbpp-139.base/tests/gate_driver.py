# canary: sprint-corpus-2f7ed77c-ce2d-421d-9b37-58104bc22291
# The gate driver: calls the functions in 139.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"circle_circumference": "float"}').items()}
CASES = json.loads('[["p000", "circle_circumference", [10]], ["p001", "circle_circumference", [5]], ["p002", "circle_circumference", [4]], ["p003", "circle_circumference", [82]], ["p004", "circle_circumference", [41]], ["p005", "circle_circumference", [87]], ["p006", "circle_circumference", [29]], ["p007", "circle_circumference", [58]], ["p008", "circle_circumference", [70]], ["p009", "circle_circumference", [3]], ["p010", "circle_circumference", [51]], ["p011", "circle_circumference", [50]], ["p012", "circle_circumference", [49]], ["p013", "circle_circumference", [52]], ["p014", "circle_circumference", [78]], ["p015", "circle_circumference", [15]], ["p016", "circle_circumference", [14]], ["p017", "circle_circumference", [53]], ["p018", "circle_circumference", [76]], ["p019", "circle_circumference", [80]], ["p020", "circle_circumference", [83]], ["p021", "circle_circumference", [43]], ["p022", "circle_circumference", [13]], ["p023", "circle_circumference", [85]], ["p024", "circle_circumference", [47]], ["p025", "circle_circumference", [84]], ["p026", "circle_circumference", [45]]]')

try:
    M = __import__('139')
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
