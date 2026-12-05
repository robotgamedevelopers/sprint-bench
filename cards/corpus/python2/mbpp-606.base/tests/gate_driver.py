# canary: sprint-corpus-d2d3c82b-07df-47d2-9064-07f788898427
# The gate driver: calls the functions in 606.py with each case and prints the raw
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


RETURNS = {k: _t(v) for k, v in json.loads('{"radian_degree": "float"}').items()}
CASES = json.loads('[["p000", "radian_degree", [90]], ["p001", "radian_degree", [60]], ["p002", "radian_degree", [120]], ["p003", "radian_degree", [0]], ["p004", "radian_degree", [88]], ["p005", "radian_degree", [44]], ["p006", "radian_degree", [-88]], ["p007", "radian_degree", [87]], ["p008", "radian_degree", [32]], ["p009", "radian_degree", [-261]], ["p010", "radian_degree", [31]], ["p011", "radian_degree", [86]], ["p012", "radian_degree", [89]], ["p013", "radian_degree", [85]], ["p014", "radian_degree", [43]], ["p015", "radian_degree", [18]], ["p016", "radian_degree", [-82]], ["p017", "radian_degree", [29]], ["p018", "radian_degree", [42]], ["p019", "radian_degree", [9]], ["p020", "radian_degree", [28]], ["p021", "radian_degree", [63]], ["p022", "radian_degree", [91]], ["p023", "radian_degree", [62]], ["p024", "radian_degree", [-270]], ["p025", "radian_degree", [-92]], ["p026", "radian_degree", [-179]]]')

try:
    M = __import__('606')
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
