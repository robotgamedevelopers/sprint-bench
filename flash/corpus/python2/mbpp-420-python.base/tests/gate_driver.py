# canary: sprint-corpus-cbea33a9-46e5-456c-904f-4dd8f9e84e75
# The gate driver: calls the functions in 420.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"cube_sum": "int"}').items()}
CASES = json.loads('[["p000", "cube_sum", [2]], ["p001", "cube_sum", [3]], ["p002", "cube_sum", [4]], ["p003", "cube_sum", [7]], ["p004", "cube_sum", [6]], ["p005", "cube_sum", [5]], ["p006", "cube_sum", [9]], ["p007", "cube_sum", [8]], ["p008", "cube_sum", [12]], ["p009", "cube_sum", [26]], ["p010", "cube_sum", [25]], ["p011", "cube_sum", [24]], ["p012", "cube_sum", [35]], ["p013", "cube_sum", [36]], ["p014", "cube_sum", [37]], ["p015", "cube_sum", [34]], ["p016", "cube_sum", [33]], ["p017", "cube_sum", [28]], ["p018", "cube_sum", [39]], ["p019", "cube_sum", [40]], ["p020", "cube_sum", [38]], ["p021", "cube_sum", [27]], ["p022", "cube_sum", [32]], ["p023", "cube_sum", [31]], ["p024", "cube_sum", [29]], ["p025", "cube_sum", [45]], ["p026", "cube_sum", [30]]]')

try:
    M = __import__('420')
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
